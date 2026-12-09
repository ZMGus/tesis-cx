"""Utilidades de la tarea de polaridad por aspecto (Fase P2).

- `cargar_pares_desarrollo`: lee el conjunto de pares de P1 verificando su hash contra el
  manifiesto P1 y descarta test **al cargar** (solo devuelve train y val).
- `descripciones_aspecto`: texto del aspecto con su padre explícito ("Padre > Sub").
- `pesos_clase`: w_c = clip(sqrt(N_max / N_c), 1, 5), calculado con las etiquetas recibidas.
- `metricas_polaridad`: Macro-F1, Weighted-F1, accuracy, P/R/F1 por clase, matriz 3x3 y
  distribución de predicciones.
- `bootstrap_agrupado`: réplicas por grupo (pesos de remuestreo por grupo, emparejadas
  entre modelos) para Macro-F1 y F1 de neutra.
"""
import hashlib
import json

import numpy as np
import pandas as pd
import scipy.sparse as sp
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_recall_fscore_support)

CLASES = ["negativa", "neutra", "positiva"]          # clase_id 0, 1, 2 (manifiesto P1)
PESO_MIN, PESO_MAX = 1.0, 5.0


def cargar_pares_desarrollo(ruta_pares, ruta_manifiesto_p1):
    """(pares de train+val, procedencia). Verifica hash y codificación; nunca devuelve test."""
    manifiesto = json.loads(ruta_manifiesto_p1.read_text(encoding="utf-8"))
    sha = hashlib.sha256(ruta_pares.read_bytes()).hexdigest()
    if sha != manifiesto["procedencia"]["sha256_pares"]:
        raise ValueError("El conjunto de pares no coincide con el manifiesto P1.")
    if manifiesto["codificacion_clases"] != {c: i for i, c in enumerate(CLASES)}:
        raise ValueError("Codificación de clases distinta de la de P1.")
    pares = pd.read_csv(ruta_pares, sep=";", dtype=str, keep_default_na=False)
    pares = pares.loc[pares["particion"].isin(["train", "val"])].reset_index(drop=True)
    pares["clase_id"] = pares["clase_id"].astype(int)
    pares["grupo_id_e2"] = pares["grupo_id_e2"].astype(int)
    if set(pares["particion"]) != {"train", "val"}:
        raise ValueError("Particiones inesperadas tras descartar test.")
    procedencia = {"archivo_pares": ruta_pares.name, "sha256_pares": sha,
                   "manifiesto_p1": ruta_manifiesto_p1.name,
                   "sha256_manifiesto_p1": hashlib.sha256(ruta_manifiesto_p1.read_bytes()).hexdigest(),
                   "fuente_original": manifiesto["procedencia"]["archivo_fuente"],
                   "sha256_fuente_original": manifiesto["procedencia"]["sha256_fuente"],
                   "particiones_cargadas": ["train", "val"]}
    return pares, procedencia, manifiesto


def descripciones_aspecto(taxonomia):
    """{etiqueta: "Nombre"} para categorías y {etiqueta: "Nombre padre > Nombre"} para subcategorías."""
    desc = {}
    for e, t in taxonomia.items():
        padre = t.get("padre")
        desc[e] = f"{taxonomia[padre]['nombre']} > {t['nombre']}" if padre else t["nombre"]
    return desc


def pesos_clase(y, n_clases=3):
    """Pesos relativos por clase: clip(sqrt(N_max / N_c), 1, 5) con los conteos de `y`."""
    conteos = np.bincount(np.asarray(y), minlength=n_clases).astype(float)
    if (conteos == 0).any():
        raise ValueError(f"Alguna clase sin ejemplos: {conteos}")
    return np.clip(np.sqrt(conteos.max() / conteos), PESO_MIN, PESO_MAX)


