"""Verificación del entorno `tesis-cx`.

Comprueba intérprete, versiones de las dependencias, rutas de caché/artefactos
fuera de Google Drive y disponibilidad de la GPU con una operación CUDA básica
(no entrena modelos). Devuelve código de salida 1 si alguna comprobación falla.

Uso (desde la raíz del proyecto):
    conda run -n tesis-cx python entorno/verificar_entorno.py
"""
import importlib.metadata as metadata
import os
import platform
import sys
from pathlib import Path

ENTORNO_ESPERADO = "tesis-cx"
PYTHON_ESPERADO = (3, 12)
UNIDAD_GOOGLE_DRIVE = "H:"
PAQUETES = [
    "numpy", "pandas", "scipy", "scikit-learn", "matplotlib", "seaborn",
    "openpyxl", "joblib", "tqdm", "nltk", "unidecode", "ipykernel", "ipywidgets",
    "torch", "transformers", "tokenizers", "huggingface-hub", "safetensors",
    "datasets", "accelerate", "evaluate",
]
VARIABLES = ["HF_HOME", "TESIS_CX_ARTEFACTOS", "PYTHONHASHSEED"]

fallos = []


def comprobar(condicion, mensaje):
    print(f"  [{'OK' if condicion else 'FALLO'}] {mensaje}")
    if not condicion:
        fallos.append(mensaje)


def seccion(titulo):
    print(f"\n== {titulo} ==")


seccion("Intérprete")
print(f"  ejecutable: {sys.executable}")
print(f"  versión:    {sys.version.split()[0]}")
print(f"  sistema:    {platform.platform()}")
comprobar(Path(sys.prefix).name == ENTORNO_ESPERADO, f"entorno activo = {ENTORNO_ESPERADO}")
comprobar(sys.version_info[:2] == PYTHON_ESPERADO, "Python 3.12")
comprobar(not sys.prefix.upper().startswith(UNIDAD_GOOGLE_DRIVE), "entorno fuera de Google Drive")

seccion("Dependencias")
for paquete in PAQUETES:
    try:
        print(f"  {paquete}=={metadata.version(paquete)}")
    except metadata.PackageNotFoundError:
        comprobar(False, f"{paquete} instalado")

seccion("Variables de entorno y rutas")
for nombre in VARIABLES:
    valor = os.environ.get(nombre)
    comprobar(valor is not None, f"{nombre} = {valor}")
for nombre in ["HF_HOME", "TESIS_CX_ARTEFACTOS"]:
    valor = os.environ.get(nombre, "")
    comprobar(bool(valor) and not valor.upper().startswith(UNIDAD_GOOGLE_DRIVE),
              f"{nombre} fuera de Google Drive")

seccion("GPU / CUDA")
import torch  # noqa: E402

print(f"  torch {torch.__version__} | CUDA build {torch.version.cuda} | "
      f"cuDNN {torch.backends.cudnn.version()}")
comprobar(torch.cuda.is_available(), "torch.cuda.is_available()")
if torch.cuda.is_available():
    propiedades = torch.cuda.get_device_properties(0)
    print(f"  dispositivo: {propiedades.name} | VRAM {propiedades.total_memory / 1024**3:.1f} GB | "
          f"capacidad {propiedades.major}.{propiedades.minor} | bf16 {torch.cuda.is_bf16_supported()}")
    # Operación básica: producto matricial en GPU comparado con CPU.
    generador = torch.Generator().manual_seed(42)
    a = torch.randn(512, 512, generator=generador)
    b = torch.randn(512, 512, generator=generador)
    resultado_gpu = (a.cuda() @ b.cuda()).cpu()
    torch.cuda.synchronize()
    error = (resultado_gpu - a @ b).abs().max().item()
    comprobar(error < 1e-2, f"matmul 512x512 GPU vs CPU (error máx {error:.2e})")

seccion("Resultado")
if fallos:
    print(f"  {len(fallos)} comprobación(es) fallida(s):")
    for fallo in fallos:
        print(f"   - {fallo}")
    sys.exit(1)
print("  Todas las comprobaciones superadas.")
