# Fase 6 — Estabilidad y robustez de Tulio E4 y BETO E4 (v01)

Configuración E4 congelada (6 épocas, lr 3e-5, umbral 0,5, jerarquía); semillas de entrenamiento [42, 7, 123]; folds de la Fase 1B (semilla 42, SHA-256 `3b969af66de3edd9…`). Semilla 42 reutilizada de las Fases 5A/5B; 17 entrenamientos nuevos (1 de control, 12 OOF, 4 con train completo, descartados). Protocolo SHA-256 `b6adb6e2bf5922f5…`. Test no utilizado.

**Control de determinismo (Tulio E4, s42, fold 0): equivalente dentro de tolerancia** (máx. |Δp| = 2.97e-08).

**Comparación Tulio − BETO (regla fijada): evidencia consistente a favor de Tulio E4.**

## Métricas por semilla
| conjunto | modelo | semilla | micro_f1 | macro_f1 | micro_precision | micro_recall | hamming_loss | exact_match | ap_macro |
|---|---|---|---|---|---|---|---|---|---|
| OOF | Tulio | 42 | 0.8341 | 0.786 | 0.8131 | 0.8562 | 0.0418 | 0.6232 | 0.8472 |
| OOF | Tulio | 7 | 0.8295 | 0.7869 | 0.8093 | 0.8507 | 0.0429 | 0.613 | 0.8432 |
| OOF | Tulio | 123 | 0.8275 | 0.7766 | 0.8125 | 0.843 | 0.0432 | 0.6076 | 0.8376 |
| OOF | BETO | 42 | 0.8168 | 0.7602 | 0.8069 | 0.827 | 0.0455 | 0.5901 | 0.827 |
| OOF | BETO | 7 | 0.8188 | 0.767 | 0.8093 | 0.8286 | 0.045 | 0.6 | 0.8213 |
| OOF | BETO | 123 | 0.822 | 0.7732 | 0.8126 | 0.8317 | 0.0442 | 0.6118 | 0.8276 |
| val | Tulio | 42 | 0.8468 | 0.8174 | 0.8276 | 0.8668 | 0.0405 | 0.6353 | 0.8686 |
| val | Tulio | 7 | 0.848 | 0.8149 | 0.8292 | 0.8677 | 0.0401 | 0.6275 | 0.8686 |
| val | Tulio | 123 | 0.841 | 0.8123 | 0.8183 | 0.8651 | 0.0422 | 0.6137 | 0.8594 |
| val | BETO | 42 | 0.8259 | 0.7782 | 0.8208 | 0.8311 | 0.0452 | 0.6098 | 0.8477 |
| val | BETO | 7 | 0.8404 | 0.8006 | 0.8252 | 0.8561 | 0.042 | 0.6078 | 0.8709 |
| val | BETO | 123 | 0.8428 | 0.8069 | 0.8401 | 0.8454 | 0.0407 | 0.6235 | 0.8542 |

