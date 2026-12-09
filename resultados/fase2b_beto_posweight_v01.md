# Fase 2B — BETO con BCE ponderada (v01)

BETO `c4d86612f51b`; configuración de E4.2 salvo `pos_weight` = clip(sqrt(N_neg/N_pos), 1, 5), N en train (pesos idénticos a la Fase 2A). Entrenado con train (2625); evaluado en validation (510). Test no utilizado. Umbral 0,5; sin umbrales optimizados para el modelo ponderado.
Entrenamiento: 2.51 min, VRAM pico 2.07 GiB; SHA-256 de los pesos `1024139f2b9b81a73f1fd52cf46ec3497bd3647d36f82963557920ba561ae454`.

## Pesos por etiqueta (train)
| etiqueta | N_pos | prevalencia | sqrt(neg/pos) | pos_weight | Fase 2A |
|---|---|---|---|---|---|
| cat_tiempos_general | 1409 | 0.5368 | 0.929 | 1.0 | 1.0 |
| sub_tiempos_general_recepcion_tiempos_pago | 773 | 0.2945 | 1.5479 | 1.5479 | 1.5479 |
| sub_tiempos_general_tiempos_atencion | 97 | 0.037 | 5.1051 | 5.0 | 5.0 |
| cat_monto_calculo_pago | 246 | 0.0937 | 3.1098 | 3.1098 | 3.1098 |
| cat_periodicidad_fraccionamiento_pago | 170 | 0.0648 | 3.8002 | 3.8002 | 3.8002 |
| cat_informacion_comunicacion | 606 | 0.2309 | 1.8253 | 1.8253 | 1.8253 |
| sub_informacion_comunicacion_avisos_estado | 245 | 0.0933 | 3.1168 | 3.1168 | 3.1168 |
| sub_informacion_comunicacion_requisitos | 98 | 0.0373 | 5.078 | 5.0 | 5.0 |
| sub_informacion_comunicacion_detalle_pago | 178 | 0.0678 | 3.7077 | 3.7077 | 3.7077 |
| cat_gestion_tramites_documentos | 240 | 0.0914 | 3.1524 | 3.1524 | 3.1524 |
| cat_calidad_de_atencion | 525 | 0.2 | 2.0 | 2.0 | 2.0 |
| sub_calidad_de_atencion_amabilidad_trato | 156 | 0.0594 | 3.9783 | 3.9783 | 3.9783 |
| sub_calidad_de_atencion_consultas_resolucion | 196 | 0.0747 | 3.5203 | 3.5203 | 3.5203 |
| sub_calidad_de_atencion_medica_reposo | 133 | 0.0507 | 4.3286 | 4.3286 | 4.3286 |
| cat_canales_digitales | 105 | 0.04 | 4.899 | 4.899 | 4.899 |
| cat_medio_pago_cuenta_destino | 154 | 0.0587 | 4.0057 | 4.0057 | 4.0057 |
| cat_valoracion_general_servicio | 148 | 0.0564 | 4.091 | 4.091 | 4.091 |

## Historial por época (diagnóstico)
| epoca | train_perdida_ponderada | val_perdida_ponderada | val_bce | val_micro_f1 | val_macro_f1 |
|---|---|---|---|---|---|
| 1 | 0.5793 | 0.446 | 0.3055 | 0.6455 | 0.5441 |
| 2 | 0.3538 | 0.338 | 0.2408 | 0.7379 | 0.6812 |
| 3 | 0.2632 | 0.2991 | 0.207 | 0.771 | 0.7271 |
| 4 | 0.2241 | 0.2864 | 0.1965 | 0.7805 | 0.7372 |

