"""Rutas del proyecto. No crea carpetas al importarse."""
from pathlib import Path


def raiz_proyecto(inicio=None):
    """Sube desde `inicio` (por defecto este archivo) hasta hallar la carpeta src/cx_tesis."""
    actual = Path(inicio).resolve() if inicio is not None else Path(__file__).resolve()
    for carpeta in [actual, *actual.parents]:
        if (carpeta / "src" / "cx_tesis").is_dir():
            return carpeta
    raise FileNotFoundError("No se encontró la carpeta src/cx_tesis en las carpetas superiores.")


RAIZ = raiz_proyecto()
DIR_FUENTE = RAIZ / "datos" / "fuente"
DIR_DERIVADOS = RAIZ / "datos" / "derivados"
DIR_RESULTADOS = RAIZ / "resultados"

# Archivos de la carpeta fuente
XLSX_9000 = DIR_FUENTE / "Base_9000_Respuestas_antigua.xlsx"
XLSX_22000 = DIR_FUENTE / "Base_22000_respeustas_nueva.xlsx"
CSV_V085 = DIR_FUENTE / "Base_CX_v08_5_consolidada_ronda6_3650_ajuste_historico.csv"
XLSX_DICCIONARIO = DIR_FUENTE / "Diccionario_CX_v08_2_piloto2_consolidado.xlsx"
PDF_TESIS = DIR_FUENTE / "Tesis (2).pdf"

# Archivos en la raíz
XLSX_ANTIGUA = RAIZ / "Base_Antigua.xlsx"
XLSX_NUEVA = RAIZ / "Base_Nueva.xlsx"
CSV_COMENTARIOS = RAIZ / "base_comentarios_CX.csv"
NB_PREPARACION = RAIZ / "Preparacion_comentarios_CX.ipynb"
NB_PRUEBA = RAIZ / "prueba.ipynb"

# Derivados de E0 (con ResponseID: solo en datos/derivados, ignorado por Git)
CSV_RESOLUCION = DIR_DERIVADOS / "resolucion_multicampo_v01.csv"
CSV_REPRODUCIDA = DIR_DERIVADOS / "base_comentarios_reproducida_v01.csv"
CSV_METADATOS = DIR_DERIVADOS / "metadatos_respuesta_v01.csv"

# Resultados agregados (sin ID)
JSON_PROCEDENCIA = DIR_RESULTADOS / "procedencia_v01.json"
MD_PROCEDENCIA = DIR_RESULTADOS / "procedencia_v01.md"
