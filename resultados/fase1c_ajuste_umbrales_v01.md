# Fase 1C — Ajuste de umbrales consolidado de los cinco modelos (v01)

Notebook `09_ajuste_umbrales_v02.ipynb`. Folds de la Fase 1B (SHA-256 `3b969af66de3edd9…`). Clásicos: umbrales estimados con OOF y congelados (SHA-256 `97469c452544a4c7…`); Tulio y BETO: umbrales de la Fase 1B (SHA-256 `8cac30071fc33da7…`). Test no utilizado.
Estrategias: RL: por_etiqueta, SVM: original, NB: por_etiqueta, Tulio: por_etiqueta, BETO: por_etiqueta.

## Validation: original frente a ajustado
| modelo | umbral | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match | estrategia |
|---|---|---|---|---|---|---|---|---|---|---|
| RL | original | 0.6801 | 0.646 | 0.5931 | 0.7971 | 0.5688 | 0.7631 | 0.0968 | 0.3157 | original |
| RL | ajustado | 0.6924 | 0.6487 | 0.6406 | 0.7534 | 0.621 | 0.7038 | 0.0864 | 0.3392 | por_etiqueta |
| SVM | original | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.0796 | 0.3863 | original |
| SVM | ajustado | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.0796 | 0.3863 | original |
| NB | original | 0.6309 | 0.5244 | 0.7357 | 0.5523 | 0.7749 | 0.4244 | 0.0834 | 0.3137 | original |
| NB | ajustado | 0.6359 | 0.5637 | 0.6496 | 0.6229 | 0.636 | 0.5276 | 0.092 | 0.3196 | por_etiqueta |
| Tulio | original | 0.7506 | 0.5508 | 0.8694 | 0.6604 | 0.8026 | 0.4581 | 0.0566 | 0.4196 | original |
| Tulio | ajustado | 0.7855 | 0.7118 | 0.7446 | 0.8311 | 0.6766 | 0.7647 | 0.0586 | 0.4686 | por_etiqueta |
| BETO | original | 0.7409 | 0.5301 | 0.8699 | 0.6452 | 0.8353 | 0.4385 | 0.0582 | 0.4275 | original |
| BETO | ajustado | 0.7706 | 0.6951 | 0.7224 | 0.8257 | 0.6448 | 0.7617 | 0.0634 | 0.4549 | por_etiqueta |

## Métricas OOF de los modelos clásicos
| modelo | estrategia | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| RL | original | 0.6871 | 0.6254 | 0.6072 | 0.7912 | 0.5567 | 0.7213 | 0.0885 | 0.3775 |
| RL | global | 0.6939 | 0.6306 | 0.6654 | 0.7249 | 0.6136 | 0.6532 | 0.0785 | 0.408 |
| RL | por_etiqueta | 0.7047 | 0.6383 | 0.6691 | 0.7443 | 0.6235 | 0.6603 | 0.0766 | 0.4168 |
| SVM | original | 0.7285 | 0.6575 | 0.7251 | 0.7319 | 0.6944 | 0.633 | 0.067 | 0.4621 |
| SVM | global | 0.7285 | 0.6575 | 0.7251 | 0.7319 | 0.6944 | 0.633 | 0.067 | 0.4621 |
| SVM | por_etiqueta | 0.7274 | 0.6616 | 0.7152 | 0.7401 | 0.6781 | 0.6528 | 0.0681 | 0.4564 |
| NB | original | 0.6529 | 0.5215 | 0.7657 | 0.5691 | 0.7878 | 0.4178 | 0.0743 | 0.3977 |
| NB | global | 0.6514 | 0.5617 | 0.6401 | 0.6631 | 0.6605 | 0.5161 | 0.0871 | 0.299 |
| NB | por_etiqueta | 0.6625 | 0.5719 | 0.6893 | 0.6377 | 0.6631 | 0.5234 | 0.0798 | 0.3855 |

## Umbrales seleccionados
| etiqueta | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| cat_tiempos_general | 0.45 | 0.0 | 0.7 | 0.5 | 0.45 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.55 | 0.0 | 0.4 | 0.45 | 0.45 |
| sub_tiempos_general_tiempos_atencion | 0.5 | 0.0 | 0.3 | 0.25 | 0.2 |
| cat_monto_calculo_pago | 0.55 | 0.0 | 0.3 | 0.25 | 0.2 |
| cat_periodicidad_fraccionamiento_pago | 0.55 | 0.0 | 0.2 | 0.2 | 0.25 |
| cat_informacion_comunicacion | 0.55 | 0.0 | 0.3 | 0.4 | 0.35 |
| sub_informacion_comunicacion_avisos_estado | 0.55 | 0.0 | 0.15 | 0.25 | 0.3 |
| sub_informacion_comunicacion_requisitos | 0.55 | 0.0 | 0.3 | 0.2 | 0.2 |
| sub_informacion_comunicacion_detalle_pago | 0.55 | 0.0 | 0.3 | 0.35 | 0.3 |
| cat_gestion_tramites_documentos | 0.55 | 0.0 | 0.3 | 0.25 | 0.2 |
| cat_calidad_de_atencion | 0.55 | 0.0 | 0.45 | 0.25 | 0.2 |
| sub_calidad_de_atencion_amabilidad_trato | 0.55 | 0.0 | 0.3 | 0.35 | 0.3 |
| sub_calidad_de_atencion_consultas_resolucion | 0.55 | 0.0 | 0.3 | 0.35 | 0.3 |
| sub_calidad_de_atencion_medica_reposo | 0.55 | 0.0 | 0.3 | 0.25 | 0.25 |
| cat_canales_digitales | 0.55 | 0.0 | 0.3 | 0.2 | 0.2 |
| cat_medio_pago_cuenta_destino | 0.55 | 0.0 | 0.3 | 0.2 | 0.2 |
| cat_valoracion_general_servicio | 0.65 | 0.0 | 0.15 | 0.25 | 0.2 |

