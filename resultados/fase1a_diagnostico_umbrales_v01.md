# Fase 1A — Diagnóstico de umbrales (v01)

Cinco modelos oficiales (E3.1, E3.2, E3.3 α=0,01, E4.1, E4.2); solo train y validation; test no utilizado.
Asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`. Reproducción de las métricas oficiales: verificada para los cinco modelos.
Criterios: D si AP < 0.4; U si AP ≥ 0.4 y brecha ≥ 0.1; E en otro caso; `*` = subajuste (AP train < 0.6).
El F1 óptimo se calcula en validation y es una cota optimista.

## Resumen por modelo
| modelo | f1_oficial | f1_optimo_val | brecha_f1 | U | E | D | subajuste |
|---|---|---|---|---|---|---|---|
| RL | 0.646 | 0.6951 | 0.0491 | 1 | 16 | 0 | 0 |
| SVM | 0.6626 | 0.6981 | 0.0355 | 1 | 16 | 0 | 0 |
| NB | 0.5244 | 0.6213 | 0.097 | 6 | 8 | 3 | 0 |
| Tulio | 0.5508 | 0.7424 | 0.1916 | 12 | 5 | 0 | 0 |
| BETO | 0.5301 | 0.7218 | 0.1917 | 11 | 5 | 1 | 0 |

## Average Precision en validation
| etiqueta | prev | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|---|
| cat_tiempos_general | 0.4902 | 0.8246 | 0.8784 | 0.8828 | 0.9668 | 0.9639 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.3118 | 0.7072 | 0.7215 | 0.6564 | 0.9248 | 0.9274 |
| sub_tiempos_general_tiempos_atencion | 0.0412 | 0.4059 | 0.406 | 0.308 | 0.4724 | 0.4896 |
| cat_monto_calculo_pago | 0.1039 | 0.7351 | 0.7814 | 0.6619 | 0.7032 | 0.7517 |
| cat_periodicidad_fraccionamiento_pago | 0.0725 | 0.753 | 0.7773 | 0.587 | 0.666 | 0.7708 |
| cat_informacion_comunicacion | 0.2549 | 0.781 | 0.8039 | 0.7659 | 0.9114 | 0.873 |
| sub_informacion_comunicacion_avisos_estado | 0.102 | 0.4848 | 0.4872 | 0.3648 | 0.6769 | 0.6039 |
| sub_informacion_comunicacion_requisitos | 0.0412 | 0.808 | 0.8243 | 0.6764 | 0.7276 | 0.8142 |
| sub_informacion_comunicacion_detalle_pago | 0.0745 | 0.6737 | 0.6229 | 0.5961 | 0.7648 | 0.7518 |
| cat_gestion_tramites_documentos | 0.1 | 0.6018 | 0.6397 | 0.5637 | 0.7832 | 0.6985 |
| cat_calidad_de_atencion | 0.2176 | 0.9192 | 0.9315 | 0.8734 | 0.9165 | 0.9112 |
| sub_calidad_de_atencion_amabilidad_trato | 0.0667 | 0.774 | 0.8128 | 0.6635 | 0.8285 | 0.8688 |
| sub_calidad_de_atencion_consultas_resolucion | 0.0824 | 0.6884 | 0.7164 | 0.4854 | 0.6566 | 0.6095 |
| sub_calidad_de_atencion_medica_reposo | 0.0569 | 0.7346 | 0.793 | 0.6642 | 0.8059 | 0.7781 |
| cat_canales_digitales | 0.0451 | 0.5349 | 0.5557 | 0.364 | 0.4538 | 0.3723 |
| cat_medio_pago_cuenta_destino | 0.0647 | 0.9003 | 0.927 | 0.7445 | 0.83 | 0.7304 |
| cat_valoracion_general_servicio | 0.0686 | 0.7306 | 0.7392 | 0.7662 | 0.7903 | 0.8025 |

## Brecha F1 óptimo − F1 oficial
| etiqueta | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| cat_tiempos_general | 0.0075 | 0.0158 | 0.0069 | 0.0068 | 0.0107 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.0156 | 0.017 | 0.0338 | 0.016 | 0.0108 |
| sub_tiempos_general_tiempos_atencion | 0.0862 | 0.068 | 0.0026 | 0.375 | 0.4091 |
| cat_monto_calculo_pago | 0.0414 | 0.0366 | 0.0794 | 0.2399 | 0.1138 |
| cat_periodicidad_fraccionamiento_pago | 0.0811 | 0.0332 | 0.0695 | 0.3161 | 0.2007 |
| cat_informacion_comunicacion | 0.0257 | 0.0309 | 0.0169 | 0.0048 | 0.0065 |
| sub_informacion_comunicacion_avisos_estado | 0.0205 | 0.0219 | 0.058 | 0.149 | 0.0671 |
| sub_informacion_comunicacion_requisitos | 0.0 | 0.105 | 0.0184 | 0.47 | 0.5712 |
| sub_informacion_comunicacion_detalle_pago | 0.0538 | 0.0371 | 0.2926 | 0.1641 | 0.1535 |
| cat_gestion_tramites_documentos | 0.0435 | 0.0133 | 0.1173 | 0.1467 | 0.2548 |
| cat_calidad_de_atencion | 0.0733 | 0.0161 | 0.011 | 0.0041 | 0.0182 |
| sub_calidad_de_atencion_amabilidad_trato | 0.02 | 0.0643 | 0.0773 | 0.1176 | 0.1217 |
| sub_calidad_de_atencion_consultas_resolucion | 0.0896 | 0.0276 | 0.1885 | 0.0517 | 0.1667 |
| sub_calidad_de_atencion_medica_reposo | 0.1859 | 0.0488 | 0.1214 | 0.1848 | 0.2762 |
| cat_canales_digitales | 0.0336 | 0.0 | 0.1811 | 0.5405 | 0.4103 |
| cat_medio_pago_cuenta_destino | 0.017 | 0.0375 | 0.2035 | 0.2925 | 0.3261 |
| cat_valoracion_general_servicio | 0.0402 | 0.0303 | 0.1702 | 0.1768 | 0.1409 |

## Clasificación
| etiqueta | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| cat_tiempos_general | E | E | E | E | E |
| sub_tiempos_general_recepcion_tiempos_pago | E | E | E | E | E |
| sub_tiempos_general_tiempos_atencion | E | E | D | U | U |
| cat_monto_calculo_pago | E | E | E | U | U |
| cat_periodicidad_fraccionamiento_pago | E | E | E | U | U |
| cat_informacion_comunicacion | E | E | E | E | E |
| sub_informacion_comunicacion_avisos_estado | E | E | D | U | E |
| sub_informacion_comunicacion_requisitos | E | U | E | U | U |
| sub_informacion_comunicacion_detalle_pago | E | E | U | U | U |
| cat_gestion_tramites_documentos | E | E | U | U | U |
| cat_calidad_de_atencion | E | E | E | E | E |
| sub_calidad_de_atencion_amabilidad_trato | E | E | E | U | U |
| sub_calidad_de_atencion_consultas_resolucion | E | E | U | E | U |
| sub_calidad_de_atencion_medica_reposo | U | E | U | U | U |
| cat_canales_digitales | E | E | D | U | D |
| cat_medio_pago_cuenta_destino | E | E | U | U | U |
| cat_valoracion_general_servicio | E | E | U | U | U |

## Efecto de la jerarquía en AP (categorías)
| categoria | RL | SVM | NB | Tulio | BETO |
|---|---|---|---|---|---|
| c:tiempos_general | -0.0861 | -0.0342 | -0.0014 | -0.0022 | 0.0006 |
| c:monto_calculo_pago | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| c:periodicidad_fraccionamiento_pag | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| c:informacion_comunicacion | -0.0198 | -0.0073 | -0.0002 | -0.0006 | -0.0003 |
| c:gestion_tramites_documentos | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| c:calidad_de_atencion | 0.0006 | 0.0052 | 0.005 | 0.0003 | -0.0002 |
| c:canales_digitales | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| c:medio_pago_cuenta_destino | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| c:valoracion_general_servicio | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
