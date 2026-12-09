"""Priorización de hallazgos (Fase P5B): indicadores, Wilson, frentes de Pareto, recurrencia y control jerárquico.

Opera sobre las salidas de P4B (formato largo + cobertura) sin modificarlas. Dos líneas independientes:
`objetivo="negativa"` (oportunidades de mejora) y `objetivo="positiva"` (fortalezas).

Reglas (especificación en `docs/especificacion_priorizacion_p5b.md`):
- unidad de conteo: comentario único (`ResponseID`); se conserva la multietiqueta (los porcentajes no suman 100 %);
- dos niveles que nunca se suman: nivel 1 = categorías padre; nivel 2 = subcategorías + residual
  «padre sin subcategoría activa» + categorías sin subcategorías;
- estratos: encuesta (Antigua / Nueva) × intención de la pregunta (mejora / destacados); no se agregan entre estratos;
- solo se usan las polaridades predichas (argmax); las puntuaciones de los modelos no se usan como probabilidades.
"""
import numpy as np
import pandas as pd

from cx_tesis.polaridad import CLASES

INTENCION_PREGUNTA = {"Q2": "mejora", "Q3": "mejora", "QID4": "mejora", "QID39": "mejora",
                      "Q4": "destacados", "QID40": "destacados"}
ESTRATO = ["encuesta", "intencion"]
SUFIJO_RESIDUAL = "__sin_subcategoria"
Z_95 = 1.959963984540054


# ---------------------------------------------------------------- estratos y jerarquía
def asignar_estrato(cobertura):
    """Añade `encuesta` (BaseOrigen) e `intencion` (mejora / destacados) a la tabla de cobertura de P4B."""
    c = cobertura.copy()
    desconocidas = set(c["OrigenComentario"]) - set(INTENCION_PREGUNTA)
    if desconocidas:
        raise ValueError(f"Preguntas sin intención asignada: {sorted(desconocidas)}")
    c["encuesta"] = c["BaseOrigen"]
    c["intencion"] = c["OrigenComentario"].map(INTENCION_PREGUNTA)
    return c


def unidades_por_nivel(taxonomia):
    """{1: [padres], 2: [subcategorías, residuales de padres con hijas, padres sin hijas]} en el orden de la taxonomía."""
    hijas = {e: [h for h, v in taxonomia.items() if v.get("padre") == e] for e in taxonomia if not taxonomia[e].get("padre")}
    nivel2 = []
    for padre, subs in hijas.items():
        nivel2 += [*subs, padre + SUFIJO_RESIDUAL] if subs else [padre]
    return {1: list(hijas), 2: nivel2}


def pares_por_nivel(largo, taxonomia, nivel):
    """Pares (ResponseID, unidad, polaridad_pred) de un nivel, sin dobles conteos.

    Nivel 2: una subcategoría usa la polaridad de su propio par; el residual usa la del par del padre y solo se
    asigna si el comentario no tiene ninguna subcategoría activa de ese padre.
    """
    if largo["polaridad_pred"].isna().any() or not set(largo["polaridad_pred"]) <= set(CLASES):
        raise ValueError("Polaridad ausente o no válida en un aspecto activo")
    if largo.duplicated(["ResponseID", "etiqueta"]).any():
        raise ValueError("Pares (ResponseID, etiqueta) duplicados")
    padres = unidades_por_nivel(taxonomia)[1]
    es_padre = largo["etiqueta"].isin(padres)
    if nivel == 1:
        p = largo.loc[es_padre, ["ResponseID", "etiqueta", "polaridad_pred"]]
    elif nivel == 2:
        con_hijas = {taxonomia[e]["padre"] for e in taxonomia if taxonomia[e].get("padre")}
        subs = largo.loc[~es_padre, ["ResponseID", "etiqueta", "polaridad_pred"]]
        sin_hijas = largo.loc[es_padre & ~largo["etiqueta"].isin(con_hijas), ["ResponseID", "etiqueta", "polaridad_pred"]]
        cubiertos = set(zip(subs["ResponseID"], subs["etiqueta"].map(lambda e: taxonomia[e]["padre"])))
        res = largo.loc[es_padre & largo["etiqueta"].isin(con_hijas), ["ResponseID", "etiqueta", "polaridad_pred"]]
        res = res[[(r, e) not in cubiertos for r, e in zip(res["ResponseID"], res["etiqueta"])]]
        res = res.assign(etiqueta=res["etiqueta"] + SUFIJO_RESIDUAL)
        p = pd.concat([subs, sin_hijas, res])
    else:
        raise ValueError("nivel debe ser 1 o 2")
    return p.rename(columns={"etiqueta": "unidad"}).reset_index(drop=True)