## F1 por etiqueta ajustado (validation)
| etiqueta | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| cat_tiempos_general | 0.7794 | 0.7769 | 0.748 | 0.9087 | 0.9023 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.6485 | 0.6391 | 0.6192 | 0.8773 | 0.8536 |
| sub_tiempos_general_tiempos_atencion | 0.4138 | 0.381 | 0.2667 | 0.5106 | 0.4727 |
| cat_monto_calculo_pago | 0.6942 | 0.6667 | 0.5495 | 0.7414 | 0.6949 |
| cat_periodicidad_fraccionamiento_pago | 0.6944 | 0.697 | 0.6 | 0.6392 | 0.6747 |
| cat_informacion_comunicacion | 0.7114 | 0.7014 | 0.6622 | 0.8087 | 0.8159 |
| sub_informacion_comunicacion_avisos_estado | 0.5271 | 0.4727 | 0.3761 | 0.6525 | 0.576 |
| sub_informacion_comunicacion_requisitos | 0.6957 | 0.6341 | 0.6316 | 0.6909 | 0.7308 |
| sub_informacion_comunicacion_detalle_pago | 0.5542 | 0.5526 | 0.5161 | 0.7105 | 0.7342 |
| cat_gestion_tramites_documentos | 0.6508 | 0.6667 | 0.5905 | 0.7103 | 0.6555 |
| cat_calidad_de_atencion | 0.8384 | 0.8384 | 0.7788 | 0.8511 | 0.8571 |
| sub_calidad_de_atencion_amabilidad_trato | 0.675 | 0.6857 | 0.6133 | 0.7246 | 0.6923 |
| sub_calidad_de_atencion_consultas_resolucion | 0.6383 | 0.6829 | 0.4179 | 0.6329 | 0.6429 |
| sub_calidad_de_atencion_medica_reposo | 0.6269 | 0.7059 | 0.5417 | 0.807 | 0.7857 |
| cat_canales_digitales | 0.5641 | 0.6667 | 0.303 | 0.4681 | 0.3774 |
| cat_medio_pago_cuenta_destino | 0.7879 | 0.8197 | 0.6792 | 0.7188 | 0.6667 |
| cat_valoracion_general_servicio | 0.5283 | 0.6774 | 0.6897 | 0.6479 | 0.6842 |

## Δ F1 por etiqueta (ajustado − original)
| etiqueta | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| cat_tiempos_general | 0.0121 | 0.0 | -0.0242 | -0.007 | -0.0082 |
| sub_tiempos_general_recepcion_tiempos_pago | -0.0145 | 0.0 | 0.0269 | 0.0104 | 0.0082 |
| sub_tiempos_general_tiempos_atencion | 0.0 | 0.0 | -0.0533 | 0.3439 | 0.3818 |
| cat_monto_calculo_pago | 0.0226 | 0.0 | -0.0075 | 0.2292 | 0.0972 |
| cat_periodicidad_fraccionamiento_pago | 0.0591 | 0.0 | 0.0643 | 0.2792 | 0.1649 |
| cat_informacion_comunicacion | 0.0152 | 0.0 | -0.015 | -0.0318 | -0.0122 |
| sub_informacion_comunicacion_avisos_estado | 0.0091 | 0.0 | 0.0428 | 0.1349 | 0.0459 |
| sub_informacion_comunicacion_requisitos | -0.0798 | 0.0 | -0.0559 | 0.4409 | 0.5569 |
| sub_informacion_comunicacion_detalle_pago | -0.0049 | 0.0 | 0.1087 | 0.114 | 0.1377 |
| cat_gestion_tramites_documentos | 0.0276 | 0.0 | 0.0967 | 0.1236 | 0.2376 |
| cat_calidad_de_atencion | 0.0481 | 0.0 | -0.0066 | -0.0127 | -0.0055 |
| sub_calidad_de_atencion_amabilidad_trato | 0.0006 | 0.0 | 0.0709 | 0.0846 | -0.0114 |
| sub_calidad_de_atencion_consultas_resolucion | 0.0421 | 0.0 | 0.0731 | 0.0329 | 0.1429 |
| sub_calidad_de_atencion_medica_reposo | 0.0628 | 0.0 | 0.0179 | 0.1848 | 0.2619 |
| cat_canales_digitales | -0.0406 | 0.0 | 0.0363 | 0.4681 | 0.3774 |
| cat_medio_pago_cuenta_destino | -0.0237 | 0.0 | 0.1459 | 0.2537 | 0.3167 |
| cat_valoracion_general_servicio | -0.0893 | 0.0 | 0.148 | 0.0879 | 0.1128 |

## Etiquetas que mejoran, empeoran o se mantienen (|Δ| > 0,005)
| resultado | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| mejoran | 9 | 0 | 11 | 14 | 13 |
| empeoran | 5 | 0 | 6 | 3 | 4 |
| se mantienen | 3 | 17 | 0 | 0 | 0 |

## Efecto de la jerarquía
| indicador | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| violaciones_original | 128.0 | 73.0 | 6.0 | 3.0 | 2.0 |
| violaciones_ajustado | 98.0 | 73.0 | 62.0 | 17.0 | 9.0 |
| celdas_activadas | 98.0 | 72.0 | 62.0 | 17.0 | 9.0 |
| delta_micro_f1 | -0.0085 | -0.0065 | -0.0026 | -0.004 | -0.0021 |
| delta_macro_f1 | -0.0044 | -0.0032 | -0.0024 | -0.0021 | -0.0009 |