## Resumen entre semillas
| conjunto | modelo | métrica | s42 | s7 | s123 | media | DE | rango |
|---|---|---|---|---|---|---|---|---|
| OOF | Tulio | micro_f1 | 0.8341 | 0.8295 | 0.8275 | 0.8304 | 0.0034 | 0.0066 |
| OOF | Tulio | macro_f1 | 0.786 | 0.7869 | 0.7766 | 0.7832 | 0.0057 | 0.0103 |
| OOF | Tulio | hamming_loss | 0.0418 | 0.0429 | 0.0432 | 0.0426 | 0.0007 | 0.0014 |
| OOF | Tulio | ap_macro | 0.8472 | 0.8432 | 0.8376 | 0.8427 | 0.0048 | 0.0096 |
| OOF | BETO | micro_f1 | 0.8168 | 0.8188 | 0.822 | 0.8192 | 0.0026 | 0.0052 |
| OOF | BETO | macro_f1 | 0.7602 | 0.767 | 0.7732 | 0.7668 | 0.0065 | 0.013 |
| OOF | BETO | hamming_loss | 0.0455 | 0.045 | 0.0442 | 0.0449 | 0.0007 | 0.0013 |
| OOF | BETO | ap_macro | 0.827 | 0.8213 | 0.8276 | 0.8253 | 0.0035 | 0.0063 |
| val | Tulio | micro_f1 | 0.8468 | 0.848 | 0.841 | 0.8453 | 0.0037 | 0.007 |
| val | Tulio | macro_f1 | 0.8174 | 0.8149 | 0.8123 | 0.8149 | 0.0026 | 0.0051 |
| val | Tulio | hamming_loss | 0.0405 | 0.0401 | 0.0422 | 0.0409 | 0.0011 | 0.0021 |
| val | Tulio | ap_macro | 0.8686 | 0.8686 | 0.8594 | 0.8655 | 0.0053 | 0.0092 |
| val | BETO | micro_f1 | 0.8259 | 0.8404 | 0.8428 | 0.8364 | 0.0091 | 0.0169 |
| val | BETO | macro_f1 | 0.7782 | 0.8006 | 0.8069 | 0.7952 | 0.0151 | 0.0287 |
| val | BETO | hamming_loss | 0.0452 | 0.042 | 0.0407 | 0.0426 | 0.0023 | 0.0045 |
| val | BETO | ap_macro | 0.8477 | 0.8709 | 0.8542 | 0.8576 | 0.012 | 0.0232 |

## Intervalos bootstrap agrupados (2 000 réplicas)
| conjunto | modelo | semilla | micro_f1 | micro_f1 IC95 | macro_f1 | macro_f1 IC95 | hamming_loss | hamming_loss IC95 |
|---|---|---|---|---|---|---|---|---|
| OOF | Tulio | 42 | 0.8341 | (0.8232, 0.8447) | 0.786 | (0.7722, 0.7976) | 0.0418 | (0.038, 0.0458) |
| OOF | Tulio | 7 | 0.8295 | (0.8184, 0.8405) | 0.7869 | (0.7728, 0.7989) | 0.0429 | (0.0389, 0.0468) |
| OOF | Tulio | 123 | 0.8275 | (0.8163, 0.8381) | 0.7766 | (0.7622, 0.7885) | 0.0432 | (0.0392, 0.0473) |
| OOF | Tulio | media | 0.8304 | (0.8198, 0.8407) | 0.7832 | (0.7701, 0.794) | 0.0426 | (0.0389, 0.0465) |
| OOF | BETO | 42 | 0.8168 | (0.805, 0.8282) | 0.7602 | (0.7454, 0.7725) | 0.0455 | (0.0414, 0.0497) |
| OOF | BETO | 7 | 0.8188 | (0.8071, 0.83) | 0.767 | (0.7528, 0.7795) | 0.045 | (0.0408, 0.0492) |
| OOF | BETO | 123 | 0.822 | (0.8105, 0.8336) | 0.7732 | (0.7591, 0.7855) | 0.0442 | (0.0401, 0.0484) |
| OOF | BETO | media | 0.8192 | (0.8078, 0.8298) | 0.7668 | (0.7536, 0.778) | 0.0449 | (0.0409, 0.0489) |
| val | Tulio | 42 | 0.8468 | (0.8263, 0.8654) | 0.8174 | (0.7883, 0.8384) | 0.0405 | (0.0349, 0.047) |
| val | Tulio | 7 | 0.848 | (0.828, 0.8667) | 0.8149 | (0.7859, 0.8375) | 0.0401 | (0.0347, 0.0461) |
| val | Tulio | 123 | 0.841 | (0.8206, 0.8605) | 0.8123 | (0.7845, 0.8342) | 0.0422 | (0.0364, 0.0485) |
| val | Tulio | media | 0.8453 | (0.8261, 0.8627) | 0.8149 | (0.7881, 0.835) | 0.0409 | (0.0356, 0.0468) |
| val | BETO | 42 | 0.8259 | (0.8041, 0.8464) | 0.7782 | (0.7454, 0.8027) | 0.0452 | (0.0393, 0.0519) |
| val | BETO | 7 | 0.8404 | (0.8209, 0.8585) | 0.8006 | (0.7721, 0.8224) | 0.042 | (0.0364, 0.0479) |
| val | BETO | 123 | 0.8428 | (0.8219, 0.8631) | 0.8069 | (0.7733, 0.8318) | 0.0407 | (0.035, 0.0467) |
| val | BETO | media | 0.8364 | (0.8168, 0.8542) | 0.7952 | (0.7655, 0.8171) | 0.0426 | (0.0374, 0.0486) |

