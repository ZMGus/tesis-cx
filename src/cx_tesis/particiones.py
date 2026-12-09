"""Particiones E2: train/val/test únicas, reproducibles y sin fuga por duplicados.

Reglas (ver docs y notebooks/02_particiones_v01.ipynb):
- Se usan solo las filas con las 17 etiquetas (9 cat_* + 8 sub_*) en 0/1.
- Los comentarios con el mismo texto normalizado forman un grupo; un grupo
  completo queda en una sola partición.
- La estratificación multietiqueta (iterative-stratification) se aplica a nivel
  de grupo; ni la ronda, ni el estado, ni la procedencia intervienen.
- Las asignaciones se guardan con su hash y se reutilizan con
  `cargar_particiones`; nunca se vuelven a generar si el archivo existe.
"""
import hashlib
import json
import re
import unicodedata

import numpy as np
import pandas as pd
from iterstrat.ml_stratifiers import MultilabelStratifiedShuffleSplit

from cx_tesis.rutas import CSV_V085, DIR_DERIVADOS, DIR_RESULTADOS

SEMILLA = 42
PROPORCIONES = {"train": 0.70, "val": 0.15, "test": 0.15}
VERSION = "v01"
COL_ID = "ResponseID"
COL_TEXTO = "Comentario"
MIN_POSITIVOS = 5          # objetivo (no garantía) por etiqueta en val y test
TOL_PREVALENCIA = 0.25     # objetivo: desviación relativa de prevalencia vs. global

CSV_PARTICIONES = DIR_DERIVADOS / f"particiones_{VERSION}.csv"
JSON_PARTICIONES = DIR_RESULTADOS / f"particiones_{VERSION}.json"
MD_PARTICIONES = DIR_RESULTADOS / f"particiones_{VERSION}.md"


def columnas_etiquetas(columnas):
    """Las 9 columnas cat_* y las 8 sub_*, en el orden del archivo."""
    return [c for c in columnas if c.startswith(("cat_", "sub_"))]


def sha256_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def normalizar_texto(texto):
    """Minúsculas, sin tildes ni signos, espacios colapsados (clave de duplicado)."""
    texto = unicodedata.normalize("NFKD", str(texto).casefold())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^0-9a-z]+", " ", texto)
    return texto.strip()


def cargar_etiquetadas(ruta=CSV_V085):
    """Filas con las 17 etiquetas completas en 0/1 (etiquetas como int8)."""
    crudo = pd.read_csv(ruta, sep=";", dtype=str, keep_default_na=False)
    etiquetas = columnas_etiquetas(crudo.columns)
    completas = crudo[etiquetas].isin(["0", "1"]).all(axis=1)
    base = crudo.loc[completas, [COL_ID, COL_TEXTO, *etiquetas]].reset_index(drop=True)
    base[etiquetas] = base[etiquetas].astype("int8")
    return base, etiquetas


def asignar_grupos(base):
    """grupo_id entero (orden de primera aparición) por texto normalizado."""
    claves = base[COL_TEXTO].map(normalizar_texto)
    return pd.factorize(claves)[0]


def particionar(base, etiquetas, semilla=SEMILLA, proporciones=PROPORCIONES):
    """Devuelve DataFrame [ResponseID, grupo_id, particion] (una fila por registro)."""
    grupo = asignar_grupos(base)
    g = pd.DataFrame(base[etiquetas].to_numpy())
    g["grupo"] = grupo
    # Etiquetas del grupo = OR de sus filas (un grupo con una fila positiva cuenta).
    por_grupo = g.groupby("grupo").max().sort_index()
    y = por_grupo.to_numpy()
    n = len(y)
    X = np.zeros((n, 1))

    def dividir(y_, X_, tam_test, sem):
        sp = MultilabelStratifiedShuffleSplit(n_splits=1, test_size=tam_test,
                                              random_state=sem)
        return next(sp.split(X_, y_))

    resto, test = dividir(y, X, proporciones["test"], semilla)
    tam_val = proporciones["val"] / (1 - proporciones["test"])
    rel_train, rel_val = dividir(y[resto], X[resto], tam_val, semilla)
    destino = np.empty(n, dtype=object)
    destino[test] = "test"
    destino[resto[rel_val]] = "val"
    destino[resto[rel_train]] = "train"

    return pd.DataFrame({COL_ID: base[COL_ID], "grupo_id": grupo,
                         "particion": destino[grupo]})


def resumen_particiones(base, etiquetas, asignacion):
    """Tamaños, distribución de etiquetas y advertencias (objetivos, no garantías)."""
    datos = base.merge(asignacion[[COL_ID, "particion"]], on=COL_ID, validate="1:1")
    glob = datos[etiquetas].mean()
    tamanos = datos["particion"].value_counts().to_dict()
    por_particion, advertencias = {}, []
    for p in PROPORCIONES:
        sub = datos[datos["particion"] == p]
        por_particion[p] = {
            e: {"positivos": int(sub[e].sum()),
                "prevalencia": round(float(sub[e].mean()), 4)} for e in etiquetas}
        for e in etiquetas:
            pos, prev = sub[e].sum(), sub[e].mean()
            if p != "train" and pos < MIN_POSITIVOS:
                advertencias.append(f"{p}:{e} tiene {int(pos)} positivos (< {MIN_POSITIVOS})")
            if glob[e] > 0 and abs(prev - glob[e]) / glob[e] > TOL_PREVALENCIA:
                advertencias.append(
                    f"{p}:{e} prevalencia {prev:.3f} vs global {glob[e]:.3f} "
                    f"(desv. rel. > {TOL_PREVALENCIA:.0%})")
    return {
        "n_registros": int(len(datos)),
        "n_grupos": int(asignacion["grupo_id"].nunique()),
        "grupos_con_duplicados": int((asignacion.groupby("grupo_id").size() > 1).sum()),
        "registros_en_grupos_duplicados": int(
            asignacion.groupby("grupo_id")[COL_ID].transform("size").gt(1).sum()),
        "tamanos": {p: int(tamanos.get(p, 0)) for p in PROPORCIONES},
        "prevalencia_global": {e: round(float(glob[e]), 4) for e in etiquetas},
        "etiquetas_por_particion": por_particion,
        "advertencias": advertencias,
    }