def metricas_polaridad(y_true, y_pred, pesos_muestra=None):
    """Métricas multiclase (redondeadas a 4 decimales) con `zero_division=0`."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    etiquetas = list(range(len(CLASES)))
    kw = {"labels": etiquetas, "zero_division": 0, "sample_weight": pesos_muestra}
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, **kw)
    cm = confusion_matrix(y_true, y_pred, labels=etiquetas)
    return {
        "macro_f1": round(float(f1_score(y_true, y_pred, average="macro", **kw)), 4),
        "weighted_f1": round(float(f1_score(y_true, y_pred, average="weighted", **kw)), 4),
        "accuracy": round(float(accuracy_score(y_true, y_pred, sample_weight=pesos_muestra)), 4),
        "por_clase": {c: {"precision": round(float(p[i]), 4), "recall": round(float(r[i]), 4),
                          "f1": round(float(f[i]), 4), "soporte": int(cm[i].sum())} for i, c in enumerate(CLASES)},
        "matriz_confusion": {"filas_real_columnas_pred": CLASES, "valores": cm.tolist()},
        "distribucion_predicciones": {c: int((y_pred == i).sum()) for i, c in enumerate(CLASES)},
    }


def _f1_ponderado(y, pred, w):
    """Macro-F1 y F1 por clase con pesos de muestra (vectorizado para bootstrap)."""
    f1 = []
    for c in range(len(CLASES)):
        tp = (w * ((pred == c) & (y == c))).sum()
        fp = (w * ((pred == c) & (y != c))).sum()
        fn = (w * ((pred != c) & (y == c))).sum()
        f1.append(0.0 if tp == 0 else 2 * tp / (2 * tp + fp + fn))
    return float(np.mean(f1)), f1


def bootstrap_agrupado(y, predicciones, grupos, replicas=2000, semilla=2028, devolver_soporte=False):
    """Bootstrap emparejado por grupo. `predicciones`: {modelo: vector}. Devuelve réplicas
    de Macro-F1 y F1 de neutra por modelo (np.ndarray). Si una clase no tiene ejemplos ni
    predicciones en una réplica, su F1 vale 0 (convención `zero_division=0`, igual que
    `metricas_polaridad`); con `devolver_soporte=True` devuelve además el soporte ponderado
    de cada clase por réplica para informar cuántas réplicas quedaron sin ella."""
    y = np.asarray(y)
    _, idx = np.unique(np.asarray(grupos), return_inverse=True)
    n_grupos = idx.max() + 1
    rng = np.random.default_rng(semilla)
    salida = {m: {"macro_f1": np.empty(replicas), "f1_neutra": np.empty(replicas)} for m in predicciones}
    soporte = np.empty((replicas, len(CLASES)))
    for b in range(replicas):
        conteo = np.bincount(rng.integers(0, n_grupos, n_grupos), minlength=n_grupos)
        w = conteo[idx].astype(float)
        soporte[b] = [w[y == c].sum() for c in range(len(CLASES))]
        for m, pred in predicciones.items():
            macro, f1 = _f1_ponderado(y, np.asarray(pred), w)
            salida[m]["macro_f1"][b], salida[m]["f1_neutra"][b] = macro, f1[1]
    if devolver_soporte:
        return salida, soporte
    return salida


def replicas_sin_soporte(soporte):
    """Número de réplicas en que cada clase no tiene ejemplos (su F1 se toma como 0, `zero_division=0`)."""
    return {c: int((soporte[:, i] == 0).sum()) for i, c in enumerate(CLASES)}


def metricas_por_aspecto(df, y_true, y_pred, min_pares=20, min_por_clase=5):
    """Métricas descriptivas por etiqueta: soporte por clase, comentarios, accuracy y Macro-F1 sobre las
    clases presentes; `suficiente` si hay ≥ `min_pares` pares y cada clase presente tiene ≥ `min_por_clase`."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    filas = []
    for e, s in df.reset_index(drop=True).groupby("etiqueta", sort=False):
        idx = s.index.to_numpy()
        soporte = np.bincount(y_true[idx], minlength=len(CLASES))
        m = metricas_polaridad(y_true[idx], y_pred[idx])
        presentes = [m["por_clase"][c]["f1"] for c, n in zip(CLASES, soporte) if n > 0]
        filas.append({"etiqueta": e, "codigo": s["codigo"].iat[0], "pares": len(idx), "comentarios": int(s["ResponseID"].nunique()),
                      **{f"soporte_{c}": int(n) for c, n in zip(CLASES, soporte)}, "accuracy": m["accuracy"],
                      "macro_f1_clases_presentes": round(float(np.mean(presentes)), 4),
                      "suficiente": bool(len(idx) >= min_pares and all(n == 0 or n >= min_por_clase for n in soporte))})
    return pd.DataFrame(filas).sort_values("codigo").reset_index(drop=True)


COLUMNAS_RL = ["Comentario", "etiqueta", "etiqueta_padre"]