## Componentes de variabilidad
| conjunto | modelo | métrica | DE semillas | rango semillas | EE boot. 1 semilla | EE boot. media 3 |
|---|---|---|---|---|---|---|
| OOF | Tulio | micro_f1 | 0.0034 | 0.0066 | 0.0057 | 0.0054 |
| OOF | Tulio | macro_f1 | 0.0057 | 0.0103 | 0.0067 | 0.0063 |
| OOF | Tulio | hamming_loss | 0.0007 | 0.0014 | 0.0021 | 0.002 |
| OOF | BETO | micro_f1 | 0.0026 | 0.0052 | 0.0059 | 0.0056 |
| OOF | BETO | macro_f1 | 0.0065 | 0.013 | 0.0069 | 0.0064 |
| OOF | BETO | hamming_loss | 0.0007 | 0.0013 | 0.0021 | 0.0021 |
| val | Tulio | micro_f1 | 0.0037 | 0.007 | 0.0101 | 0.0094 |
| val | Tulio | macro_f1 | 0.0026 | 0.0051 | 0.013 | 0.0119 |
| val | Tulio | hamming_loss | 0.0011 | 0.0021 | 0.003 | 0.0028 |
| val | BETO | micro_f1 | 0.0091 | 0.0169 | 0.0105 | 0.0098 |
| val | BETO | macro_f1 | 0.0151 | 0.0287 | 0.0143 | 0.0132 |
| val | BETO | hamming_loss | 0.0023 | 0.0045 | 0.003 | 0.0029 |

## Comparación emparejada Tulio − BETO
| conjunto | métrica | Δ medias T−B | IC95 inf | IC95 sup | P(Δ>0) | excluye 0 | Δ s42 | Δ s7 | Δ s123 |
|---|---|---|---|---|---|---|---|---|---|
| OOF | micro_f1 | 0.0112 | 0.006 | 0.0161 | 1.0 | True | 0.0173 | 0.0107 | 0.0055 |
| OOF | macro_f1 | 0.0164 | 0.0089 | 0.0237 | 1.0 | True | 0.0258 | 0.0199 | 0.0034 |
| OOF | hamming_loss | -0.0023 | -0.0036 | -0.001 | 0.0 | True | -0.0037 | -0.0021 | -0.001 |
| val | micro_f1 | 0.0089 | -0.0014 | 0.0188 | 0.956 | False | 0.0209 | 0.0076 | -0.0018 |
| val | macro_f1 | 0.0196 | 0.0069 | 0.033 | 0.999 | True | 0.0392 | 0.0143 | 0.0054 |
| val | hamming_loss | -0.0017 | -0.0044 | 0.0011 | 0.1075 | False | -0.0047 | -0.0019 | 0.0015 |

## Incertidumbre combinada aproximada de ΔMacro-F1 (complementaria; no forma parte de la regla)
| conjunto | Δ macro_f1 | EE bootstrap | DE semillas Tulio | DE semillas BETO | EE semillas | EE combinado | IC95 aprox. inf | IC95 aprox. sup | excluye 0 |
|---|---|---|---|---|---|---|---|---|---|
| OOF | 0.0164 | 0.0038 | 0.0057 | 0.0065 | 0.005 | 0.0063 | 0.0041 | 0.0287 | True |
| val | 0.0196 | 0.0067 | 0.0026 | 0.0151 | 0.0088 | 0.0111 | -0.0021 | 0.0413 | False |

