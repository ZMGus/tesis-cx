"""Preparación de comentarios CX.

Funciones copiadas literalmente de Preparacion_comentarios_CX.ipynb (celdas de
limpieza, anonimización y preparación), más la unión y el filtro de la celda
final. Una prueba unitaria compara el AST de limpiar_texto y anonimizar_texto
con el notebook para evitar divergencias.
"""
import re
import unicodedata

import pandas as pd

# Aquí se incorporan nombres completos, direcciones u otros textos identificables
# encontrados durante la revisión. Se excluyen palabras generales del servicio.
DATOS_A_OCULTAR = []

MAPA_ANTIGUO = {"ResponseId": "ResponseID", "Q4": "Promotor",
                "Q2": "Detractor", "Q3": "Neutro"}
MAPA_NUEVO = {"ResponseId": "ResponseID", "QID40": "Promotor",
              "QID4": "Detractor", "QID39": "Neutro"}

def limpiar_texto(texto):
    if pd.isna(texto):
        return ""
    texto = unicodedata.normalize("NFC", str(texto))
    texto = re.sub(r"\s+", " ", texto).strip()
    if not any(letra.isalpha() for letra in texto):
        return ""
    return texto

def anonimizar_texto(texto):
    # Nombres u otros textos específicos identificados en la revisión humana.
    for dato in sorted(DATOS_A_OCULTAR, key=len, reverse=True):
        if dato.strip():
            texto = re.sub(re.escape(dato.strip()), "[DATO_PERSONAL]", texto,
                           flags=re.IGNORECASE)

    texto = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[CORREO]", texto)
    texto = re.sub(r"https?://\S+|www\.\S+", "[ENLACE]", texto,
                   flags=re.IGNORECASE)
    texto = re.sub(r"(?<!\w)(?:\d{1,2}\.\d{3}\.\d{3}|\d{7,8})\s*-\s*[\dkK](?!\w)",
                   "[RUT]", texto)
    texto = re.sub(r"(?i)\b(cuenta(?:\s+(?:rut|corriente|vista|de ahorro))?\s*(?:n[°ºo.]?\s*)?[:#-]?\s*)\d(?:[ .-]?\d){5,17}(?!\d)",
                   r"\1[CUENTA]", texto)
    texto = re.sub(r"(?<!\w)(?:\+?56[ .-]?)?[29](?:[ .-]?\d){8}(?!\w)",
                   "[TELEFONO]", texto)
    return texto

COLUMNAS_TEXTO = ["Detractor", "Neutro", "Promotor"]

def preparar_base(datos, mapa, origen):
    base = datos.rename(columns=mapa).copy()
    base["BaseOrigen"] = origen

    for columna in COLUMNAS_TEXTO:
        base[columna] = base[columna].map(limpiar_texto).map(anonimizar_texto)

    # Se obtiene el código original de cada columna: por ejemplo Detractor -> Q2.
    campos_originales = {nombre: codigo for codigo, nombre in mapa.items()}
    base["OrigenComentario"] = base.apply(
        lambda fila: " | ".join(campos_originales[c] for c in COLUMNAS_TEXTO
                                if fila[c] != ""), axis=1)
    base["Comentario"] = base[COLUMNAS_TEXTO].apply(
        lambda fila: " | ".join(texto for texto in fila if texto != ""), axis=1)
    return base


def unir_y_filtrar(antigua_limpia, nueva_limpia):
    """Replica la unión y el filtro del notebook original (celda de unión)."""
    base_unida = pd.concat([antigua_limpia, nueva_limpia], ignore_index=True)
    base_final = base_unida.loc[base_unida["Comentario"] != ""].copy()
    base_final = base_final[["ResponseID", "Promotor", "Detractor", "Neutro",
                             "Comentario", "BaseOrigen", "OrigenComentario"]]
    return base_final.reset_index(drop=True)
