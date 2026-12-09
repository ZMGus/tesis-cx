# E4.2 — BETO multietiqueta (v01)

Entrenado con train (2625); evaluado en train y validation (510). Test no utilizado.
Base SHA-256 `59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e`; asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

Modelo base: `dccuchile/bert-base-spanish-wwm-cased` (revisión `c4d86612f51b4f46759c8390d1798c2febe71b93`); longitud máxima 56 (truncados: train 5.0%, val 5.7%).
Configuración: `{'learning_rate': 2e-05, 'epocas': 4, 'batch_fisico': 4, 'acumulacion_gradiente': 4, 'batch_efectivo': 16, 'weight_decay': 0.01, 'proporcion_warmup': 0.1, 'max_grad_norm': 1.0, 'batch_inferencia': 32, 'optimizador': 'AdamW', 'planificador': 'lineal con warmup', 'precision': 'bf16 autocast', 'pos_weight': None, 'seleccion_epoca': 'ninguna (época final)'}`; semilla 42; umbral sigmoide 0.5; modelo oficial: época 4.
GPU: NVIDIA GeForce RTX 4060 Ti; VRAM pico de entrenamiento 2.07 GiB; duración 3.98 min.
Tratamiento jerárquico: propagación hacia arriba: sub=1 ⇒ categoría padre=1 (solo predicciones; etiquetas sin modificar).

## Historial por época (diagnóstico; sin selección de época)
| epoca | train_perdida | val_perdida | val_micro_f1 | val_macro_f1 |
|---|---|---|---|---|
| 1 | 0.3821 | 0.2739 | 0.5271 | 0.1603 |
| 2 | 0.2198 | 0.2066 | 0.6599 | 0.3185 |
| 3 | 0.1635 | 0.1791 | 0.7251 | 0.4831 |
| 4 | 0.1396 | 0.1722 | 0.7409 | 0.5301 |

## Métricas agregadas
| conjunto | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| train_cruda | 0.8607 | 0.6848 | 0.9724 | 0.772 | 0.9672 | 0.577 | 0.0307 | 0.6076 |
| train_jerarquica | 0.8611 | 0.6849 | 0.9724 | 0.7726 | 0.9672 | 0.5773 | 0.0306 | 0.6076 |
| val_cruda | 0.7406 | 0.5301 | 0.8708 | 0.6443 | 0.8355 | 0.4383 | 0.0582 | 0.4275 |
| val_jerarquica | 0.7409 | 0.5301 | 0.8699 | 0.6452 | 0.8353 | 0.4385 | 0.0582 | 0.4275 |

Tokenización frente a Tulio: `{'vocabulario_identico': True, 'minusculas_beto': False, 'minusculas_tulio': False, 'tokenizacion_identica_train': 1.0, 'max_len_tulio': 56, 'truncados_tulio': {'train': 0.0495, 'val': 0.0569}}`.

## Comparación con E3 y E4.1 (validation, jerárquica)
| métrica | RL (E3.1) | SVM (E3.2) | NB (E3.3) | Tulio (E4.1) | BETO (E4.2) | Δ vs Tulio | Δ vs SVM |
|---|---|---|---|---|---|---|---|
| micro_f1 | 0.6801 | 0.6976 | 0.6309 | 0.7506 | 0.7409 | -0.0097 | 0.0433 |
| macro_f1 | 0.646 | 0.6626 | 0.5244 | 0.5508 | 0.5301 | -0.0207 | -0.1325 |
| micro_precision | 0.5931 | 0.6844 | 0.7357 | 0.8694 | 0.8699 | 0.0005 | 0.1855 |
| micro_recall | 0.7971 | 0.7113 | 0.5523 | 0.6604 | 0.6452 | -0.0152 | -0.0661 |
| macro_precision | 0.5688 | 0.6845 | 0.7749 | 0.8026 | 0.8353 | 0.0327 | 0.1508 |
| macro_recall | 0.7631 | 0.6498 | 0.4244 | 0.4581 | 0.4385 | -0.0196 | -0.2113 |
| samples_f1 | 0.6605 | 0.6641 | 0.5972 | 0.6783 | 0.6757 | -0.0026 | 0.0116 |
| hamming_loss | 0.0968 | 0.0796 | 0.0834 | 0.0566 | 0.0582 | 0.0016 | -0.0214 |
| exact_match | 0.3157 | 0.3863 | 0.3137 | 0.4196 | 0.4275 | 0.0079 | 0.0412 |