## Comparación en validation
| métrica | BETO original 0,5 | BETO original + umbrales 1B | BETO ponderado 0,5 | Tulio ponderado 0,5 (ref.) | Δ pond − orig | Δ pond − 1B | Δ BETO − Tulio pond |
|---|---|---|---|---|---|---|---|
| micro_f1 | 0.7409 | 0.7706 | 0.7805 | 0.7902 | 0.0396 | 0.0099 | -0.0097 |
| macro_f1 | 0.5301 | 0.6951 | 0.7372 | 0.7441 | 0.2071 | 0.0421 | -0.0069 |
| micro_precision | 0.8699 | 0.7224 | 0.7556 | 0.741 | -0.1143 | 0.0332 | 0.0146 |
| micro_recall | 0.6452 | 0.8257 | 0.807 | 0.8463 | 0.1618 | -0.0187 | -0.0393 |
| macro_precision | 0.8353 | 0.6448 | 0.7156 | 0.6936 | -0.1197 | 0.0708 | 0.022 |
| macro_recall | 0.4385 | 0.7617 | 0.7664 | 0.8111 | 0.3279 | 0.0047 | -0.0447 |
| samples_f1 | 0.6757 | 0.7556 | 0.7616 | 0.7758 | 0.0859 | 0.006 | -0.0142 |
| hamming_loss | 0.0582 | 0.0634 | 0.0586 | 0.058 | 0.0004 | -0.0048 | 0.0006 |
| exact_match | 0.4275 | 0.4549 | 0.4902 | 0.4824 | 0.0627 | 0.0353 | 0.0078 |

