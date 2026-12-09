# Fase 1B — Ajuste de umbrales con OOF (v01)

Tulio y BETO; 3 folds agrupados y estratificados en train (SHA-256 `3b969af66de3edd9…`); 6 entrenamientos desde los pesos preentrenados con la configuración de E4.
Umbrales estimados solo con OOF y congelados (SHA-256 `8cac30071fc33da7…`); aplicados una vez a validation de los modelos oficiales. Test no utilizado.
Estrategias seleccionadas: Tulio: por_etiqueta, BETO: por_etiqueta.

## Métricas OOF (train)
| modelo | estrategia | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| Tulio | original | 0.6952 | 0.3291 | 0.8773 | 0.5757 | 0.727 | 0.2793 | 0.062 | 0.3749 |
| Tulio | global | 0.7369 | 0.6194 | 0.6718 | 0.816 | 0.6254 | 0.6645 | 0.0715 | 0.3813 |
| Tulio | por_etiqueta | 0.7646 | 0.6519 | 0.7437 | 0.7868 | 0.6544 | 0.6633 | 0.0595 | 0.4491 |
| BETO | original | 0.6779 | 0.3307 | 0.8762 | 0.5528 | 0.7193 | 0.2721 | 0.0645 | 0.3749 |
| BETO | global | 0.6943 | 0.5914 | 0.5925 | 0.8383 | 0.514 | 0.7143 | 0.0906 | 0.3036 |
| BETO | por_etiqueta | 0.7411 | 0.6229 | 0.7082 | 0.7773 | 0.5965 | 0.6601 | 0.0667 | 0.4259 |

## Métricas en validation
| modelo | estrategia | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match | seleccionada |
|---|---|---|---|---|---|---|---|---|---|---|
| Tulio | original | 0.7506 | 0.5508 | 0.8694 | 0.6604 | 0.8026 | 0.4581 | 0.0566 | 0.4196 | False |
| Tulio | global | 0.7746 | 0.6983 | 0.7048 | 0.8597 | 0.6654 | 0.7658 | 0.0646 | 0.4176 | False |
| Tulio | por_etiqueta | 0.7855 | 0.7118 | 0.7446 | 0.8311 | 0.6766 | 0.7647 | 0.0586 | 0.4686 | True |
| BETO | original | 0.7409 | 0.5301 | 0.8699 | 0.6452 | 0.8353 | 0.4385 | 0.0582 | 0.4275 | False |
| BETO | global | 0.7376 | 0.6692 | 0.6386 | 0.8731 | 0.582 | 0.7992 | 0.0802 | 0.3706 | False |
| BETO | por_etiqueta | 0.7706 | 0.6951 | 0.7224 | 0.8257 | 0.6448 | 0.7617 | 0.0634 | 0.4549 | True |

