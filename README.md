# Modelo analítico de priorización automática de hallazgos en CX

Código, notebooks y resultados agregados del trabajo de titulación *«Modelo Analítico de Priorización Automática de Hallazgos en CX para la Generación de Insights Accionables»* (Ingeniería Civil en Informática, Universidad Técnica Federico Santa María).

El trabajo clasifica comentarios abiertos de encuestas de experiencia de cliente de una mutualidad chilena en una taxonomía temática multietiqueta, asigna una polaridad a cada par comentario–aspecto y prioriza los hallazgos mediante frentes de Pareto.

## Disponibilidad de los datos

Los comentarios de los clientes son **confidenciales** y no se incluyen en este repositorio. Tampoco se incluyen identificadores de respuesta, bases intermedias ni pesos de modelos entrenados. Las rutas que esperan los notebooks (`datos/fuente/` y `datos/derivados/`) se definen en [`src/cx_tesis/rutas.py`](src/cx_tesis/rutas.py).

La carpeta `resultados/` contiene solo salidas agregadas: métricas, configuraciones, manifiestos con huellas SHA-256, tablas de indicadores y figuras. Ninguna contiene texto de comentarios.

## Estructura

| Carpeta | Contenido |
|---|---|
| `Preparacion_comentarios_CX.ipynb` | Unión, limpieza básica y ocultamiento de identificadores de la base de comentarios (etapa inicial). |
| `notebooks/` | Notebooks numerados en orden de ejecución (ver tabla siguiente). |
| `src/cx_tesis/` | Módulos reutilizables: rutas, procedencia, particiones, modelado, polaridad, integración, priorización y registro de experimentos. |
| `tests/` | Pruebas unitarias de los módulos (`python -m unittest discover tests`). Las que necesitan datos se omiten si estos no están. |
| `docs/` | Especificación de la priorización (P5B), cuyo SHA-256 verifican los notebooks 27 a 30. |
| `entorno/` | Definición del entorno, versiones fijadas y script de verificación. |
| `resultados/` | Salidas agregadas de cada etapa (`figuras/`, `p2_fichas/` y archivos `.csv`, `.json` y `.md`). |

### Orden de los notebooks

| Notebooks | Etapa |
|---|---|
| `Preparacion_comentarios_CX` | Preparación de la base |
| 01 | Procedencia y huellas de las fuentes |
| 02 | Particiones estratificadas (entrenamiento, validación y prueba) |
| 03–05 | Modelos clásicos: regresión logística, SVM y Naive Bayes |
| 06–07 | BERT multietiqueta (Tulio y BETO) |
| 08–14 | Diagnóstico y ajuste de umbrales, ponderación de clases y optimización de modelos clásicos |
| 15–16 | Ajuste fino de Tulio y BETO |
| 17 | Estabilidad de los modelos finalistas entre semillas |
| 18a, 18 | Congelación de la configuración y evaluación final en prueba |
| 19–24 | Polaridad: preparación, modelos, comparación, congelación y evaluación final |
| 25–26 | Integración tema–polaridad e inferencia sobre el corpus completo |
| 27–30 | Indicadores, priorización por frentes de Pareto, validación y hallazgos |

Notas:

- `09_ajuste_umbrales_v01` ajusta los umbrales de Tulio y BETO, y `09_ajuste_umbrales_v02` los de los modelos clásicos, con la comparación consolidada de los cinco modelos. Son etapas distintas, no versiones sucesivas.
- `24_polaridad_evaluacion_final_p3b_v01_ejecutado.ipynb` es la copia con las salidas de la ejecución registrada. La versión sin sufijo es el mismo notebook sin salidas.

## Entorno

Se usaron Python 3.12, Windows 11 y una GPU NVIDIA con CUDA 12.6 (vía las ruedas de PyTorch).

```bash
conda env create -f entorno/environment.yml
conda activate tesis-cx
python -m pip install -r entorno/requirements-base.txt
python -m pip install -r entorno/requirements-dl.txt
python -m pip install -r entorno/requirements-e2.txt
```

Antes de ejecutar se deben definir dos variables de entorno: `HF_HOME` (caché de Hugging Face) y `TESIS_CX_ARTEFACTOS` (carpeta para pesos y artefactos pesados). Luego se comprueba el entorno con:

```bash
python entorno/verificar_entorno.py
```

Las versiones exactas del entorno de referencia están en `entorno/requirements.lock_20261018.txt`, `entorno/environment.lock_20261018.yml` y `entorno/conda-explicit_20261018.txt`.

## Reproducibilidad

- Cada notebook verifica el SHA-256 de sus entradas y del código del que depende antes de calcular. Además, no sobrescribe salidas existentes: para regenerar una salida hay que mover antes la versión anterior.
- Los notebooks 01 a 27 necesitan los datos confidenciales. Sin ellos se pueden revisar el código, las salidas guardadas y los resultados agregados, pero no ejecutarlos.
- `28_priorizacion_hallazgos_p5d_v01.ipynb` se puede ejecutar **sin datos**, porque solo lee archivos de `resultados/` (`p5b_priorizacion_config_v01.json` y las tablas `p5c_*`). Para comprobarlo:
  1. mover a otra carpeta las salidas `resultados/p5d_*` y `resultados/figuras/p5d_*`;
  2. ejecutar el notebook completo.

  Las tablas, el resumen y las cuatro figuras regeneradas coinciden byte a byte con las publicadas. En el manifiesto solo cambian la fecha de ejecución y el commit de git.
- Git conserva los archivos byte a byte (`.gitattributes`), para que las huellas SHA-256 coincidan en cualquier sistema operativo.
