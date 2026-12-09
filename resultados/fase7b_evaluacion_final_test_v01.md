# Fase 7B — Evaluación final de los cinco modelos en test (v01)

514 registros de test (E2), evaluados una sola vez con el protocolo congelado en el manifiesto `resultados/fase7a_manifiesto_test_v01.json` (commit `71a0a56116`, SHA-256 `39b847546f3b29d4…`). Umbrales oficiales y corrección jerárquica. Los cinco modelos reproducen exactamente sus puntuaciones de validation antes de abrir test.

## Resultados globales (orden por Macro-F1)
| modelo | posición | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match | ap_macro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tulio E4 | 1 | 0.8463 | 0.8023 | 0.8294 | 0.8638 | 0.7986 | 0.8129 | 0.8375 | 0.0406 | 0.6245 | 0.8716 |
| BETO E4 | 2 | 0.8429 | 0.7985 | 0.8389 | 0.847 | 0.8139 | 0.7906 | 0.8358 | 0.0409 | 0.642 | 0.8502 |
| RL 3A | 3 | 0.7285 | 0.6738 | 0.7182 | 0.7392 | 0.6953 | 0.6597 | 0.7079 | 0.0713 | 0.4397 | 0.7315 |
| SVM 3B | 4 | 0.7139 | 0.6652 | 0.6589 | 0.779 | 0.6623 | 0.6853 | 0.7062 | 0.0808 | 0.4144 | 0.7312 |
| NB 3B | 5 | 0.676 | 0.6019 | 0.6503 | 0.7038 | 0.6125 | 0.6089 | 0.6631 | 0.0873 | 0.3482 | 0.671 |

## Validation frente a test
| modelo | val micro_f1 | val macro_f1 | val hamming_loss | test micro_f1 | test macro_f1 | test hamming_loss | Δ micro_f1 | Δ macro_f1 | Δ hamming_loss | posición val (Macro) | posición test (Macro) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tulio E4 | 0.8468 | 0.8174 | 0.0405 | 0.8463 | 0.8023 | 0.0406 | -0.0005 | -0.0151 | 0.0001 | 1 | 1 |
| BETO E4 | 0.8259 | 0.7782 | 0.0452 | 0.8429 | 0.7985 | 0.0409 | 0.017 | 0.0203 | -0.0043 | 2 | 2 |
| SVM 3B | 0.7082 | 0.6744 | 0.0826 | 0.7139 | 0.6652 | 0.0808 | 0.0057 | -0.0092 | -0.0018 | 3 | 4 |
| RL 3A | 0.7003 | 0.671 | 0.0794 | 0.7285 | 0.6738 | 0.0713 | 0.0282 | 0.0028 | -0.0081 | 4 | 3 |
| NB 3B | 0.6621 | 0.6165 | 0.091 | 0.676 | 0.6019 | 0.0873 | 0.0139 | -0.0146 | -0.0037 | 5 | 5 |

## F1 por etiqueta
| etiqueta | soporte | Tulio E4 | BETO E4 | SVM 3B | RL 3A | NB 3B |
|---|---|---|---|---|---|---|
| cat_tiempos_general | 263 | 0.9141 | 0.9194 | 0.8295 | 0.8324 | 0.8102 |
| sub_tiempos_general_recepcion_tiempos_pago | 165 | 0.8757 | 0.8507 | 0.7182 | 0.7688 | 0.7167 |
| sub_tiempos_general_tiempos_atencion | 21 | 0.6275 | 0.64 | 0.5128 | 0.45 | 0.4324 |
| cat_monto_calculo_pago | 53 | 0.7429 | 0.7071 | 0.6316 | 0.6 | 0.5169 |
| cat_periodicidad_fraccionamiento_pago | 37 | 0.8947 | 0.8421 | 0.8 | 0.7812 | 0.5897 |
| cat_informacion_comunicacion | 130 | 0.9042 | 0.8949 | 0.7113 | 0.7391 | 0.6957 |
| sub_informacion_comunicacion_avisos_estado | 53 | 0.7379 | 0.7475 | 0.4348 | 0.5192 | 0.4628 |
| sub_informacion_comunicacion_requisitos | 21 | 0.7179 | 0.7 | 0.619 | 0.6667 | 0.4762 |
| sub_informacion_comunicacion_detalle_pago | 38 | 0.8395 | 0.8052 | 0.5882 | 0.6154 | 0.5349 |
| cat_gestion_tramites_documentos | 51 | 0.7115 | 0.7647 | 0.5234 | 0.549 | 0.5 |
| cat_calidad_de_atencion | 111 | 0.8785 | 0.8785 | 0.7837 | 0.8 | 0.7725 |
| sub_calidad_de_atencion_amabilidad_trato | 33 | 0.8358 | 0.8571 | 0.7368 | 0.7931 | 0.5429 |
| sub_calidad_de_atencion_consultas_resolucion | 42 | 0.6897 | 0.6753 | 0.5714 | 0.561 | 0.5532 |
| sub_calidad_de_atencion_medica_reposo | 29 | 0.8 | 0.8519 | 0.7385 | 0.6792 | 0.6923 |
| cat_canales_digitales | 23 | 0.8163 | 0.7826 | 0.8261 | 0.7317 | 0.72 |
| cat_medio_pago_cuenta_destino | 33 | 0.8358 | 0.8406 | 0.75 | 0.75 | 0.7273 |
| cat_valoracion_general_servicio | 28 | 0.8163 | 0.8163 | 0.5333 | 0.6182 | 0.4889 |

