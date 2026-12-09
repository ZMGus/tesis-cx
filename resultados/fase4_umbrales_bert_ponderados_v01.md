# Fase 4 — Umbrales OOF para Tulio y BETO ponderados (v01)

3 folds de la Fase 1B (SHA-256 `3b969af66de3edd9…`); 6 entrenamientos desde los pesos preentrenados con `pos_weight` calculado en cada fold; configuración de las Fases 2A/2B.
Umbrales estimados solo con OOF, rejilla 0,10-0,90, criterios de la Fase 1B; congelados (SHA-256 `11bf7bd02fddce60…`) y aplicados una vez a validation de los modelos ponderados oficiales (pesos verificados). Test no utilizado.
Estrategias seleccionadas: Tulio: por_etiqueta, BETO: por_etiqueta.

## Métricas OOF (train)
| modelo | estrategia | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|---|
| Tulio | original | 0.779 | 0.7235 | 0.7313 | 0.8334 | 0.6722 | 0.7909 | 0.7654 | 0.0581 | 0.48 |
| Tulio | global | 0.7816 | 0.7266 | 0.7718 | 0.7916 | 0.7135 | 0.7446 | 0.7604 | 0.0543 | 0.5078 |
| Tulio | por_etiqueta | 0.7836 | 0.7301 | 0.777 | 0.7903 | 0.722 | 0.7417 | 0.7619 | 0.0536 | 0.5116 |
| BETO | original | 0.7595 | 0.6954 | 0.7215 | 0.8018 | 0.655 | 0.7457 | 0.7464 | 0.0623 | 0.4766 |
| BETO | global | 0.7632 | 0.6997 | 0.7667 | 0.7598 | 0.7013 | 0.7014 | 0.7381 | 0.0579 | 0.493 |
| BETO | por_etiqueta | 0.7637 | 0.7025 | 0.7617 | 0.7658 | 0.7003 | 0.7086 | 0.7409 | 0.0582 | 0.4941 |

## Distribución de puntuaciones: OOF frente a modelos oficiales
| fuente | mediana P positivos | mediana P negativos | predichas/reales (0,5) | celdas > 0,9 |
|---|---|---|---|---|
| Tulio OOF (2/3 de train) | 0.749 | 0.1037 | 1.114 | 0.0095 |
| Tulio oficial en val | 0.823 | 0.0888 | 1.12 | 0.0319 |
| BETO OOF (2/3 de train) | 0.74 | 0.1052 | 1.089 | 0.0078 |
| BETO oficial en val | 0.808 | 0.0851 | 1.048 | 0.0295 |

## Validation
| modelo | variante | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|---|---|
| Tulio | ponderado 0,5 | 0.7902 | 0.7441 | 0.741 | 0.8463 | 0.6936 | 0.8111 | 0.7758 | 0.058 | 0.4824 |
| Tulio | ponderado + umbrales F4 (por_etiqueta) | 0.7927 | 0.75 | 0.7732 | 0.8132 | 0.7333 | 0.7732 | 0.7738 | 0.0549 | 0.5098 |
| Tulio | original + umbrales 1B (ref.) | 0.7855 | 0.7118 | 0.7446 | 0.8311 | 0.6766 | 0.7647 | 0.7585 | 0.0586 | 0.4686 |
| BETO | ponderado 0,5 | 0.7805 | 0.7372 | 0.7556 | 0.807 | 0.7156 | 0.7664 | 0.7616 | 0.0586 | 0.4902 |
| BETO | ponderado + umbrales F4 (por_etiqueta) | 0.7815 | 0.7426 | 0.7784 | 0.7846 | 0.7451 | 0.7448 | 0.7604 | 0.0566 | 0.502 |
| BETO | original + umbrales 1B (ref.) | 0.7706 | 0.6951 | 0.7224 | 0.8257 | 0.6448 | 0.7617 | 0.7556 | 0.0634 | 0.4549 |

