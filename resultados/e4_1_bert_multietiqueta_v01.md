# E4.1 — Tulio BERT multietiqueta (v01)

Entrenado con train (2625); evaluado en train y validation (510). Test no utilizado.
Base SHA-256 `59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e`; asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

Modelo base: `dccuchile/tulio-chilean-spanish-bert` (revisión `f3d2aba7f1bd3b3c36db5b5e61166954b39603b9`); longitud máxima 56 (truncados: train 5.0%, val 5.7%).
Configuración: `{'learning_rate': 2e-05, 'epocas': 4, 'batch_fisico': 4, 'acumulacion_gradiente': 4, 'batch_efectivo': 16, 'weight_decay': 0.01, 'proporcion_warmup': 0.1, 'max_grad_norm': 1.0, 'batch_inferencia': 32, 'optimizador': 'AdamW', 'planificador': 'lineal con warmup', 'precision': 'bf16 autocast', 'pos_weight': None, 'seleccion_epoca': 'ninguna (época final)'}`; semilla 42; umbral sigmoide 0.5; modelo oficial: época 4.
GPU: NVIDIA GeForce RTX 4060 Ti; VRAM pico de entrenamiento 2.07 GiB; duración 2.49 min.
Tratamiento jerárquico: propagación hacia arriba: sub=1 ⇒ categoría padre=1 (solo predicciones; etiquetas sin modificar).

## Historial por época (diagnóstico; sin selección de época)
| epoca | train_perdida | val_perdida | val_micro_f1 | val_macro_f1 |
|---|---|---|---|---|
| 1 | 0.3851 | 0.28 | 0.4262 | 0.1296 |
| 2 | 0.2206 | 0.2009 | 0.6748 | 0.3559 |
| 3 | 0.1631 | 0.1732 | 0.7342 | 0.504 |
| 4 | 0.1399 | 0.1665 | 0.7506 | 0.5508 |

## Métricas agregadas
| conjunto | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| train_cruda | 0.8639 | 0.6871 | 0.9687 | 0.7795 | 0.9548 | 0.5887 | 0.0302 | 0.6057 |
| train_jerarquica | 0.8637 | 0.687 | 0.968 | 0.7797 | 0.9545 | 0.5887 | 0.0302 | 0.6057 |
| val_cruda | 0.7497 | 0.5507 | 0.8701 | 0.6586 | 0.8031 | 0.4574 | 0.0567 | 0.4176 |
| val_jerarquica | 0.7506 | 0.5508 | 0.8694 | 0.6604 | 0.8026 | 0.4581 | 0.0566 | 0.4196 |

## Comparación con E3 (validation, jerárquica)
| métrica | RL (E3.1) | SVM (E3.2) | NB (E3.3) | BERT (E4.1) | Δ vs SVM |
|---|---|---|---|---|---|
| micro_f1 | 0.6801 | 0.6976 | 0.6309 | 0.7506 | 0.053 |
| macro_f1 | 0.646 | 0.6626 | 0.5244 | 0.5508 | -0.1118 |
| micro_precision | 0.5931 | 0.6844 | 0.7357 | 0.8694 | 0.185 |
| micro_recall | 0.7971 | 0.7113 | 0.5523 | 0.6604 | -0.0509 |
| macro_precision | 0.5688 | 0.6845 | 0.7749 | 0.8026 | 0.1181 |
| macro_recall | 0.7631 | 0.6498 | 0.4244 | 0.4581 | -0.1917 |
| samples_f1 | 0.6605 | 0.6641 | 0.5972 | 0.6783 | 0.0142 |
| hamming_loss | 0.0968 | 0.0796 | 0.0834 | 0.0566 | -0.023 |
| exact_match | 0.3157 | 0.3863 | 0.3137 | 0.4196 | 0.0333 |

## Por etiqueta (validation, jerárquica)
| etiqueta | nivel | precision | recall | f1 | soporte | predichos | f1_train | f1_rl | f1_svm | f1_nb | delta_f1_svm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | categoria | 0.9194 | 0.912 | 0.9157 | 250 | 248 | 0.9826 | 0.7673 | 0.7769 | 0.7722 | 0.1388 |
| sub_tiempos_general_recepcion_tiempos_pago | subcategoria | 0.8537 | 0.8805 | 0.8669 | 159 | 164 | 0.9632 | 0.663 | 0.6391 | 0.5923 | 0.2278 |
| sub_tiempos_general_tiempos_atencion | subcategoria | 0.6667 | 0.0952 | 0.1667 | 21 | 3 | 0.4733 | 0.4138 | 0.381 | 0.32 | -0.2143 |
| cat_monto_calculo_pago | categoria | 0.7241 | 0.3962 | 0.5122 | 53 | 29 | 0.5769 | 0.6716 | 0.6667 | 0.557 | -0.1545 |
| cat_periodicidad_fraccionamiento_pago | categoria | 0.6923 | 0.2432 | 0.36 | 37 | 13 | 0.3122 | 0.6353 | 0.697 | 0.5357 | -0.337 |
| cat_informacion_comunicacion | categoria | 0.8504 | 0.8308 | 0.8405 | 130 | 127 | 0.9559 | 0.6962 | 0.7014 | 0.6772 | 0.1391 |
| sub_informacion_comunicacion_avisos_estado | subcategoria | 0.6667 | 0.4231 | 0.5176 | 52 | 33 | 0.7222 | 0.518 | 0.4727 | 0.3333 | 0.0449 |
| sub_informacion_comunicacion_requisitos | subcategoria | 1.0 | 0.1429 | 0.25 | 21 | 3 | 0.5468 | 0.7755 | 0.6341 | 0.6875 | -0.3841 |
| sub_informacion_comunicacion_detalle_pago | subcategoria | 0.8947 | 0.4474 | 0.5965 | 38 | 19 | 0.744 | 0.5591 | 0.5526 | 0.4074 | 0.0439 |
| cat_gestion_tramites_documentos | categoria | 0.9167 | 0.4314 | 0.5867 | 51 | 24 | 0.618 | 0.6232 | 0.6667 | 0.4938 | -0.08 |
| cat_calidad_de_atencion | categoria | 0.902 | 0.8288 | 0.8638 | 111 | 102 | 0.9669 | 0.7903 | 0.8384 | 0.7854 | 0.0254 |
| sub_calidad_de_atencion_amabilidad_trato | subcategoria | 1.0 | 0.4706 | 0.64 | 34 | 16 | 0.632 | 0.6744 | 0.6857 | 0.5424 | -0.0457 |
| sub_calidad_de_atencion_consultas_resolucion | subcategoria | 0.75 | 0.5 | 0.6 | 42 | 28 | 0.8876 | 0.5962 | 0.6829 | 0.3448 | -0.0829 |
| sub_calidad_de_atencion_medica_reposo | subcategoria | 0.875 | 0.4828 | 0.6222 | 29 | 16 | 0.8739 | 0.5641 | 0.7059 | 0.5238 | -0.0837 |
| cat_canales_digitales | categoria | 0.0 | 0.0 | 0.0 | 23 | 0 | 0.0189 | 0.6047 | 0.6667 | 0.2667 | -0.6667 |
| cat_medio_pago_cuenta_destino | categoria | 1.0 | 0.303 | 0.4651 | 33 | 10 | 0.6724 | 0.8116 | 0.8197 | 0.5333 | -0.3546 |
| cat_valoracion_general_servicio | categoria | 0.9333 | 0.4 | 0.56 | 35 | 15 | 0.7319 | 0.6176 | 0.6774 | 0.5417 | -0.1174 |