def verificar_jerarquia(largo, taxonomia):
    """Comprueba que toda subcategoría activa tiene su padre activo (regla de P4B)."""
    activos = set(zip(largo["ResponseID"], largo["etiqueta"]))
    huerfanas = [(r, e) for r, e in activos if taxonomia[e].get("padre") and (r, taxonomia[e]["padre"]) not in activos]
    if huerfanas:
        raise ValueError(f"{len(huerfanas)} subcategorías sin su padre activo")


# ---------------------------------------------------------------- incertidumbre y soporte
def wilson(k, n, z=Z_95):
    """Intervalo de Wilson (score) para k éxitos en n; NaN cuando n = 0."""
    k, n = np.asarray(k, dtype=float), np.asarray(n, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        p = k / n
        centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
        semi = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return np.where(n > 0, centro - semi, np.nan), np.where(n > 0, centro + semi, np.nan)


def n_minimo_wilson(semiamplitud, z=Z_95):
    """Menor n cuya semiamplitud de Wilson en el peor caso (p̂ = 0,5) no supera `semiamplitud`."""
    n = 1
    while True:
        li, ls = wilson(n / 2, n, z)
        if (ls - li) / 2 <= semiamplitud:
            return n
        n += 1


# ---------------------------------------------------------------- indicadores
def indicadores(pares, cobertura, unidades, objetivo, por=ESTRATO, n_min=None, n_min_sensibilidad=None, z=Z_95):
    """Indicadores por (estrato, unidad) para la polaridad `objetivo`.

    Denominadores: `n_estrato` = comentarios procesados del estrato (incluye los sin aspectos);
    `n_aspecto` = comentarios únicos con la unidad. `frecuencia` = n_aspecto / n_estrato;
    `concentracion` = n_objetivo / n_aspecto. Se incluyen todas las unidades, también sin comentarios (n_aspecto = 0).
    Soporte: `soporte_suficiente` (criterio principal, `n_min`) y `soporte_sensibilidad` (`n_min_sensibilidad`).
    """
    if objetivo not in CLASES:
        raise ValueError(f"objetivo debe ser uno de {CLASES}")
    por = list(por)
    pares = pares.merge(cobertura[["ResponseID", *por]], on="ResponseID", how="left", validate="many_to_one")
    if pares[por].isna().any().any():
        raise ValueError("Pares sin estrato en la cobertura")
    base = cobertura.groupby(por).size().rename("n_estrato").reset_index()
    rejilla = base.merge(pd.DataFrame({"unidad": unidades}), how="cross")
    cuentas = pd.crosstab([pares[c] for c in [*por, "unidad"]], pares["polaridad_pred"])
    cuentas = cuentas.reindex(columns=CLASES, fill_value=0).add_prefix("n_").reset_index()
    t = rejilla.merge(cuentas, on=[*por, "unidad"], how="left").fillna({f"n_{c}": 0 for c in CLASES})
    t[[f"n_{c}" for c in CLASES]] = t[[f"n_{c}" for c in CLASES]].astype(int)
    t["n_aspecto"] = t[[f"n_{c}" for c in CLASES]].sum(axis=1)
    t["objetivo"] = objetivo
    t["n_objetivo"] = t[f"n_{objetivo}"]
    t["frecuencia"] = t["n_aspecto"] / t["n_estrato"]
    t["frecuencia_li"], t["frecuencia_ls"] = wilson(t["n_aspecto"], t["n_estrato"], z)
    t["concentracion"] = np.where(t["n_aspecto"] > 0, t["n_objetivo"] / t["n_aspecto"].where(t["n_aspecto"] > 0), np.nan)
    t["concentracion_li"], t["concentracion_ls"] = wilson(t["n_objetivo"], t["n_aspecto"], z)
    # Sensibilidad a la neutra: concentración solo entre negativa y positiva
    otra = "positiva" if objetivo == "negativa" else "negativa"
    n_np = t["n_objetivo"] + t[f"n_{otra}"] if objetivo != "neutra" else t["n_aspecto"]
    t["concentracion_sin_neutra"] = np.where(n_np > 0, t["n_objetivo"] / n_np.where(n_np > 0), np.nan)
    t["soporte_suficiente"] = t["n_aspecto"] >= n_min if n_min is not None else True
    if n_min_sensibilidad is not None:
        t["soporte_sensibilidad"] = t["n_aspecto"] >= n_min_sensibilidad
    return t


# ---------------------------------------------------------------- Pareto
def domina(a, b):
    """a domina a b (maximización): a ≥ b en todos los criterios y > en al menos uno."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    return bool(np.all(a >= b) and np.any(a > b))


def frentes_pareto(tabla, criterios=("n_objetivo", "concentracion"), elegibles=None):
    """Ordenación no dominada por capas (frente 1 = no dominados). Valores idénticos comparten frente.

    Devuelve (`frente`, `n_dominados`) alineados con `tabla`; los no elegibles (p. ej., sin soporte) quedan en NaN.
    `n_dominados` (cuántas unidades elegibles domina) es el primer criterio de desempate dentro del frente.
    """
    X = tabla[list(criterios)].to_numpy(dtype=float)
    ok = np.ones(len(tabla), bool) if elegibles is None else np.asarray(elegibles, bool)
    ok &= ~np.isnan(X).any(axis=1)
    idx = np.flatnonzero(ok)
    frente = np.full(len(tabla), np.nan)
    n_dom = np.full(len(tabla), np.nan)
    for i in idx:
        n_dom[i] = sum(domina(X[i], X[j]) for j in idx if j != i)
    restantes, f = list(idx), 1
    while restantes:
        capa = [i for i in restantes if not any(domina(X[j], X[i]) for j in restantes if j != i)]
        frente[capa] = f
        restantes = [i for i in restantes if i not in capa]
        f += 1
    return pd.Series(frente, index=tabla.index, name="frente"), pd.Series(n_dom, index=tabla.index, name="n_dominados")


def ordenar_por_frente(tabla, orden_unidades):
    """Orden reproducible sin pesos: frente ↑, n_dominados ↓; empates restantes por el orden oficial de la taxonomía.

    Dentro de un frente ninguna unidad domina a otra: este orden es solo de presentación y NO demuestra mayor
    prioridad. En P5D se informará además la estabilidad bootstrap."""
    t = tabla.assign(_orden=tabla["unidad"].map({u: i for i, u in enumerate(orden_unidades)}))
    return t.sort_values(["frente", "n_dominados", "_orden"], ascending=[True, False, True], na_position="last").drop(columns="_orden")


def priorizar(tabla, criterios=("n_objetivo", "concentracion"), por=ESTRATO, orden_unidades=None,
              soporte="soporte_suficiente"):
    """Frentes y orden dentro de cada estrato (los estratos no se comparan entre sí).

    `frente`: frentes principales, solo con las unidades que cumplen `soporte`.
    `frente_exploratorio`: clasificación exploratoria con todas las unidades con al menos un comentario.
    Todas las unidades permanecen en la salida (NaN si no entran en el cálculo).
    """
    partes = []
    for _, g in tabla.groupby(list(por), sort=True):
        fr, nd = frentes_pareto(g, criterios, elegibles=g[soporte] & (g["n_aspecto"] > 0))
        fe, ne = frentes_pareto(g, criterios, elegibles=g["n_aspecto"] > 0)
        g = g.assign(frente=fr, n_dominados=nd, frente_exploratorio=fe, n_dominados_exploratorio=ne)
        partes.append(ordenar_por_frente(g, orden_unidades or list(dict.fromkeys(tabla["unidad"]))))
    return pd.concat(partes, ignore_index=True)


# ---------------------------------------------------------------- recurrencia temporal
def asignar_periodo(cobertura, metadatos, freq="Q", tolerancia_dias=7):
    """Añade `periodo` desde `RecordedDate` y marca `periodo_completo`: el intervalo observado de la encuesta cubre
    el período, con una tolerancia de `tolerancia_dias` en los extremos. Se aplica por encuesta."""
    c = cobertura.merge(metadatos[["ResponseID", "RecordedDate"]], on="ResponseID", how="left", validate="one_to_one")
    fecha = pd.to_datetime(c["RecordedDate"], format="mixed")
    if fecha.isna().any():
        raise ValueError("Fechas ausentes o no interpretables")
    c["periodo"] = fecha.dt.to_period(freq).astype(str)
    tol = pd.Timedelta(days=tolerancia_dias)
    completo = {}
    for enc, f in fecha.groupby(c["encuesta"]):
        for per in f.dt.to_period(freq).unique():
            completo[(enc, str(per))] = bool(per.start_time >= f.min().normalize() - tol and per.end_time <= f.max() + tol)
    c["periodo_completo"] = [completo[(e, p)] for e, p in zip(c["encuesta"], c["periodo"])]
    return c


def recurrencia(tabla_periodo, por=("encuesta", "intencion")):
    """Por (estrato, unidad), sobre períodos completos y con soporte: n de períodos, períodos en frente 1,
    persistencia (= proporción en frente 1) y pendiente descriptiva (MCO) de la concentración por período."""
    t = tabla_periodo[tabla_periodo["soporte_suficiente"] & (tabla_periodo["n_aspecto"] > 0)].copy()
    t["_i"] = t.groupby(list(por))["periodo"].transform(lambda s: s.rank(method="dense") - 1)

    def resumen(g):
        pend = np.polyfit(g["_i"], g["concentracion"], 1)[0] if g["_i"].nunique() >= 2 else np.nan
        return pd.Series({"n_periodos": len(g), "n_periodos_frente1": int((g["frente"] == 1).sum()),
                          "persistencia": (g["frente"] == 1).mean(), "pendiente_concentracion": pend})
    return t.groupby([*por, "unidad"]).apply(resumen, include_groups=False).reset_index()