## Por etiqueta (validation)
| etiqueta | soporte | F1 orig | F1 1B | F1 pond | F1 Tulio pond | pred orig | pred pond | Δ F1 | AP orig | AP pond | Δ AP | AP Tulio pond | AP train pond | AP train orig (1A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | 250 | 0.9105 | 0.9023 | 0.8638 | 0.8755 | 253 | 264 | -0.0467 | 0.9639 | 0.9431 | -0.0208 | 0.94 | 0.9823 | 0.998 |
| sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.8454 | 0.8536 | 0.7914 | 0.8443 | 158 | 167 | -0.054 | 0.9274 | 0.8934 | -0.034 | 0.9168 | 0.9629 | 0.9898 |
| sub_tiempos_general_tiempos_atencion | 21 | 0.0909 | 0.4727 | 0.4615 | 0.5 | 1 | 31 | 0.3706 | 0.4896 | 0.5145 | 0.0249 | 0.6119 | 0.8337 | 0.7178 |
| cat_monto_calculo_pago | 53 | 0.5977 | 0.6949 | 0.6981 | 0.7818 | 34 | 53 | 0.1004 | 0.7517 | 0.7916 | 0.0399 | 0.8168 | 0.9239 | 0.8429 |
| cat_periodicidad_fraccionamiento_pago | 37 | 0.5098 | 0.6747 | 0.7671 | 0.7595 | 14 | 36 | 0.2573 | 0.7708 | 0.8341 | 0.0633 | 0.8544 | 0.971 | 0.8523 |
| cat_informacion_comunicacion | 130 | 0.8281 | 0.8159 | 0.8165 | 0.8 | 126 | 137 | -0.0116 | 0.873 | 0.8892 | 0.0162 | 0.909 | 0.9823 | 0.9902 |
| sub_informacion_comunicacion_avisos_estado | 52 | 0.5301 | 0.576 | 0.6016 | 0.6466 | 31 | 71 | 0.0715 | 0.6039 | 0.6677 | 0.0638 | 0.7061 | 0.9213 | 0.867 |
| sub_informacion_comunicacion_requisitos | 21 | 0.1739 | 0.7308 | 0.7556 | 0.72 | 2 | 24 | 0.5817 | 0.8142 | 0.8848 | 0.0706 | 0.8892 | 0.9816 | 0.9352 |
| sub_informacion_comunicacion_detalle_pago | 38 | 0.5965 | 0.7342 | 0.7407 | 0.6897 | 19 | 43 | 0.1442 | 0.7518 | 0.7835 | 0.0317 | 0.8221 | 0.9684 | 0.9258 |
| cat_gestion_tramites_documentos | 51 | 0.4179 | 0.6555 | 0.6972 | 0.6726 | 16 | 58 | 0.2793 | 0.6985 | 0.7429 | 0.0444 | 0.7573 | 0.9081 | 0.8205 |
| cat_calidad_de_atencion | 111 | 0.8626 | 0.8571 | 0.8727 | 0.88 | 100 | 109 | 0.0101 | 0.9112 | 0.9284 | 0.0172 | 0.9335 | 0.9876 | 0.988 |
| sub_calidad_de_atencion_amabilidad_trato | 34 | 0.7037 | 0.6923 | 0.725 | 0.6897 | 20 | 46 | 0.0213 | 0.8688 | 0.8924 | 0.0236 | 0.8472 | 0.9695 | 0.8972 |
| sub_calidad_de_atencion_consultas_resolucion | 42 | 0.5 | 0.6429 | 0.65 | 0.6744 | 22 | 38 | 0.15 | 0.6095 | 0.6432 | 0.0337 | 0.687 | 0.9274 | 0.8955 |
| sub_calidad_de_atencion_medica_reposo | 29 | 0.5238 | 0.7857 | 0.7368 | 0.8 | 13 | 28 | 0.213 | 0.7781 | 0.7944 | 0.0163 | 0.7986 | 0.9835 | 0.9406 |
| cat_canales_digitales | 23 | 0.0 | 0.3774 | 0.6957 | 0.76 | 0 | 23 | 0.6957 | 0.3723 | 0.7523 | 0.38 | 0.7886 | 0.971 | 0.6396 |
| cat_medio_pago_cuenta_destino | 33 | 0.35 | 0.6667 | 0.8824 | 0.8615 | 7 | 35 | 0.5324 | 0.7304 | 0.9268 | 0.1964 | 0.9479 | 0.9659 | 0.8282 |
| cat_valoracion_general_servicio | 35 | 0.5714 | 0.6842 | 0.7761 | 0.6944 | 14 | 32 | 0.2047 | 0.8025 | 0.8686 | 0.0661 | 0.802 | 0.9885 | 0.9389 |

## Etiquetas foco
| etiqueta | experimento | predichos | precision | recall | f1 |
|---|---|---|---|---|---|
| c:canales_digitales | BETO orig 0,5 | 0 | 0.0 | 0.0 | 0.0 |
| c:canales_digitales | BETO orig + 1B | 30 | 0.333 | 0.435 | 0.377 |
| c:canales_digitales | BETO ponderado 0,5 | 23 | 0.696 | 0.696 | 0.696 |
| c:canales_digitales | Tulio pond 0,5 | 27 | 0.704 | 0.826 | 0.76 |
| s:informacion_comunicacion_requisi | BETO orig 0,5 | 2 | 1.0 | 0.095 | 0.174 |
| s:informacion_comunicacion_requisi | BETO orig + 1B | 31 | 0.613 | 0.905 | 0.731 |
| s:informacion_comunicacion_requisi | BETO ponderado 0,5 | 24 | 0.708 | 0.81 | 0.756 |
| s:informacion_comunicacion_requisi | Tulio pond 0,5 | 29 | 0.621 | 0.857 | 0.72 |
| s:tiempos_general_tiempos_atencion | BETO orig 0,5 | 1 | 1.0 | 0.048 | 0.091 |
| s:tiempos_general_tiempos_atencion | BETO orig + 1B | 34 | 0.382 | 0.619 | 0.473 |
| s:tiempos_general_tiempos_atencion | BETO ponderado 0,5 | 31 | 0.387 | 0.571 | 0.462 |
| s:tiempos_general_tiempos_atencion | Tulio pond 0,5 | 31 | 0.419 | 0.619 | 0.5 |
| c:medio_pago_cuenta_destino | BETO orig 0,5 | 7 | 1.0 | 0.212 | 0.35 |
| c:medio_pago_cuenta_destino | BETO orig + 1B | 39 | 0.615 | 0.727 | 0.667 |
| c:medio_pago_cuenta_destino | BETO ponderado 0,5 | 35 | 0.857 | 0.909 | 0.882 |
| c:medio_pago_cuenta_destino | Tulio pond 0,5 | 32 | 0.875 | 0.848 | 0.862 |
| c:periodicidad_fraccionamiento_pag | BETO orig 0,5 | 14 | 0.929 | 0.351 | 0.51 |
| c:periodicidad_fraccionamiento_pag | BETO orig + 1B | 46 | 0.609 | 0.757 | 0.675 |
| c:periodicidad_fraccionamiento_pag | BETO ponderado 0,5 | 36 | 0.778 | 0.757 | 0.767 |
| c:periodicidad_fraccionamiento_pag | Tulio pond 0,5 | 42 | 0.714 | 0.811 | 0.759 |
