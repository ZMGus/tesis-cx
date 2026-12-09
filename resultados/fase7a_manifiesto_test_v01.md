# Fase 7A — Manifiesto de evaluación final en test (v01)

SHA-256 del contenido: `39b847546f3b29d42395c6d178e417861c5c9c2984779b9d2e171d1ed0387972`. Commit base: `ec6836fc0f`. Modelo oficial: **Tulio E4**.

## Modelos congelados
| modelo | tipo | fuente | escala | umbrales | val micro_f1 | val macro_f1 |
|---|---|---|---|---|---|---|
| Tulio E4 | transformer | Fase 5A (DEC-019) | probabilidad (sigmoide) | 0,5 (todas) | 0.8468 | 0.8174 |
| BETO E4 | transformer | Fase 5B (DEC-020) | probabilidad (sigmoide) | 0,5 (todas) | 0.8259 | 0.7782 |
| SVM 3B | clásico | Fase 3B (DEC-017) | decision_function | por etiqueta (-0.4 a 0.1) | 0.7082 | 0.6744 |
| RL 3A | clásico | Fase 3A (DEC-016); elegida por el responsable (DEC-021) | predict_proba | 0,5 (todas) | 0.7003 | 0.671 |
| NB 3B | clásico | Fase 3B (DEC-017) | predict_proba | por etiqueta (0.1 a 0.6) | 0.6621 | 0.6165 |

## Artefactos (SHA-256)
- **Tulio E4** (`fase5a_tulio_finetuning_v01`): `config.json` `35cb556b76c7fcaa…`; `metadatos_fase5a.json` `beffefd2408abed2…`; `model.safetensors` `305e47e326f28560…`; `special_tokens_map.json` `5aa43c2f985a2529…`; `tokenizer.json` `e1091ebf4e6f16ae…`; `tokenizer_config.json` `da90051f8523f328…`; `vocab.txt` `b8f1c939e21273bd…`
- **BETO E4** (`fase5b_beto_finetuning_v01`): `config.json` `35cb556b76c7fcaa…`; `metadatos_fase5b.json` `48baaaf2038483b5…`; `model.safetensors` `32ffd3188e22ffff…`; `special_tokens_map.json` `5aa43c2f985a2529…`; `tokenizer.json` `e1091ebf4e6f16ae…`; `tokenizer_config.json` `92ac3907ac39a706…`; `vocab.txt` `b8f1c939e21273bd…`
- **SVM 3B** (`fase7a_svm_3b_v01`): `pipeline.joblib` `30728833ff828262…`; `metadatos.json` `21861402291fc0da…`
- **RL 3A** (`fase7a_rl_3a_v01`): `pipeline.joblib` `d5bc3228ed2d07b5…`; `metadatos.json` `a2f8784225026fee…`
- **NB 3B** (`fase7a_nb_3b_v01`): `pipeline.joblib` `4589d9587e10cea4…`; `metadatos.json` `fb74105a93fb3b35…`

## Umbrales por etiqueta
| etiqueta | Tulio E4 | BETO E4 | SVM 3B | RL 3A | NB 3B |
|---|---|---|---|---|---|
| cat_tiempos_general | 0.5 | 0.5 | -0.2 | 0.5 | 0.6 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.5 | 0.5 | -0.2 | 0.5 | 0.35 |
| sub_tiempos_general_tiempos_atencion | 0.5 | 0.5 | -0.2 | 0.5 | 0.1 |
| cat_monto_calculo_pago | 0.5 | 0.5 | -0.2 | 0.5 | 0.25 |
| cat_periodicidad_fraccionamiento_pago | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| cat_informacion_comunicacion | 0.5 | 0.5 | 0.1 | 0.5 | 0.35 |
| sub_informacion_comunicacion_avisos_estado | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| sub_informacion_comunicacion_requisitos | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| sub_informacion_comunicacion_detalle_pago | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| cat_gestion_tramites_documentos | 0.5 | 0.5 | -0.2 | 0.5 | 0.25 |
| cat_calidad_de_atencion | 0.5 | 0.5 | -0.2 | 0.5 | 0.35 |
| sub_calidad_de_atencion_amabilidad_trato | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| sub_calidad_de_atencion_consultas_resolucion | 0.5 | 0.5 | -0.2 | 0.5 | 0.15 |
| sub_calidad_de_atencion_medica_reposo | 0.5 | 0.5 | -0.4 | 0.5 | 0.15 |
| cat_canales_digitales | 0.5 | 0.5 | -0.3 | 0.5 | 0.1 |
| cat_medio_pago_cuenta_destino | 0.5 | 0.5 | -0.2 | 0.5 | 0.25 |
| cat_valoracion_general_servicio | 0.5 | 0.5 | 0.1 | 0.5 | 0.15 |