## Mejor modelo por etiqueta
| etiqueta | soporte | mejor F1 | modelo(s) | F1 Tulio E4 | difícil |
|---|---|---|---|---|---|
| cat_tiempos_general | 263 | 0.919 | BETO E4 | 0.914 | False |
| sub_tiempos_general_recepcion_tiempos_pago | 165 | 0.876 | Tulio E4 | 0.876 | False |
| sub_tiempos_general_tiempos_atencion | 21 | 0.64 | BETO E4 | 0.628 | True |
| cat_monto_calculo_pago | 53 | 0.743 | Tulio E4 | 0.743 | False |
| cat_periodicidad_fraccionamiento_pago | 37 | 0.895 | Tulio E4 | 0.895 | False |
| cat_informacion_comunicacion | 130 | 0.904 | Tulio E4 | 0.904 | False |
| sub_informacion_comunicacion_avisos_estado | 53 | 0.748 | BETO E4 | 0.738 | False |
| sub_informacion_comunicacion_requisitos | 21 | 0.718 | Tulio E4 | 0.718 | False |
| sub_informacion_comunicacion_detalle_pago | 38 | 0.84 | Tulio E4 | 0.84 | False |
| cat_gestion_tramites_documentos | 51 | 0.765 | BETO E4 | 0.712 | False |
| cat_calidad_de_atencion | 111 | 0.878 | Tulio E4, BETO E4 | 0.878 | False |
| sub_calidad_de_atencion_amabilidad_trato | 33 | 0.857 | BETO E4 | 0.836 | False |
| sub_calidad_de_atencion_consultas_resolucion | 42 | 0.69 | Tulio E4 | 0.69 | True |
| sub_calidad_de_atencion_medica_reposo | 29 | 0.852 | BETO E4 | 0.8 | False |
| cat_canales_digitales | 23 | 0.826 | SVM 3B | 0.816 | False |
| cat_medio_pago_cuenta_destino | 33 | 0.841 | BETO E4 | 0.836 | False |
| cat_valoracion_general_servicio | 28 | 0.816 | Tulio E4, BETO E4 | 0.816 | False |

## Errores por comentario
| modelo | 0 errores (exact match) | 1 error | 2 errores | 3 o más | errores por comentario (media) | FP totales | FN totales |
|---|---|---|---|---|---|---|---|
| Tulio E4 | 321 | 96 | 56 | 41 | 0.691 | 201 | 154 |
| BETO E4 | 330 | 87 | 50 | 47 | 0.695 | 184 | 173 |
| SVM 3B | 213 | 91 | 111 | 99 | 1.374 | 456 | 250 |
| RL 3A | 226 | 105 | 92 | 91 | 1.212 | 328 | 295 |
| NB 3B | 179 | 117 | 100 | 118 | 1.484 | 428 | 335 |

## Efecto de la corrección jerárquica
| modelo | violaciones crudas | celdas activadas | Δ micro_f1 | Δ macro_f1 |
|---|---|---|---|---|
| Tulio E4 | 14 | 13 | -0.0013 | -0.0007 |
| BETO E4 | 13 | 13 | -0.0013 | -0.0004 |
| SVM 3B | 97 | 97 | -0.0082 | -0.0042 |
| RL 3A | 66 | 66 | 0.0035 | 0.0012 |
| NB 3B | 92 | 92 | -0.0036 | -0.0034 |

## Intervalos bootstrap agrupados (2000 réplicas)
| modelo | micro_f1 | micro IC95 | macro_f1 | macro IC95 |
|---|---|---|---|---|
| Tulio E4 | 0.8463 | (0.8255, 0.8655) | 0.8023 | (0.7724, 0.8252) |
| BETO E4 | 0.8429 | (0.8215, 0.8631) | 0.7985 | (0.7674, 0.8249) |
| SVM 3B | 0.7139 | (0.6886, 0.7374) | 0.6652 | (0.6267, 0.6925) |
| RL 3A | 0.7285 | (0.7034, 0.7536) | 0.6738 | (0.6372, 0.7026) |
| NB 3B | 0.676 | (0.6497, 0.703) | 0.6019 | (0.5648, 0.6314) |

## Comparaciones predefinidas
| comparación | métrica | Δ | IC95 inf | IC95 sup | P(Δ>0) | conclusión |
|---|---|---|---|---|---|---|
| Tulio E4 − BETO E4 | macro_f1 | 0.0038 | -0.0133 | 0.0203 | 0.656 | no concluyente |
| Tulio E4 − BETO E4 | micro_f1 | 0.0034 | -0.0101 | 0.0164 | 0.6755 | no concluyente |
| Tulio E4 − SVM 3B | macro_f1 | 0.1371 | 0.1071 | 0.1689 | 1.0 | diferencia a favor de Tulio E4 |
| Tulio E4 − SVM 3B | micro_f1 | 0.1324 | 0.1102 | 0.1554 | 1.0 | diferencia a favor de Tulio E4 |