## Comparación por etiqueta (Δ de medias, IC95)
| etiqueta | OOF Δ | OOF IC95 | OOF excl. 0 | val Δ | val IC95 | val excl. 0 |
|---|---|---|---|---|---|---|
| c:tiempos_general | 0.006 | (-0.001, 0.012) |  | -0.003 | (-0.018, 0.011) |  |
| s:tiempos_general_recepcion_ti | 0.007 | (-0.003, 0.017) |  | 0.008 | (-0.013, 0.027) |  |
| s:tiempos_general_tiempos_aten | 0.034 | (-0.005, 0.08) |  | 0.037 | (-0.052, 0.134) |  |
| c:monto_calculo_pago | 0.028 | (0.004, 0.052) | + | 0.101 | (0.045, 0.166) | + |
| c:periodicidad_fraccionamiento | 0.001 | (-0.026, 0.028) |  | 0.029 | (-0.011, 0.079) |  |
| c:informacion_comunicacion | 0.008 | (-0.003, 0.02) |  | -0.018 | (-0.04, 0.003) |  |
| s:informacion_comunicacion_avi | 0.005 | (-0.019, 0.028) |  | -0.029 | (-0.074, 0.011) |  |
| s:informacion_comunicacion_req | 0.003 | (-0.032, 0.039) |  | 0.036 | (-0.031, 0.111) |  |
| s:informacion_comunicacion_det | 0.035 | (0.013, 0.06) | + | 0.008 | (-0.032, 0.055) |  |
| c:gestion_tramites_documentos | 0.002 | (-0.022, 0.026) |  | 0.022 | (-0.015, 0.064) |  |
| c:calidad_de_atencion | 0.015 | (0.002, 0.028) | + | 0.013 | (-0.012, 0.038) |  |
| s:calidad_de_atencion_amabilid | -0.018 | (-0.044, 0.01) |  | 0.007 | (-0.057, 0.07) |  |
| s:calidad_de_atencion_consulta | 0.037 | (0.007, 0.068) | + | -0.003 | (-0.055, 0.056) |  |
| s:calidad_de_atencion_medica_r | 0.052 | (0.018, 0.09) | + | 0.065 | (-0.009, 0.148) |  |
| c:canales_digitales | 0.019 | (-0.022, 0.062) |  | 0.009 | (-0.065, 0.073) |  |
| c:medio_pago_cuenta_destino | 0.033 | (0.008, 0.058) | + | 0.026 | (-0.011, 0.071) |  |
| c:valoracion_general_servicio | 0.012 | (-0.03, 0.054) |  | 0.027 | (-0.026, 0.1) |  |

## F1 por etiqueta (media y rango de 3 semillas) — OOF
| etiqueta | Tulio media | Tulio rango | BETO media | BETO rango | Δ media T−B |
|---|---|---|---|---|---|
| c:tiempos_general | 0.907 | 0.015 | 0.902 | 0.007 | 0.005 |
| s:tiempos_general_recepcion_ti | 0.853 | 0.007 | 0.846 | 0.008 | 0.007 |
| s:tiempos_general_tiempos_aten | 0.552 | 0.043 | 0.518 | 0.049 | 0.034 |
| c:monto_calculo_pago | 0.75 | 0.028 | 0.722 | 0.031 | 0.028 |
| c:periodicidad_fraccionamiento | 0.819 | 0.035 | 0.818 | 0.029 | 0.001 |
| c:informacion_comunicacion | 0.855 | 0.003 | 0.847 | 0.001 | 0.008 |
| s:informacion_comunicacion_avi | 0.715 | 0.018 | 0.71 | 0.01 | 0.005 |
| s:informacion_comunicacion_req | 0.766 | 0.031 | 0.763 | 0.03 | 0.003 |
| s:informacion_comunicacion_det | 0.816 | 0.007 | 0.782 | 0.007 | 0.034 |
| c:gestion_tramites_documentos | 0.716 | 0.019 | 0.714 | 0.014 | 0.002 |
| c:calidad_de_atencion | 0.877 | 0.004 | 0.862 | 0.008 | 0.015 |
| s:calidad_de_atencion_amabilid | 0.766 | 0.044 | 0.783 | 0.024 | -0.017 |
| s:calidad_de_atencion_consulta | 0.756 | 0.021 | 0.719 | 0.032 | 0.037 |
| s:calidad_de_atencion_medica_r | 0.78 | 0.026 | 0.728 | 0.022 | 0.052 |
| c:canales_digitales | 0.785 | 0.034 | 0.766 | 0.043 | 0.019 |
| c:medio_pago_cuenta_destino | 0.835 | 0.037 | 0.803 | 0.009 | 0.032 |
| c:valoracion_general_servicio | 0.766 | 0.009 | 0.753 | 0.088 | 0.013 |

