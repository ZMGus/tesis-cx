"""Funciones de procedencia (E0): hashes, lectura de encuestas y comparaciones.

Todas devuelven agregados; ninguna imprime textos ni identificadores.
"""
import hashlib

import pandas as pd

CAMPOS_MULTI = ["QID4", "QID39", "QID40"]
REGLA_TESIS = {"1": "QID4", "2": "QID4", "3": "QID4", "4": "QID4",
               "5": "QID39", "6": "QID40", "7": "QID40"}


def sha256_archivo(ruta, bloque=1 << 20):
    """SHA-256 hexadecimal de un archivo, leído por bloques."""
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for trozo in iter(lambda: f.read(bloque), b""):
            h.update(trozo)
    return h.hexdigest()


def leer_encuesta(ruta, columnas):
    """Lee solo `columnas` de la hoja Sheet0 (sin la fila de enunciados)."""
    return pd.read_excel(ruta, sheet_name="Sheet0", header=0, skiprows=[1],
                         usecols=list(columnas), dtype=str,
                         keep_default_na=False)


def columnas_excel(ruta):
    """Nombres de columna (fila 1) sin cargar valores."""
    return pd.read_excel(ruta, sheet_name="Sheet0", header=0,
                         nrows=0).columns.tolist()


def _col_id(df):
    for nombre in ("ResponseID", "ResponseId"):
        if nombre in df.columns:
            return nombre
    raise KeyError("El DataFrame no tiene columna ResponseId/ResponseID.")


def comparar_estructura(df_a, df_b, columnas):
    """Compara dos DataFrames del mismo origen: filas, IDs/orden y celdas."""
    res = {"filas": (len(df_a), len(df_b))}
    ia, ib = _col_id(df_a), _col_id(df_b)
    res["ids_iguales_y_orden"] = bool(
        len(df_a) == len(df_b) and (df_a[ia].values == df_b[ib].values).all())
    distintas = {}
    for c in columnas:
        if len(df_a) == len(df_b):
            distintas[c] = int((df_a[c].values != df_b[c].values).sum())
        else:
            distintas[c] = None
    res["celdas_distintas_por_columna"] = distintas
    return res


def regla_tesis_campo(nota):
    """Campo que corresponde a la nota según la tesis (5.3); None si no aplica."""
    if nota is None:
        return None
    n = str(nota).strip()
    if n.endswith(".0"):
        n = n[:-2]
    return REGLA_TESIS.get(n)


def derivar_resolucion_multicampo(nueva_cruda, nueva_resuelta, estricto=False):
    """Vía (a): celdas con texto en la cruda y vacías en la resuelta.

    Devuelve ResponseID, campo_conservado, campos_descartados, n_conservados.
    Con estricto=True lanza ValueError si algún registro no conserva
    exactamente 1 campo; con False solo informa n_conservados.
    """
    ic, ir = _col_id(nueva_cruda), _col_id(nueva_resuelta)
    if not (len(nueva_cruda) == len(nueva_resuelta)
            and (nueva_cruda[ic].values == nueva_resuelta[ir].values).all()):
        raise ValueError("Las bases cruda y resuelta no tienen los mismos IDs/orden.")
    cruda = pd.DataFrame({c: nueva_cruda[c].str.strip() != ""
                          for c in CAMPOS_MULTI})
    res = pd.DataFrame({c: nueva_resuelta[c].str.strip() != ""
                        for c in CAMPOS_MULTI})
    desc = cruda & ~res
    cons = cruda & res
    afectados = desc.any(axis=1).values
    filas = []
    for i in afectados.nonzero()[0]:
        d = [c for c in CAMPOS_MULTI if desc.iloc[i][c]]
        k = [c for c in CAMPOS_MULTI if cons.iloc[i][c]]
        filas.append({"ResponseID": nueva_cruda[ic].iloc[i],
                      "campo_conservado": " | ".join(k),
                      "campos_descartados": " | ".join(d),
                      "n_conservados": len(k)})
    out = pd.DataFrame(filas, columns=["ResponseID", "campo_conservado",
                                       "campos_descartados", "n_conservados"])
    if estricto and (out["n_conservados"] != 1).any():
        raise ValueError("Hay registros afectados sin exactamente 1 campo conservado.")
    return out