## Umbrales y F1 por etiqueta (validation)
| modelo | etiqueta | soporte_val | umbral | f1_05 | f1_ajustado | f1_ref_1b | delta_f1 | predichos_05 | predichos_ajustado |
|---|---|---|---|---|---|---|---|---|---|
| Tulio | cat_tiempos_general | 250 | 0.55 | 0.8755 | 0.873 | 0.9087 | -0.0025 | 264 | 254 |
| Tulio | sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.55 | 0.8443 | 0.8447 | 0.8773 | 0.0004 | 175 | 163 |
| Tulio | sub_tiempos_general_tiempos_atencion | 21 | 0.55 | 0.5 | 0.52 | 0.5106 | 0.02 | 31 | 29 |
| Tulio | cat_monto_calculo_pago | 53 | 0.55 | 0.7818 | 0.7358 | 0.7414 | -0.046 | 57 | 53 |
| Tulio | cat_periodicidad_fraccionamiento_pago | 37 | 0.55 | 0.7595 | 0.7945 | 0.6392 | 0.035 | 42 | 36 |
| Tulio | cat_informacion_comunicacion | 130 | 0.55 | 0.8 | 0.803 | 0.8087 | 0.003 | 150 | 139 |
| Tulio | sub_informacion_comunicacion_avisos_estado | 52 | 0.55 | 0.6466 | 0.6406 | 0.6525 | -0.006 | 81 | 76 |
| Tulio | sub_informacion_comunicacion_requisitos | 21 | 0.6 | 0.72 | 0.7442 | 0.6909 | 0.0242 | 29 | 22 |
| Tulio | sub_informacion_comunicacion_detalle_pago | 38 | 0.6 | 0.6897 | 0.7273 | 0.7105 | 0.0376 | 49 | 39 |
| Tulio | cat_gestion_tramites_documentos | 51 | 0.55 | 0.6726 | 0.6852 | 0.7103 | 0.0126 | 62 | 57 |
| Tulio | cat_calidad_de_atencion | 111 | 0.55 | 0.88 | 0.8716 | 0.8511 | -0.0084 | 114 | 107 |
| Tulio | sub_calidad_de_atencion_amabilidad_trato | 34 | 0.55 | 0.6897 | 0.7179 | 0.7246 | 0.0282 | 53 | 44 |
| Tulio | sub_calidad_de_atencion_consultas_resolucion | 42 | 0.55 | 0.6744 | 0.6585 | 0.6329 | -0.0159 | 44 | 40 |
| Tulio | sub_calidad_de_atencion_medica_reposo | 29 | 0.55 | 0.8 | 0.7719 | 0.807 | -0.0281 | 31 | 28 |
| Tulio | cat_canales_digitales | 23 | 0.55 | 0.76 | 0.7826 | 0.4681 | 0.0226 | 27 | 23 |
| Tulio | cat_medio_pago_cuenta_destino | 33 | 0.55 | 0.8615 | 0.875 | 0.7188 | 0.0135 | 32 | 31 |
| Tulio | cat_valoracion_general_servicio | 35 | 0.55 | 0.6944 | 0.7042 | 0.6479 | 0.0098 | 37 | 36 |
| BETO | cat_tiempos_general | 250 | 0.55 | 0.8638 | 0.8697 | 0.9023 | 0.0059 | 264 | 249 |
| BETO | sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.55 | 0.7914 | 0.7873 | 0.8536 | -0.0041 | 167 | 156 |
| BETO | sub_tiempos_general_tiempos_atencion | 21 | 0.55 | 0.4615 | 0.5 | 0.4727 | 0.0385 | 31 | 23 |
| BETO | cat_monto_calculo_pago | 53 | 0.55 | 0.6981 | 0.7048 | 0.6949 | 0.0067 | 53 | 52 |
| BETO | cat_periodicidad_fraccionamiento_pago | 37 | 0.55 | 0.7671 | 0.7671 | 0.6747 | 0.0 | 36 | 36 |
| BETO | cat_informacion_comunicacion | 130 | 0.55 | 0.8165 | 0.8031 | 0.8159 | -0.0134 | 137 | 129 |
| BETO | sub_informacion_comunicacion_avisos_estado | 52 | 0.55 | 0.6016 | 0.5983 | 0.576 | -0.0033 | 71 | 65 |
| BETO | sub_informacion_comunicacion_requisitos | 21 | 0.55 | 0.7556 | 0.7619 | 0.7308 | 0.0063 | 24 | 21 |
| BETO | sub_informacion_comunicacion_detalle_pago | 38 | 0.55 | 0.7407 | 0.7368 | 0.7342 | -0.0039 | 43 | 38 |
| BETO | cat_gestion_tramites_documentos | 51 | 0.4 | 0.6972 | 0.6829 | 0.6555 | -0.0143 | 58 | 72 |
| BETO | cat_calidad_de_atencion | 111 | 0.55 | 0.8727 | 0.8611 | 0.8571 | -0.0116 | 109 | 105 |
| BETO | sub_calidad_de_atencion_amabilidad_trato | 34 | 0.65 | 0.725 | 0.7826 | 0.6923 | 0.0576 | 46 | 35 |
| BETO | sub_calidad_de_atencion_consultas_resolucion | 42 | 0.55 | 0.65 | 0.641 | 0.6429 | -0.009 | 38 | 36 |
| BETO | sub_calidad_de_atencion_medica_reposo | 29 | 0.55 | 0.7368 | 0.7636 | 0.7857 | 0.0268 | 28 | 26 |
| BETO | cat_canales_digitales | 23 | 0.55 | 0.6957 | 0.7273 | 0.3774 | 0.0316 | 23 | 21 |
| BETO | cat_medio_pago_cuenta_destino | 33 | 0.55 | 0.8824 | 0.8788 | 0.6667 | -0.0036 | 35 | 33 |
| BETO | cat_valoracion_general_servicio | 35 | 0.55 | 0.7761 | 0.7576 | 0.6842 | -0.0185 | 32 | 31 |

## Etiquetas que mejoran, empeoran o se mantienen (|Δ| > 0,005)
| resultado | Tulio | BETO |
|---|---|---|
| mejoran | 9 | 7 |
| empeoran | 5 | 5 |
| se mantienen | 3 | 5 |

## Efecto de la jerarquía
| indicador | Tulio | BETO |
|---|---|---|
| violaciones_0,5 | 25.0 | 22.0 |
| violaciones_ajustado | 25.0 | 18.0 |
| celdas_activadas | 25.0 | 18.0 |
| Δ micro_f1 | -0.0017 | 0.0 |
| Δ macro_f1 | -0.001 | 0.0001 |