def verificar_asignacion(base, asignacion):
    """Comprobaciones de integridad; lanza AssertionError si alguna falla."""
    assert asignacion[COL_ID].is_unique, "ResponseID repetido en la asignación"
    assert set(asignacion[COL_ID]) == set(base[COL_ID]), "Registros faltantes o extra"
    assert set(asignacion["particion"]) <= set(PROPORCIONES), "Partición desconocida"
    cruces = asignacion.groupby("grupo_id")["particion"].nunique()
    assert (cruces == 1).all(), "Un grupo duplicado aparece en más de una partición"
    clave = base.set_index(COL_ID)[COL_TEXTO].map(normalizar_texto)
    texto_part = pd.DataFrame({"k": clave.reindex(asignacion[COL_ID]).to_numpy(),
                               "p": asignacion["particion"].to_numpy()})
    assert (texto_part.groupby("k")["p"].nunique() == 1).all(), \
        "Un texto normalizado aparece en más de una partición"


def _escribir_md(meta, resumen, ruta):
    filas = "\n".join(
        f"| {p} | {resumen['tamanos'][p]} | {resumen['tamanos'][p] / resumen['n_registros']:.1%} |"
        for p in PROPORCIONES)
    etqs = list(resumen["prevalencia_global"])
    tabla = "\n".join(
        f"| {e} | {resumen['prevalencia_global'][e]:.3f} | "
        + " | ".join(f"{resumen['etiquetas_por_particion'][p][e]['positivos']}"
                     for p in PROPORCIONES) + " |" for e in etqs)
    adv = "\n".join(f"- {a}" for a in resumen["advertencias"]) or "- Ninguna."
    ruta.write_text(f"""# Particiones {VERSION}

Semilla {meta['semilla']}; base `{meta['base_fuente']}`.
SHA-256 de las asignaciones: `{meta['sha256_asignaciones']}`.

## Tamaños
| Partición | Registros | % |
|---|---|---|
{filas}

Grupos: {resumen['n_grupos']} (grupos con texto duplicado: {resumen['grupos_con_duplicados']},
que abarcan {resumen['registros_en_grupos_duplicados']} registros).

## Positivos por etiqueta
| Etiqueta | Prevalencia global | train | val | test |
|---|---|---|---|---|
{tabla}

## Advertencias (objetivos, no garantías)
{adv}

## Limitaciones
- La estratificación opera sobre grupos (etiquetas del grupo = OR de sus filas); la
  biblioteca no pondera por tamaño del grupo, así que los porcentajes por registros
  pueden desviarse levemente del 70/15/15.
- Los umbrales de advertencia (mínimo {MIN_POSITIVOS} positivos en val/test; desviación
  relativa de prevalencia > {TOL_PREVALENCIA:.0%}) son objetivos, no se forzó la partición.
""", encoding="utf-8")


def generar_particiones(ruta_csv=CSV_V085):
    """Genera y guarda la partición. Se niega a sobrescribir una existente."""
    if CSV_PARTICIONES.exists() or JSON_PARTICIONES.exists():
        raise FileExistsError(
            "Ya existen particiones; use cargar_particiones(). "
            "Para una nueva versión cambie VERSION.")
    base, etiquetas = cargar_etiquetadas(ruta_csv)
    asignacion = particionar(base, etiquetas)
    verificar_asignacion(base, asignacion)
    asignacion.to_csv(CSV_PARTICIONES, sep=";", index=False, lineterminator="\n")
    resumen = resumen_particiones(base, etiquetas, asignacion)
    meta = {"version": VERSION, "semilla": SEMILLA, "proporciones": PROPORCIONES,
            "base_fuente": str(ruta_csv.name if hasattr(ruta_csv, "name") else ruta_csv),
            "sha256_base_fuente": sha256_archivo(ruta_csv),
            "sha256_asignaciones": sha256_archivo(CSV_PARTICIONES),
            "etiquetas": etiquetas, "criterio_duplicado": "texto normalizado (NFKD, "
            "minúsculas, sin tildes ni signos)", "biblioteca": "iterative-stratification==0.1.9"}
    JSON_PARTICIONES.write_text(
        json.dumps({"meta": meta, "resumen": resumen}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    _escribir_md(meta, resumen, MD_PARTICIONES)
    return asignacion


def cargar_particiones():
    """Lee las asignaciones guardadas verificando su hash contra el JSON."""
    meta = json.loads(JSON_PARTICIONES.read_text(encoding="utf-8"))["meta"]
    if sha256_archivo(CSV_PARTICIONES) != meta["sha256_asignaciones"]:
        raise ValueError("El hash de particiones no coincide: archivo alterado.")
    return pd.read_csv(CSV_PARTICIONES, sep=";", dtype={COL_ID: str})
