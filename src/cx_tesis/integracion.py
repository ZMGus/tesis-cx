"""Integración de los dos modelos oficiales (Fase P4A): tema (Tulio E4) → polaridad por aspecto (Tulio T1).

Orden de operaciones (sin cambios respecto de los protocolos 7A y P3A):
1. `puntuar_tematico`: sigmoide de Tulio E4 sobre el comentario (truncado a 56), redondeo a 6 decimales
   (transcripción literal de `puntuar_transformer` del notebook 18).
2. `predecir_tematico`: `puntuación > umbral` (estricto, 0,5 en las 17) y `aplicar_jerarquia`
   (una subcategoría positiva activa su categoría padre).
3. `construir_pares`: un par por etiqueta **predicha** activa; un comentario sin etiquetas no genera pares.
4. `polaridad_de_pares`: `polaridad.inferir_tulio` (par aspecto–comentario, argmax; sin umbrales).
5. `a_formato_ancho`: vista derivada (una fila por comentario) del formato largo canónico.

Las polaridades no se heredan entre padre e hija: cada par se clasifica por separado.
Las puntuaciones son salidas del modelo, no probabilidades calibradas.

Reproducibilidad (procedimiento congelado: bf16 `autocast`, relleno dinámico por lote, lote 32, orden de entrada):
- una ejecución completa con las mismas entradas, en el mismo orden y lote, se reproduce (diferencias ≈ 1e-7);
- la puntuación de una entrada individual NO es invariante a la composición del lote: con otros agrupamientos se
  observaron |Δp| de hasta ~0,04 y, raramente, cambios de etiqueta en decisiones próximas al límite (P4A).
"""
import numpy as np
import pandas as pd

from cx_tesis.modelado import aplicar_jerarquia
from cx_tesis.polaridad import CLASES, inferir_tulio

COLUMNAS_LARGO = ["ResponseID", "orden_aspecto", "etiqueta", "codigo", "nombre_etiqueta", "nivel", "etiqueta_padre",
                  "aspecto", "puntuacion_tematica", "polaridad_pred", "clase_id_pred", "p_negativa", "p_neutra", "p_positiva"]


def puntuar_tematico(dir_modelo, textos, max_len=56, batch=32, bf16=True, dispositivo="cuda"):
    """Puntuaciones sigmoide (redondeadas a 6 decimales) y etiquetas (id2label) de Tulio E4."""
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(dir_modelo)
    modelo = AutoModelForSequenceClassification.from_pretrained(dir_modelo).to(dispositivo).eval()
    etiquetas = [modelo.config.id2label[i] for i in range(modelo.config.num_labels)]
    cod = tok(list(textos), truncation=True, max_length=max_len)
    salida = []
    with torch.no_grad():
        for i in range(0, len(cod["input_ids"]), batch):
            fin = min(i + batch, len(cod["input_ids"]))
            lote = tok.pad([{"input_ids": cod["input_ids"][j], "attention_mask": cod["attention_mask"][j]} for j in range(i, fin)],
                           return_tensors="pt")
            lote = {k: v.to(dispositivo) for k, v in lote.items()}
            with torch.autocast("cuda", dtype=torch.bfloat16, enabled=bf16):
                z = modelo(input_ids=lote["input_ids"], attention_mask=lote["attention_mask"]).logits.float()
            salida.append(torch.sigmoid(z).cpu().numpy())
    del modelo
    torch.cuda.empty_cache()
    return np.round(np.vstack(salida), 6), etiquetas


def predecir_tematico(S, umbrales, etiquetas):
    """Binarización oficial (estricta) y corrección jerárquica."""
    return aplicar_jerarquia((np.asarray(S) > np.asarray(umbrales, dtype=float)).astype(int), etiquetas)


def construir_pares(ids, textos, Y_pred, S, etiquetas, taxonomia, descripciones):
    """Formato largo sin polaridad: una fila por (comentario, etiqueta predicha activa), en el orden de `etiquetas`."""
    Y_pred, S = np.asarray(Y_pred), np.asarray(S)
    if Y_pred.shape != (len(ids), len(etiquetas)):
        raise ValueError("Dimensiones de Y_pred inconsistentes")
    filas = []
    for i, (rid, texto) in enumerate(zip(ids, textos)):
        for j in np.flatnonzero(Y_pred[i]):
            e = etiquetas[j]
            filas.append({"ResponseID": rid, "orden_aspecto": int(j), "etiqueta": e, "codigo": taxonomia[e]["codigo"],
                          "nombre_etiqueta": taxonomia[e]["nombre"], "nivel": "categoria" if e.startswith("cat_") else "subcategoria",
                          "etiqueta_padre": taxonomia[e].get("padre") or "", "aspecto": descripciones[e],
                          "puntuacion_tematica": float(S[i, j]), "Comentario": texto})
    return pd.DataFrame(filas, columns=[*COLUMNAS_LARGO[:9], "Comentario"])


def polaridad_de_pares(pares, dir_polaridad, max_len, batch=32):
    """Añade la polaridad predicha (argmax) y sus puntuaciones a cada par."""
    pares = pares.copy()
    if len(pares) == 0:
        for c in COLUMNAS_LARGO[9:]:
            pares[c] = pd.Series(dtype=float if c.startswith("p_") else object)
        return pares
    P, id2label = inferir_tulio(dir_polaridad, pares["aspecto"], pares["Comentario"], max_len, batch=batch)
    if [id2label[i] for i in range(len(CLASES))] != CLASES:
        raise ValueError(f"Etiquetas de polaridad inesperadas: {id2label}")
    pares["clase_id_pred"] = P.argmax(1)
    pares["polaridad_pred"] = [CLASES[k] for k in pares["clase_id_pred"]]
    for k, c in enumerate(CLASES):
        pares[f"p_{c}"] = P[:, k].round(6)
    return pares


def a_formato_ancho(largo, ids, etiquetas):
    """Una fila por comentario: `tema_<etiqueta>` (0/1) y `pol_<etiqueta>` (polaridad o vacío)."""
    ancho = pd.DataFrame({"ResponseID": list(ids)})
    for e in etiquetas:
        sub = largo.loc[largo["etiqueta"] == e].set_index("ResponseID")["polaridad_pred"]
        ancho[f"tema_{e}"] = ancho["ResponseID"].isin(sub.index).astype(int)
        ancho[f"pol_{e}"] = ancho["ResponseID"].map(sub).fillna("")
    ancho["n_aspectos"] = ancho[[f"tema_{e}" for e in etiquetas]].sum(axis=1)
    return ancho


def pipeline_integrado(ids, textos, dir_tematico, umbrales, dir_polaridad, taxonomia, descripciones, max_len_tematico=56,
                       max_len_polaridad=80, batch=32):
    """Cadena completa. Devuelve (largo canónico sin el texto, ancho, puntuaciones temáticas, etiquetas)."""
    S, etiquetas = puntuar_tematico(dir_tematico, textos, max_len=max_len_tematico, batch=batch)
    if etiquetas != list(taxonomia):
        raise ValueError("Las etiquetas del modelo temático no coinciden con la taxonomía de polaridad")
    Y = predecir_tematico(S, umbrales, etiquetas)
    pares = construir_pares(ids, textos, Y, S, etiquetas, taxonomia, descripciones)
    largo = polaridad_de_pares(pares, dir_polaridad, max_len_polaridad, batch=batch)[COLUMNAS_LARGO]
    return largo, a_formato_ancho(largo, ids, etiquetas), S, etiquetas