## Orden de operaciones
1. puntuar las 17 etiquetas
2. redondear a 6 decimales
3. binarizar: puntuación > umbral de la etiqueta (estricto)
4. corrección jerárquica: una subcategoría positiva activa su categoría
5. métricas

## Particiones (E2)
Tamaños {'train': 2625, 'val': 510, 'test': 514}; semilla 42; asignaciones `b826527854390ba6…`; base `59b5852b0ce9f067…`.

## Protocolo de test
- **particion:** test de E2 (514 registros); sin otros registros
- **evaluaciones:** una única evaluación; solo se permite una reejecución idéntica para verificar reproducibilidad
- **control_previo:** los 5 modelos deben reproducir exactamente sus puntuaciones de validation congeladas antes de cargar test
- **metricas_globales:** ['micro_f1', 'macro_f1', 'micro_precision', 'micro_recall', 'macro_precision', 'macro_recall', 'samples_f1', 'hamming_loss', 'exact_match', 'ap_macro']
- **metricas_por_etiqueta:** ['precision', 'recall', 'f1', 'soporte', 'predichos', 'ap']
- **ap:** average_precision_score por etiqueta sobre la puntuación jerárquica (máx. de la categoría y sus subcategorías); probabilidades (Tulio, BETO, RL, NB) y decision_function (SVM); macro = media de 17
- **criterio_principal:** macro_f1
- **orden_tabla:** macro_f1 descendente
- **comparacion_val_test:** ['micro_f1', 'macro_f1', 'hamming_loss']
- **umbral_etiqueta_dificil_f1:** 0.7
- **mejor_por_etiqueta:** mayor F1; empates listados
- **analisis_errores:** ['TP/FP/FN por etiqueta (Tulio E4) y errores por etiqueta de cada modelo', 'distribución de etiquetas erróneas por comentario', 'efecto de la corrección jerárquica (violaciones crudas, celdas activadas, ΔMicro/ΔMacro)']
- **bootstrap:** {'replicas': 2000, 'semilla': 2027, 'unidad': 'grupos de textos normalizados de test (asignar_grupos), remuestreo con reemplazo', 'emparejado': 'mismos pesos para los 5 modelos en cada réplica', 'intervalo': 'percentil 2,5-97,5', 'zero_division': 0}
- **ic_por_modelo:** ['micro_f1', 'macro_f1']
- **comparaciones:** [['Tulio E4', 'BETO E4'], ['Tulio E4', 'SVM 3B']]
- **metricas_comparacion:** ['macro_f1', 'micro_f1']
- **regla_comparacion:** se afirma una diferencia solo si el IC 95 % de Δ excluye 0; en otro caso, no concluyente; 4 contrastes predefinidos sin corrección por multiplicidad
- **interpretacion:** los IC miden incertidumbre de muestreo de test para los checkpoints congelados; no incluyen la variabilidad entre entrenamientos (Fase 6)
- **modelo_oficial:** Tulio E4; no cambia según los resultados de test
- **prohibido:** ['elegir o modificar modelos, umbrales, semillas, épocas o hiperparámetros con test', 'añadir comparaciones o métricas tras ver test', 'reentrenar con train + validation', 'repetir la evaluación para buscar mejoras']

## Código
Notebook de evaluación `notebooks/18_evaluacion_final_test_v01.ipynb`: 20 celdas de código, SHA-256 `2c5e8ece1e6663809c0be93237243f9eb59542be15996a676d92557c933d4d89`. Módulos: `src/cx_tesis/__init__.py`, `src/cx_tesis/modelado.py`, `src/cx_tesis/particiones.py`, `src/cx_tesis/preparacion.py`, `src/cx_tesis/procedencia.py`, `src/cx_tesis/rutas.py`.

## Versiones
{'python': '3.12.15', 'numpy': '2.2.6', 'pandas': '2.3.3', 'scikit-learn': '1.7.2', 'joblib': '1.5.3', 'torch': '2.13.0+cu126', 'transformers': '4.57.6', 'tokenizers': '0.22.2', 'gpu': 'NVIDIA GeForce RTX 4060 Ti', 'bf16': True}