## Umbrales y F1 por etiqueta (validation, estrategia seleccionada)
| modelo | etiqueta | umbral | soporte_val | predichos_original | predichos_ajustado | f1_val_original | f1_val_ajustado | delta_f1 | f1_oof_original | f1_oof_ajustado |
|---|---|---|---|---|---|---|---|---|---|---|
| Tulio | cat_tiempos_general | 0.5 | 250 | 248 | 254 | 0.9157 | 0.9087 | -0.0069 | 0.9185 | 0.9152 |
| Tulio | sub_tiempos_general_recepcion_tiempos_pago | 0.45 | 159 | 164 | 167 | 0.8669 | 0.8773 | 0.0104 | 0.8518 | 0.8548 |
| Tulio | sub_tiempos_general_tiempos_atencion | 0.25 | 21 | 3 | 26 | 0.1667 | 0.5106 | 0.344 | 0.0 | 0.4974 |
| Tulio | cat_monto_calculo_pago | 0.25 | 53 | 29 | 63 | 0.5122 | 0.7414 | 0.2292 | 0.3387 | 0.583 |
| Tulio | cat_periodicidad_fraccionamiento_pago | 0.2 | 37 | 13 | 60 | 0.36 | 0.6392 | 0.2792 | 0.0347 | 0.5542 |
| Tulio | cat_informacion_comunicacion | 0.4 | 130 | 127 | 147 | 0.8405 | 0.8087 | -0.0318 | 0.8382 | 0.8516 |
| Tulio | sub_informacion_comunicacion_avisos_estado | 0.25 | 52 | 33 | 89 | 0.5176 | 0.6525 | 0.1348 | 0.3175 | 0.5903 |
| Tulio | sub_informacion_comunicacion_requisitos | 0.2 | 21 | 3 | 34 | 0.25 | 0.6909 | 0.4409 | 0.0777 | 0.6055 |
| Tulio | sub_informacion_comunicacion_detalle_pago | 0.35 | 38 | 19 | 38 | 0.5965 | 0.7105 | 0.114 | 0.3119 | 0.6813 |
| Tulio | cat_gestion_tramites_documentos | 0.25 | 51 | 24 | 56 | 0.5867 | 0.7103 | 0.1236 | 0.2976 | 0.5333 |
| Tulio | cat_calidad_de_atencion | 0.25 | 111 | 102 | 124 | 0.8638 | 0.8511 | -0.0128 | 0.8325 | 0.8393 |
| Tulio | sub_calidad_de_atencion_amabilidad_trato | 0.35 | 34 | 16 | 35 | 0.64 | 0.7246 | 0.0846 | 0.0377 | 0.5906 |
| Tulio | sub_calidad_de_atencion_consultas_resolucion | 0.35 | 42 | 28 | 37 | 0.6 | 0.6329 | 0.0329 | 0.5324 | 0.6702 |
| Tulio | sub_calidad_de_atencion_medica_reposo | 0.25 | 29 | 16 | 28 | 0.6222 | 0.807 | 0.1848 | 0.1781 | 0.6555 |
| Tulio | cat_canales_digitales | 0.2 | 23 | 0 | 24 | 0.0 | 0.4681 | 0.4681 | 0.0 | 0.3825 |
| Tulio | cat_medio_pago_cuenta_destino | 0.2 | 33 | 10 | 31 | 0.4651 | 0.7188 | 0.2536 | 0.0 | 0.6444 |
| Tulio | cat_valoracion_general_servicio | 0.25 | 35 | 15 | 36 | 0.56 | 0.6479 | 0.0879 | 0.0267 | 0.6327 |
| BETO | cat_tiempos_general | 0.45 | 250 | 253 | 262 | 0.9105 | 0.9023 | -0.0082 | 0.9079 | 0.9073 |
| BETO | sub_tiempos_general_recepcion_tiempos_pago | 0.45 | 159 | 158 | 162 | 0.8454 | 0.8536 | 0.0082 | 0.8298 | 0.8334 |
| BETO | sub_tiempos_general_tiempos_atencion | 0.2 | 21 | 1 | 34 | 0.0909 | 0.4727 | 0.3818 | 0.0 | 0.4414 |
| BETO | cat_monto_calculo_pago | 0.2 | 53 | 34 | 65 | 0.5977 | 0.6949 | 0.0972 | 0.2781 | 0.5581 |
| BETO | cat_periodicidad_fraccionamiento_pago | 0.25 | 37 | 14 | 46 | 0.5098 | 0.6747 | 0.1649 | 0.0231 | 0.5771 |
| BETO | cat_informacion_comunicacion | 0.35 | 130 | 126 | 147 | 0.8281 | 0.8159 | -0.0122 | 0.8094 | 0.8268 |
| BETO | sub_informacion_comunicacion_avisos_estado | 0.3 | 52 | 31 | 73 | 0.5301 | 0.576 | 0.0459 | 0.2772 | 0.5887 |
| BETO | sub_informacion_comunicacion_requisitos | 0.2 | 21 | 2 | 31 | 0.1739 | 0.7308 | 0.5569 | 0.04 | 0.6262 |
| BETO | sub_informacion_comunicacion_detalle_pago | 0.3 | 38 | 19 | 41 | 0.5965 | 0.7342 | 0.1377 | 0.4348 | 0.6942 |
| BETO | cat_gestion_tramites_documentos | 0.2 | 51 | 16 | 68 | 0.4179 | 0.6555 | 0.2376 | 0.1866 | 0.5142 |
| BETO | cat_calidad_de_atencion | 0.2 | 111 | 100 | 127 | 0.8626 | 0.8571 | -0.0054 | 0.7929 | 0.8172 |
| BETO | sub_calidad_de_atencion_amabilidad_trato | 0.3 | 34 | 20 | 44 | 0.7037 | 0.6923 | -0.0114 | 0.4689 | 0.6254 |
| BETO | sub_calidad_de_atencion_consultas_resolucion | 0.3 | 42 | 22 | 42 | 0.5 | 0.6429 | 0.1429 | 0.332 | 0.5957 |
| BETO | sub_calidad_de_atencion_medica_reposo | 0.25 | 29 | 13 | 27 | 0.5238 | 0.7857 | 0.2619 | 0.1892 | 0.626 |
| BETO | cat_canales_digitales | 0.2 | 23 | 0 | 30 | 0.0 | 0.3774 | 0.3774 | 0.0 | 0.4055 |
| BETO | cat_medio_pago_cuenta_destino | 0.2 | 33 | 7 | 39 | 0.35 | 0.6667 | 0.3167 | 0.0 | 0.3228 |
| BETO | cat_valoracion_general_servicio | 0.2 | 35 | 14 | 41 | 0.5714 | 0.6842 | 0.1128 | 0.0526 | 0.6298 |