## Por etiqueta (validation, jerárquica)
| etiqueta | nivel | precision | recall | f1 | soporte | predichos | f1_train | f1_rl | f1_svm | f1_nb | f1_tulio | d_tulio | d_svm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | categoria | 0.9051 | 0.916 | 0.9105 | 250 | 253 | 0.9814 | 0.7673 | 0.7769 | 0.7722 | 0.9157 | -0.0052 | 0.1336 |
| sub_tiempos_general_recepcion_tiempos_pago | subcategoria | 0.8481 | 0.8428 | 0.8454 | 159 | 158 | 0.9621 | 0.663 | 0.6391 | 0.5923 | 0.8669 | -0.0215 | 0.2063 |
| sub_tiempos_general_tiempos_atencion | subcategoria | 1.0 | 0.0476 | 0.0909 | 21 | 1 | 0.4375 | 0.4138 | 0.381 | 0.32 | 0.1667 | -0.0758 | -0.2901 |
| cat_monto_calculo_pago | categoria | 0.7647 | 0.4906 | 0.5977 | 53 | 34 | 0.6324 | 0.6716 | 0.6667 | 0.557 | 0.5122 | 0.0855 | -0.069 |
| cat_periodicidad_fraccionamiento_pago | categoria | 0.9286 | 0.3514 | 0.5098 | 37 | 14 | 0.5385 | 0.6353 | 0.697 | 0.5357 | 0.36 | 0.1498 | -0.1872 |
| cat_informacion_comunicacion | categoria | 0.8413 | 0.8154 | 0.8281 | 130 | 126 | 0.9533 | 0.6962 | 0.7014 | 0.6772 | 0.8405 | -0.0124 | 0.1267 |
| sub_informacion_comunicacion_avisos_estado | subcategoria | 0.7097 | 0.4231 | 0.5301 | 52 | 31 | 0.7251 | 0.518 | 0.4727 | 0.3333 | 0.5176 | 0.0125 | 0.0574 |
| sub_informacion_comunicacion_requisitos | subcategoria | 1.0 | 0.0952 | 0.1739 | 21 | 2 | 0.5857 | 0.7755 | 0.6341 | 0.6875 | 0.25 | -0.0761 | -0.4602 |
| sub_informacion_comunicacion_detalle_pago | subcategoria | 0.8947 | 0.4474 | 0.5965 | 38 | 19 | 0.7987 | 0.5591 | 0.5526 | 0.4074 | 0.5965 | 0.0 | 0.0439 |
| cat_gestion_tramites_documentos | categoria | 0.875 | 0.2745 | 0.4179 | 51 | 16 | 0.578 | 0.6232 | 0.6667 | 0.4938 | 0.5867 | -0.1688 | -0.2488 |
| cat_calidad_de_atencion | categoria | 0.91 | 0.8198 | 0.8626 | 111 | 100 | 0.9628 | 0.7903 | 0.8384 | 0.7854 | 0.8638 | -0.0012 | 0.0242 |
| sub_calidad_de_atencion_amabilidad_trato | subcategoria | 0.95 | 0.5588 | 0.7037 | 34 | 20 | 0.757 | 0.6744 | 0.6857 | 0.5424 | 0.64 | 0.0637 | 0.018 |
| sub_calidad_de_atencion_consultas_resolucion | subcategoria | 0.7273 | 0.381 | 0.5 | 42 | 22 | 0.7795 | 0.5962 | 0.6829 | 0.3448 | 0.6 | -0.1 | -0.1829 |
| sub_calidad_de_atencion_medica_reposo | subcategoria | 0.8462 | 0.3793 | 0.5238 | 29 | 13 | 0.7273 | 0.5641 | 0.7059 | 0.5238 | 0.6222 | -0.0984 | -0.1821 |
| cat_canales_digitales | categoria | 0.0 | 0.0 | 0.0 | 23 | 0 | 0.0189 | 0.6047 | 0.6667 | 0.2667 | 0.0 | 0.0 | -0.6667 |
| cat_medio_pago_cuenta_destino | categoria | 1.0 | 0.2121 | 0.35 | 33 | 7 | 0.4902 | 0.8116 | 0.8197 | 0.5333 | 0.4651 | -0.1151 | -0.4697 |
| cat_valoracion_general_servicio | categoria | 1.0 | 0.4 | 0.5714 | 35 | 14 | 0.7155 | 0.6176 | 0.6774 | 0.5417 | 0.56 | 0.0114 | -0.106 |