def inferir_rl(pipeline, df):
    """Probabilidades de la regresión logística (columnas en el orden de CLASES). Exige clases 0, 1, 2."""
    if list(pipeline.classes_) != list(range(len(CLASES))):
        raise ValueError(f"Orden de clases inesperado: {pipeline.classes_}")
    return pipeline.predict_proba(df[COLUMNAS_RL])


def inferir_tulio(dir_modelo, aspectos, comentarios, max_len, batch=32, bf16=True, dispositivo="cuda"):
    """Probabilidades softmax de Tulio sobre pares (aspecto, comentario), como en el notebook 21:
    tokenizador oficial con `truncation="only_second"`, relleno dinámico por lote, logits en fp32 bajo
    `autocast` bf16, sin umbrales. Devuelve (probabilidades, id2label del modelo)."""
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(dir_modelo)
    modelo = AutoModelForSequenceClassification.from_pretrained(dir_modelo).to(dispositivo).eval()
    if modelo.config.num_labels != len(CLASES) or [modelo.config.id2label[i] for i in range(len(CLASES))] != CLASES:
        raise ValueError(f"Cabeza o etiquetas inesperadas: {modelo.config.id2label}")
    cod = tok(list(aspectos), list(comentarios), truncation="only_second", max_length=max_len)
    claves = ["input_ids", "attention_mask", "token_type_ids"]
    salida = []
    with torch.no_grad():
        for i in range(0, len(cod["input_ids"]), batch):
            lote = tok.pad([{k: cod[k][j] for k in claves} for j in range(i, min(i + batch, len(cod["input_ids"])))], return_tensors="pt")
            lote = {k: v.to(dispositivo) for k, v in lote.items()}
            with torch.autocast("cuda", dtype=torch.bfloat16, enabled=bf16):
                z = modelo(**lote).logits.float()
            salida.append(torch.softmax(z, dim=-1).cpu().numpy())
    id2label = {int(k): v for k, v in modelo.config.id2label.items()}
    del modelo
    torch.cuda.empty_cache()
    return np.vstack(salida), id2label


class RepresentacionAspecto(BaseEstimator, TransformerMixin):
    """Comentario + aspecto para la regresión logística.

    Columnas requeridas: `Comentario`, `etiqueta`, `etiqueta_padre` (vacía en categorías).
    Salida (dispersa): [TF-IDF(comentario) | one-hot(etiqueta)] y, con `interaccion=True`,
    además un bloque TF-IDF por categoría padre (solo activo en el bloque del padre del par),
    de modo que cada palabra puede tener un peso distinto según la categoría padre.
    El TF-IDF y las categorías se ajustan solo con los datos de `fit`.
    """

    def __init__(self, tfidf_params=None, interaccion=False):
        self.tfidf_params = tfidf_params
        self.interaccion = interaccion

    @staticmethod
    def _padre(X):
        return np.where(X["etiqueta_padre"].to_numpy() == "", X["etiqueta"].to_numpy(), X["etiqueta_padre"].to_numpy())

    def fit(self, X, y=None):
        self.tfidf_ = TfidfVectorizer(**(self.tfidf_params or {})).fit(X["Comentario"])
        self.etiquetas_ = sorted(X["etiqueta"].unique())
        self.padres_ = sorted(set(self._padre(X)))
        return self

    def _one_hot(self, valores, categorias):
        idx = {c: i for i, c in enumerate(categorias)}
        cols = np.array([idx[v] for v in valores])          # KeyError si aparece una categoría no vista
        return sp.csr_matrix((np.ones(len(cols)), (np.arange(len(cols)), cols)), shape=(len(cols), len(categorias)))

    def transform(self, X):
        T = self.tfidf_.transform(X["Comentario"]).tocsr()
        bloques = [T, self._one_hot(X["etiqueta"].to_numpy(), self.etiquetas_)]
        if self.interaccion:
            P = self._one_hot(self._padre(X), self.padres_)
            bloques += [sp.diags(P[:, k].toarray().ravel()) @ T for k in range(len(self.padres_))]
        return sp.hstack(bloques, format="csr")

    def n_caracteristicas(self):
        v = len(self.tfidf_.vocabulary_)
        return {"tfidf": v, "one_hot_etiqueta": len(self.etiquetas_),
                "interaccion_padre": v * len(self.padres_) if self.interaccion else 0}
