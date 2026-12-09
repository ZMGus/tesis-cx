# Fase 2A — Tulio BERT con BCE ponderada (v01)

Tulio `f3d2aba7f1bd`; configuración de E4.1 salvo `pos_weight` = clip(sqrt(N_neg/N_pos), 1, 5), N en train. Entrenado con train (2625); evaluado en validation (510). Test no utilizado. Umbral 0,5; sin umbrales optimizados para el modelo ponderado.
Entrenamiento: 2.34 min, VRAM pico 2.07 GiB; SHA-256 de los pesos `49b8812f296374d5758e8128b8514f1b249edcd196585e52f05b88beed0df090`.

## Pesos por etiqueta (train)
| etiqueta | N_pos | prevalencia | sqrt(neg/pos) | pos_weight |
|---|---|---|---|---|
| cat_tiempos_general | 1409 | 0.5368 | 0.929 | 1.0 |
| sub_tiempos_general_recepcion_tiempos_pago | 773 | 0.2945 | 1.5479 | 1.5479 |
| sub_tiempos_general_tiempos_atencion | 97 | 0.037 | 5.1051 | 5.0 |
| cat_monto_calculo_pago | 246 | 0.0937 | 3.1098 | 3.1098 |
| cat_periodicidad_fraccionamiento_pago | 170 | 0.0648 | 3.8002 | 3.8002 |
| cat_informacion_comunicacion | 606 | 0.2309 | 1.8253 | 1.8253 |
| sub_informacion_comunicacion_avisos_estado | 245 | 0.0933 | 3.1168 | 3.1168 |
| sub_informacion_comunicacion_requisitos | 98 | 0.0373 | 5.078 | 5.0 |
| sub_informacion_comunicacion_detalle_pago | 178 | 0.0678 | 3.7077 | 3.7077 |
| cat_gestion_tramites_documentos | 240 | 0.0914 | 3.1524 | 3.1524 |
| cat_calidad_de_atencion | 525 | 0.2 | 2.0 | 2.0 |
| sub_calidad_de_atencion_amabilidad_trato | 156 | 0.0594 | 3.9783 | 3.9783 |
| sub_calidad_de_atencion_consultas_resolucion | 196 | 0.0747 | 3.5203 | 3.5203 |
| sub_calidad_de_atencion_medica_reposo | 133 | 0.0507 | 4.3286 | 4.3286 |
| cat_canales_digitales | 105 | 0.04 | 4.899 | 4.899 |
| cat_medio_pago_cuenta_destino | 154 | 0.0587 | 4.0057 | 4.0057 |
| cat_valoracion_general_servicio | 148 | 0.0564 | 4.091 | 4.091 |

## Historial por época (diagnóstico)
| epoca | train_perdida_ponderada | val_perdida_ponderada | val_bce | val_micro_f1 | val_macro_f1 |
|---|---|---|---|---|---|
| 1 | 0.5769 | 0.4384 | 0.3076 | 0.6453 | 0.5796 |
| 2 | 0.3519 | 0.3276 | 0.244 | 0.7446 | 0.6954 |
| 3 | 0.2669 | 0.2895 | 0.203 | 0.7844 | 0.739 |
| 4 | 0.2276 | 0.2776 | 0.1974 | 0.7902 | 0.7441 |

## Comparación en validation
| métrica | original 0,5 | ponderado 0,5 | original + umbrales 1B (ref.) | Δ pond. − orig. | Δ pond. − 1B |
|---|---|---|---|---|---|
| micro_f1 | 0.7506 | 0.7902 | 0.7855 | 0.0396 | 0.0047 |
| macro_f1 | 0.5508 | 0.7441 | 0.7118 | 0.1933 | 0.0323 |
| micro_precision | 0.8694 | 0.741 | 0.7446 | -0.1284 | -0.0036 |
| micro_recall | 0.6604 | 0.8463 | 0.8311 | 0.1859 | 0.0152 |
| macro_precision | 0.8026 | 0.6936 | 0.6766 | -0.109 | 0.017 |
| macro_recall | 0.4581 | 0.8111 | 0.7647 | 0.353 | 0.0464 |
| samples_f1 | 0.6783 | 0.7758 | 0.7585 | 0.0975 | 0.0173 |
| hamming_loss | 0.0566 | 0.058 | 0.0586 | 0.0014 | -0.0006 |
| exact_match | 0.4196 | 0.4824 | 0.4686 | 0.0628 | 0.0138 |