def agregar_regla_tesis(resolucion, nueva_cruda, col_nota="QID1"):
    """Añade `nota` y `coincide_regla_tesis` (campo conservado == regla)."""
    notas = nueva_cruda.set_index(_col_id(nueva_cruda))[col_nota]
    out = resolucion.copy()
    out["nota"] = out["ResponseID"].map(notas).fillna("")
    out["coincide_regla_tesis"] = [
        regla_tesis_campo(n) == c
        for n, c in zip(out["nota"], out["campo_conservado"])]
    return out


def aplicar_resolucion(df, resolucion):
    """Copia de `df` con los campos descartados en "" solo en esos ResponseID."""
    out = df.copy()
    idc = _col_id(out)
    for campo in CAMPOS_MULTI:
        ids = [r for r, d in zip(resolucion["ResponseID"],
                                 resolucion["campos_descartados"])
               if campo in [x.strip() for x in d.split("|")]]
        if ids:
            out.loc[out[idc].isin(ids), campo] = ""
    return out


def desglose_conteos(df, campos, limpiar):
    """Conteos de textos crudos y tras limpieza, por campo y totales."""
    crudo = pd.DataFrame({c: df[c].str.strip() != "" for c in campos})
    limpio = pd.DataFrame({c: df[c].map(limpiar) != "" for c in campos})
    n_crudo = crudo.sum(axis=1)
    n_limpio = limpio.sum(axis=1)
    return {
        "registros": int(len(df)),
        "crudos_por_campo": {c: int(crudo[c].sum()) for c in campos},
        "crudos_total": int(crudo.values.sum()),
        "registros_con_1_o_mas": int((n_crudo >= 1).sum()),
        "registros_con_mas_de_1": int((n_crudo > 1).sum()),
        "limpios_por_campo": {c: int(limpio[c].sum()) for c in campos},
        "limpios_total": int(limpio.values.sum()),
        "sin_letras": int(crudo.values.sum() - limpio.values.sum()),
        "registros_con_mas_de_1_tras_limpieza": int((n_limpio > 1).sum()),
    }


def comparar_celdas(a, b, col_id="ResponseID"):
    """Comparación celda a celda alineada por `col_id`; solo conteos."""
    ids_a, ids_b = set(a[col_id]), set(b[col_id])
    res = {"filas_a": int(len(a)), "filas_b": int(len(b)),
           "ids_solo_a": len(ids_a - ids_b), "ids_solo_b": len(ids_b - ids_a),
           "mismo_orden": bool(list(a[col_id]) == list(b[col_id])),
           "columnas_solo_a": [c for c in a.columns if c not in b.columns],
           "columnas_solo_b": [c for c in b.columns if c not in a.columns]}
    comunes = ids_a & ids_b
    a2 = a[a[col_id].isin(comunes)].drop_duplicates(col_id).set_index(col_id)
    b2 = b[b[col_id].isin(comunes)].drop_duplicates(col_id).set_index(col_id)
    b2 = b2.loc[a2.index]
    res["diferencias_por_columna"] = {
        c: int((a2[c].values != b2[c].values).sum())
        for c in a2.columns if c in b2.columns}
    return res


def extraer_metadatos(antigua, nueva, ids):
    """Metadatos por ResponseID: base, fechas, Finished y nota (Q1 o QID1)."""
    cols = ["StartDate", "RecordedDate", "Finished"]
    ia = antigua[["ResponseId"] + cols + ["Q1"]].rename(
        columns={"ResponseId": "ResponseID", "Q1": "nota"})
    ia["BaseOrigen"] = "Antigua"
    inn = nueva[["ResponseId"] + cols + ["QID1"]].rename(
        columns={"ResponseId": "ResponseID", "QID1": "nota"})
    inn["BaseOrigen"] = "Nueva"
    todo = pd.concat([ia, inn], ignore_index=True).drop_duplicates("ResponseID")
    todo = todo.set_index("ResponseID")
    ids = pd.Series(list(ids), name="ResponseID")
    ids = ids[ids.isin(todo.index)]
    out = todo.loc[ids].reset_index()
    return out[["ResponseID", "BaseOrigen", "StartDate", "RecordedDate",
                "Finished", "nota"]]


def tabla_nota_campo(df, campos, col_nota):
    """Conteo nota x campo respondido (texto no vacío tras strip)."""
    marcas = pd.DataFrame({c: (df[c].str.strip() != "").astype(int)
                           for c in campos})
    marcas[col_nota] = df[col_nota].values
    return marcas.groupby(col_nota)[list(campos)].sum()