## F1 por etiqueta (media y rango de 3 semillas) — validation
| etiqueta | Tulio media | Tulio rango | BETO media | BETO rango | Δ media T−B |
|---|---|---|---|---|---|
| c:tiempos_general | 0.907 | 0.007 | 0.911 | 0.008 | -0.004 |
| s:tiempos_general_recepcion_ti | 0.884 | 0.015 | 0.876 | 0.006 | 0.008 |
| s:tiempos_general_tiempos_aten | 0.57 | 0.094 | 0.533 | 0.111 | 0.037 |
| c:monto_calculo_pago | 0.854 | 0.045 | 0.753 | 0.028 | 0.101 |
| c:periodicidad_fraccionamiento | 0.867 | 0.033 | 0.838 | 0.019 | 0.029 |
| c:informacion_comunicacion | 0.841 | 0.018 | 0.859 | 0.027 | -0.018 |
| s:informacion_comunicacion_avi | 0.683 | 0.027 | 0.713 | 0.092 | -0.03 |
| s:informacion_comunicacion_req | 0.867 | 0.056 | 0.83 | 0.035 | 0.037 |
| s:informacion_comunicacion_det | 0.762 | 0.024 | 0.754 | 0.032 | 0.008 |
| c:gestion_tramites_documentos | 0.763 | 0.024 | 0.74 | 0.022 | 0.023 |
| c:calidad_de_atencion | 0.889 | 0.013 | 0.876 | 0.032 | 0.013 |
| s:calidad_de_atencion_amabilid | 0.827 | 0.019 | 0.821 | 0.022 | 0.006 |
| s:calidad_de_atencion_consulta | 0.71 | 0.025 | 0.713 | 0.098 | -0.003 |
| s:calidad_de_atencion_medica_r | 0.841 | 0.055 | 0.776 | 0.022 | 0.065 |
| c:canales_digitales | 0.815 | 0.091 | 0.806 | 0.141 | 0.009 |
| c:medio_pago_cuenta_destino | 0.939 | 0.032 | 0.913 | 0.045 | 0.026 |
| c:valoracion_general_servicio | 0.833 | 0.007 | 0.806 | 0.108 | 0.027 |

## Etiquetas inestables (rango de F1 > 0,05)
- OOF | Tulio: ninguna
- OOF | BETO: {'c:valoracion_general_servicio': 0.088}
- val | Tulio: {'s:tiempos_general_tiempos_aten': 0.094, 'c:canales_digitales': 0.091, 's:informacion_comunicacion_req': 0.056, 's:calidad_de_atencion_medica_r': 0.055}
- val | BETO: {'c:canales_digitales': 0.141, 's:tiempos_general_tiempos_aten': 0.111, 'c:valoracion_general_servicio': 0.108, 's:calidad_de_atencion_consulta': 0.098, 's:informacion_comunicacion_avi': 0.092}

## Candidatos registrados (SHA-256 `978e8d493fb9b37d…`)
| candidato | fuente | micro_f1 | macro_f1 | hamming_loss |
|---|---|---|---|---|
| Tulio E4 | Fase 5A | 0.8468 | 0.8174 | 0.0405 |
| BETO E4 | Fase 5B | 0.8259 | 0.7782 | 0.0452 |
| SVM 3B | Fase 3B (selección oficial OOF) | 0.7082 | 0.6744 | 0.0826 |
| RL 3A | Fase 3A; elegida por el responsable en lugar de la selección 3B, según validation y menor complejidad | 0.7003 | 0.671 | 0.0794 |
| NB 3B | Fase 3B (selección oficial OOF) | 0.6621 | 0.6165 | 0.091 |