## Por etiqueta (validation)
| etiqueta | soporte | pos_weight | F1 orig | F1 pond | F1 1B (ref) | pred orig | pred pond | Δ F1 | AP orig | AP pond | Δ AP | AP train pond | AP train orig (1A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | 250 | 1.0 | 0.9157 | 0.8755 | 0.9087 | 248 | 264 | -0.0402 | 0.9668 | 0.94 | -0.0268 | 0.98 | 0.9978 |
| sub_tiempos_general_recepcion_tiempos_pago | 159 | 1.55 | 0.8669 | 0.8443 | 0.8773 | 164 | 175 | -0.0226 | 0.9248 | 0.9168 | -0.008 | 0.9624 | 0.9905 |
| sub_tiempos_general_tiempos_atencion | 21 | 5.0 | 0.1667 | 0.5 | 0.5106 | 3 | 31 | 0.3333 | 0.4724 | 0.6119 | 0.1395 | 0.8051 | 0.718 |
| cat_monto_calculo_pago | 53 | 3.11 | 0.5122 | 0.7818 | 0.7414 | 29 | 57 | 0.2696 | 0.7032 | 0.8168 | 0.1136 | 0.8969 | 0.7956 |
| cat_periodicidad_fraccionamiento_pago | 37 | 3.8 | 0.36 | 0.7595 | 0.6392 | 13 | 42 | 0.3995 | 0.666 | 0.8544 | 0.1884 | 0.9601 | 0.731 |
| cat_informacion_comunicacion | 130 | 1.83 | 0.8405 | 0.8 | 0.8087 | 127 | 150 | -0.0405 | 0.9114 | 0.909 | -0.0024 | 0.985 | 0.9925 |
| sub_informacion_comunicacion_avisos_estado | 52 | 3.12 | 0.5176 | 0.6466 | 0.6525 | 33 | 81 | 0.129 | 0.6769 | 0.7061 | 0.0292 | 0.9214 | 0.8515 |
| sub_informacion_comunicacion_requisitos | 21 | 5.0 | 0.25 | 0.72 | 0.6909 | 3 | 29 | 0.47 | 0.7276 | 0.8892 | 0.1616 | 0.9676 | 0.8981 |
| sub_informacion_comunicacion_detalle_pago | 38 | 3.71 | 0.5965 | 0.6897 | 0.7105 | 19 | 49 | 0.0932 | 0.7648 | 0.8221 | 0.0573 | 0.9661 | 0.904 |
| cat_gestion_tramites_documentos | 51 | 3.15 | 0.5867 | 0.6726 | 0.7103 | 24 | 62 | 0.0859 | 0.7832 | 0.7573 | -0.0259 | 0.9122 | 0.8326 |
| cat_calidad_de_atencion | 111 | 2.0 | 0.8638 | 0.88 | 0.8511 | 102 | 114 | 0.0162 | 0.9165 | 0.9335 | 0.017 | 0.9936 | 0.9943 |
| sub_calidad_de_atencion_amabilidad_trato | 34 | 3.98 | 0.64 | 0.6897 | 0.7246 | 16 | 53 | 0.0497 | 0.8285 | 0.8472 | 0.0187 | 0.9391 | 0.87 |
| sub_calidad_de_atencion_consultas_resolucion | 42 | 3.52 | 0.6 | 0.6744 | 0.6329 | 28 | 44 | 0.0744 | 0.6566 | 0.687 | 0.0304 | 0.9638 | 0.9617 |
| sub_calidad_de_atencion_medica_reposo | 29 | 4.33 | 0.6222 | 0.8 | 0.807 | 16 | 31 | 0.1778 | 0.8059 | 0.7986 | -0.0073 | 0.986 | 0.9585 |
| cat_canales_digitales | 23 | 4.9 | 0.0 | 0.76 | 0.4681 | 0 | 27 | 0.76 | 0.4538 | 0.7886 | 0.3348 | 0.9801 | 0.7022 |
| cat_medio_pago_cuenta_destino | 33 | 4.01 | 0.4651 | 0.8615 | 0.7188 | 10 | 32 | 0.3964 | 0.83 | 0.9479 | 0.1179 | 0.9777 | 0.8791 |
| cat_valoracion_general_servicio | 35 | 4.09 | 0.56 | 0.6944 | 0.6479 | 15 | 37 | 0.1344 | 0.7903 | 0.802 | 0.0117 | 0.9734 | 0.9324 |
