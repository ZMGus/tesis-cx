"""Utilidades compartidas de E3 (modelos de clasificación multietiqueta).

- `cargar_conjuntos`: base v08.5 + particiones congeladas de E2, con verificación
  de hashes, tamaños e integridad. Devuelve solo las particiones pedidas.
- `jerarquia` / `aplicar_jerarquia`: una subcategoría positiva implica su
  categoría padre. Se aplica solo a predicciones; las etiquetas no se tocan.
- `metricas_multietiqueta`: métricas agregadas y por etiqueta.
- `tabla_markdown`: tablas para los informes `.md` de resultados.
- `guardar_sin_sobrescribir`: escribe un resultado nuevo o comprueba que el
  existente sea idéntico; nunca lo reemplaza.
"""
import json

import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, f1_score, hamming_loss,
                             precision_recall_fscore_support, precision_score,
                             recall_score)

from cx_tesis.particiones import (COL_ID, COL_TEXTO, CSV_PARTICIONES,
                                  JSON_PARTICIONES, cargar_etiquetadas,
                                  cargar_particiones, sha256_archivo,
                                  verificar_asignacion)
from cx_tesis.rutas import CSV_V085


def cargar_conjuntos(particiones=("train", "val"), ruta_csv=CSV_V085):
    """Devuelve ({particion: DataFrame[ResponseID, Comentario, etiquetas]}, etiquetas, control).

    Verifica: hash de la base v08.5 y de las asignaciones contra el JSON de E2,
    tamaños registrados, cobertura 1:1 y ausencia de grupos duplicados entre
    particiones. `control` resume las comprobaciones (sin identificadores).
    """
    meta = json.loads(JSON_PARTICIONES.read_text(encoding="utf-8"))
    sha_base = sha256_archivo(ruta_csv)
    if sha_base != meta["meta"]["sha256_base_fuente"]:
        raise ValueError("El hash de la base v08.5 no coincide con el registrado en E2.")
    asignacion = cargar_particiones()  # verifica el hash de las asignaciones
    base, etiquetas = cargar_etiquetadas(ruta_csv)
    if etiquetas != meta["meta"]["etiquetas"]:
        raise ValueError("Las columnas de etiquetas difieren de las registradas en E2.")
    verificar_asignacion(base, asignacion)
    tamanos = asignacion["particion"].value_counts().to_dict()
    if tamanos != meta["resumen"]["tamanos"]:
        raise ValueError(f"Tamaños de partición inesperados: {tamanos}")
    datos = base.merge(asignacion[[COL_ID, "particion"]], on=COL_ID, validate="1:1")
    conjuntos = {p: datos.loc[datos["particion"] == p, [COL_ID, COL_TEXTO, *etiquetas]]
                 .reset_index(drop=True) for p in particiones}
    control = {"sha256_base_fuente": sha_base,
               "sha256_asignaciones": meta["meta"]["sha256_asignaciones"],
               "archivo_asignaciones": CSV_PARTICIONES.name,
               "tamanos": {p: len(d) for p, d in conjuntos.items()},
               "particiones_cargadas": list(particiones)}
    return conjuntos, etiquetas, control


def jerarquia(etiquetas):
    """{sub_*: cat_* padre}, deducido del prefijo del nombre (sub_<cat>_<detalle>)."""
    cats = [e for e in etiquetas if e.startswith("cat_")]
    mapa = {}
    for s in (e for e in etiquetas if e.startswith("sub_")):
        padres = [c for c in cats if s.startswith("sub_" + c[4:] + "_")]
        if len(padres) != 1:
            raise ValueError(f"No se pudo determinar un padre único para {s}: {padres}")
        mapa[s] = padres[0]
    return mapa


def violaciones_jerarquia(Y, etiquetas):
    """Número de pares (fila, sub) con sub=1 y padre=0."""
    Y = np.asarray(Y)
    idx = {e: i for i, e in enumerate(etiquetas)}
    return int(sum(((Y[:, idx[s]] == 1) & (Y[:, idx[c]] == 0)).sum()
                   for s, c in jerarquia(etiquetas).items()))


def aplicar_jerarquia(Y_pred, etiquetas):
    """Copia de Y_pred donde cada subcategoría positiva activa su categoría padre."""
    Y = np.array(Y_pred, copy=True)
    idx = {e: i for i, e in enumerate(etiquetas)}
    for s, c in jerarquia(etiquetas).items():
        Y[:, idx[c]] = np.maximum(Y[:, idx[c]], Y[:, idx[s]])
    return Y


def metricas_multietiqueta(Y_true, Y_pred, etiquetas):
    """(dict de métricas agregadas, DataFrame por etiqueta)."""
    Y_true, Y_pred = np.asarray(Y_true), np.asarray(Y_pred)
    kw = {"zero_division": 0}
    agregadas = {
        "micro_f1": f1_score(Y_true, Y_pred, average="micro", **kw),
        "macro_f1": f1_score(Y_true, Y_pred, average="macro", **kw),
        "micro_precision": precision_score(Y_true, Y_pred, average="micro", **kw),
        "macro_precision": precision_score(Y_true, Y_pred, average="macro", **kw),
        "micro_recall": recall_score(Y_true, Y_pred, average="micro", **kw),
        "macro_recall": recall_score(Y_true, Y_pred, average="macro", **kw),
        "samples_f1": f1_score(Y_true, Y_pred, average="samples", **kw),
        "hamming_loss": hamming_loss(Y_true, Y_pred),
        "exact_match": accuracy_score(Y_true, Y_pred),
    }
    agregadas = {k: round(float(v), 4) for k, v in agregadas.items()}
    p, r, f, s = precision_recall_fscore_support(Y_true, Y_pred, average=None, **kw)
    por_etiqueta = pd.DataFrame({
        "etiqueta": etiquetas,
        "nivel": ["categoria" if e.startswith("cat_") else "subcategoria" for e in etiquetas],
        "precision": p.round(4), "recall": r.round(4), "f1": f.round(4),
        "soporte": s.astype(int), "predichos": Y_pred.sum(axis=0).astype(int)})
    return agregadas, por_etiqueta


def tabla_markdown(df):
    """Tabla Markdown simple (sin índice) para los informes de resultados."""
    cols = list(df.columns)
    filas = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    filas += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(filas)


def guardar_sin_sobrescribir(texto, ruta):
    """Escribe `texto` si `ruta` no existe; si existe, exige que sea idéntico.

    Devuelve "creado" o "sin cambios". Lanza FileExistsError si el contenido
    difiere (para una nueva versión hay que cambiar el nombre del archivo).
    """
    if ruta.exists():
        if ruta.read_text(encoding="utf-8") == texto:
            return "sin cambios"
        raise FileExistsError(f"{ruta.name} ya existe con otro contenido; use una nueva versión.")
    ruta.write_text(texto, encoding="utf-8", newline="\n")
    return "creado"
