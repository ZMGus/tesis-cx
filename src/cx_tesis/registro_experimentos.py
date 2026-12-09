"""Fichas técnicas reproducibles de experimentos (polaridad, Fase P1 en adelante).

Cada experimento guarda una ficha JSON con seis bloques fijos:
  A `procedencia_datos`, B `preprocesamiento`, C/D `parametros_modelo`,
  E `entorno`, F `resultados`.
Los parámetros deben registrarse con sus valores **efectivos** (p. ej.
`estimador.get_params(deep=True)` o la configuración real del Trainer), nunca
con valores propuestos o supuestos. Los bloques sin datos quedan en `None`.

- `entorno`: versiones, GPU, commit de Git y fecha (sin rutas personales).
- `serializar`: convierte objetos de numpy/sklearn/torch a JSON.
- `nueva_ficha`: estructura vacía de una ficha.
- `guardar_ficha`: escribe la ficha (.json) y un resumen (.md) sin sobrescribir.
"""
import json
import platform
import subprocess
import uuid
from datetime import datetime
from importlib.metadata import PackageNotFoundError, version

from cx_tesis.modelado import guardar_sin_sobrescribir
from cx_tesis.rutas import RAIZ

BLOQUES = ("procedencia_datos", "preprocesamiento", "parametros_modelo", "entorno", "resultados")
PAQUETES = ("numpy", "pandas", "scikit-learn", "joblib", "torch", "transformers", "tokenizers",
            "iterative-stratification")


def _version(paquete):
    try:
        return version(paquete)
    except PackageNotFoundError:
        return None


def _git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def entorno(semillas=None, usar_torch=False):
    """Entorno de ejecución. `usar_torch=True` consulta la GPU (importa torch)."""
    gpu = {"consultada": usar_torch}
    if usar_torch:
        import torch
        gpu.update(cuda=torch.cuda.is_available(),
                   dispositivo=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
                   bf16=bool(torch.cuda.is_available() and torch.cuda.is_bf16_supported()))
    return {
        "python": platform.python_version(),
        "sistema": platform.system(),
        "versiones": {p: _version(p) for p in PAQUETES},
        "gpu": gpu,
        "semillas": semillas or {},
        "git_commit": _git("rev-parse", "HEAD"),
        "git_cambios_sin_commit": bool(_git("status", "--porcelain", "--untracked-files=no")),
        "fecha": datetime.now().isoformat(timespec="seconds"),
    }


def serializar(obj):
    """Convierte recursivamente a tipos JSON (numpy, tuplas, clases, objetos con repr)."""
    if isinstance(obj, dict):
        return {str(k): serializar(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set)):
        return [serializar(v) for v in obj]
    if obj is None or isinstance(obj, (bool, int, float, str)):
        return obj
    if hasattr(obj, "item") and callable(obj.item):  # escalares numpy/torch
        return obj.item()
    if isinstance(obj, type):
        return f"{obj.__module__}.{obj.__name__}"
    return repr(obj)


def nueva_ficha(fase, modelo, descripcion, id_experimento=None):
    """Ficha vacía; los bloques se completan con valores efectivos durante la ejecución."""
    return {
        "id_experimento": id_experimento or f"{fase}_{modelo}_{uuid.uuid4().hex[:8]}",
        "fase": fase,
        "modelo": modelo,
        "descripcion": descripcion,
        **{b: None for b in BLOQUES},
    }


def _resumen_md(ficha):
    lineas = [f"# Ficha {ficha['id_experimento']}", "", f"- Fase: {ficha['fase']}",
              f"- Modelo: {ficha['modelo']}", f"- Descripción: {ficha['descripcion']}", ""]
    for b in BLOQUES:
        lineas += [f"## {b}", ""]
        contenido = ficha.get(b)
        if contenido is None:
            lineas += ["(sin datos)", ""]
        else:
            lineas += ["```json", json.dumps(contenido, ensure_ascii=False, indent=1), "```", ""]
    return "\n".join(lineas)


VOLATILES = (("entorno", "fecha"), ("entorno", "git_cambios_sin_commit"), ("resultados", "tiempo_entrenamiento_s"))


def _sin_volatiles(ficha, volatiles):
    f = json.loads(json.dumps(serializar(ficha)))
    for bloque, clave in volatiles:
        if isinstance(f.get(bloque), dict):
            f[bloque].pop(clave, None)
    return f


def guardar_ficha_reproducible(ficha, directorio, nombre, volatiles=VOLATILES):
    """Como `guardar_ficha`, pero si la ficha existe y solo difiere en campos volátiles
    (fecha, duración), conserva la original y devuelve "sin cambios (volátiles conservados)"."""
    ruta = directorio / f"{nombre}.json"
    if ruta.exists():
        previa = json.loads(ruta.read_text(encoding="utf-8"))
        if _sin_volatiles(previa, volatiles) == _sin_volatiles(ficha, volatiles):
            return {"json": "sin cambios (volátiles conservados)", "md": "sin cambios (volátiles conservados)"}
        raise FileExistsError(f"{ruta.name} existe con contenido no volátil distinto; use una nueva versión.")
    return guardar_ficha(ficha, directorio, nombre)


def guardar_ficha(ficha, directorio, nombre):
    """Escribe `<nombre>.json` y `<nombre>.md`; nunca sobrescribe un contenido distinto."""
    texto_json = json.dumps(serializar(ficha), ensure_ascii=False, indent=1) + "\n"
    return {
        "json": guardar_sin_sobrescribir(texto_json, directorio / f"{nombre}.json"),
        "md": guardar_sin_sobrescribir(_resumen_md(serializar(ficha)) + "\n", directorio / f"{nombre}.md"),
    }