## Etiquetas que mejoran, empeoran o se mantienen (|Δ F1| > 0,005)
| resultado | Tulio | BETO |
|---|---|---|
| mejoran | 14 | 13 |
| empeoran | 3 | 4 |
| se mantienen | 0 | 0 |

## Etiquetas foco
| modelo | etiqueta | umbral | predichos | precision | recall | f1 | cota_1a |
|---|---|---|---|---|---|---|---|
| Tulio | c:canales_digitales | 0.5 | 0 | 0.0 | 0.0 | 0.0 | 0.5405 |
| Tulio | c:canales_digitales | 0.2 | 24 | 0.458 | 0.478 | 0.468 | 0.5405 |
| Tulio | s:informacion_comunicacion_requisi | 0.5 | 3 | 1.0 | 0.143 | 0.25 | 0.72 |
| Tulio | s:informacion_comunicacion_requisi | 0.2 | 34 | 0.559 | 0.905 | 0.691 | 0.72 |
| Tulio | s:tiempos_general_tiempos_atencion | 0.5 | 3 | 0.667 | 0.095 | 0.167 | 0.5417 |
| Tulio | s:tiempos_general_tiempos_atencion | 0.25 | 26 | 0.462 | 0.571 | 0.511 | 0.5417 |
| BETO | c:canales_digitales | 0.5 | 0 | 0.0 | 0.0 | 0.0 | 0.4103 |
| BETO | c:canales_digitales | 0.2 | 30 | 0.333 | 0.435 | 0.377 | 0.4103 |
| BETO | s:informacion_comunicacion_requisi | 0.5 | 2 | 1.0 | 0.095 | 0.174 | 0.7451 |
| BETO | s:informacion_comunicacion_requisi | 0.2 | 31 | 0.613 | 0.905 | 0.731 | 0.7451 |
| BETO | s:tiempos_general_tiempos_atencion | 0.5 | 1 | 1.0 | 0.048 | 0.091 | 0.5 |
| BETO | s:tiempos_general_tiempos_atencion | 0.2 | 34 | 0.382 | 0.619 | 0.473 | 0.5 |

## Efecto de la jerarquía (validation)
| indicador | Tulio | BETO |
|---|---|---|
| violaciones_crudas | 17.0 | 9.0 |
| celdas_activadas | 17.0 | 9.0 |
| micro_f1_cruda | 0.7895 | 0.7727 |
| micro_f1_jerarquica | 0.7855 | 0.7706 |
| macro_f1_cruda | 0.7139 | 0.696 |
| macro_f1_jerarquica | 0.7118 | 0.6951 |
| violaciones_crudas_original | 3.0 | 2.0 |
