# E3.1 — Regresión logística + TF-IDF (v01)

Entrenado con train (2625); evaluado en train y validation (510). Test no utilizado.
Base SHA-256 `59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e`; asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

TF-IDF: `{'lowercase': True, 'strip_accents': 'unicode', 'ngram_range': (1, 2), 'min_df': 2, 'max_df': 0.95, 'sublinear_tf': True}`; vocabulario: 5169 términos.
Regresión logística: `{'C': 1.0, 'class_weight': 'balanced', 'solver': 'liblinear', 'max_iter': 1000, 'random_state': 42}`; umbral 0.5.
Tratamiento jerárquico: propagación hacia arriba: sub=1 ⇒ categoría padre=1 (solo predicciones; etiquetas sin modificar).

## Métricas agregadas
| conjunto | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| train_cruda | 0.8799 | 0.8642 | 0.8126 | 0.9593 | 0.7743 | 0.9866 | 0.0322 | 0.6259 |
| train_jerarquica | 0.8695 | 0.8592 | 0.7804 | 0.9816 | 0.7595 | 0.9933 | 0.0362 | 0.6537 |
| val_cruda | 0.6867 | 0.6503 | 0.6224 | 0.7659 | 0.5857 | 0.7526 | 0.0902 | 0.302 |
| val_jerarquica | 0.6801 | 0.646 | 0.5931 | 0.7971 | 0.5688 | 0.7631 | 0.0968 | 0.3157 |

## Por etiqueta (validation, jerárquica)
| etiqueta | nivel | precision | recall | f1 | soporte | predichos | f1_train |
|---|---|---|---|---|---|---|---|
| cat_tiempos_general | categoria | 0.7033 | 0.844 | 0.7673 | 250 | 300 | 0.9128 |
| sub_tiempos_general_recepcion_tiempos_pago | subcategoria | 0.5874 | 0.761 | 0.663 | 159 | 206 | 0.8513 |
| sub_tiempos_general_tiempos_atencion | subcategoria | 0.3243 | 0.5714 | 0.4138 | 21 | 37 | 0.8326 |
| cat_monto_calculo_pago | categoria | 0.5556 | 0.8491 | 0.6716 | 53 | 81 | 0.8235 |
| cat_periodicidad_fraccionamiento_pago | categoria | 0.5625 | 0.7297 | 0.6353 | 37 | 48 | 0.9091 |
| cat_informacion_comunicacion | categoria | 0.5914 | 0.8462 | 0.6962 | 130 | 186 | 0.8479 |
| sub_informacion_comunicacion_avisos_estado | subcategoria | 0.4138 | 0.6923 | 0.518 | 52 | 87 | 0.7827 |
| sub_informacion_comunicacion_requisitos | subcategoria | 0.6786 | 0.9048 | 0.7755 | 21 | 28 | 0.8448 |
| sub_informacion_comunicacion_detalle_pago | subcategoria | 0.4727 | 0.6842 | 0.5591 | 38 | 55 | 0.8704 |
| cat_gestion_tramites_documentos | categoria | 0.4943 | 0.8431 | 0.6232 | 51 | 87 | 0.8362 |
| cat_calidad_de_atencion | categoria | 0.7153 | 0.8829 | 0.7903 | 111 | 137 | 0.9138 |
| sub_calidad_de_atencion_amabilidad_trato | subcategoria | 0.5577 | 0.8529 | 0.6744 | 34 | 52 | 0.8455 |
| sub_calidad_de_atencion_consultas_resolucion | subcategoria | 0.5 | 0.7381 | 0.5962 | 42 | 62 | 0.854 |
| sub_calidad_de_atencion_medica_reposo | subcategoria | 0.449 | 0.7586 | 0.5641 | 29 | 49 | 0.8185 |
| cat_canales_digitales | categoria | 0.65 | 0.5652 | 0.6047 | 23 | 20 | 0.8898 |
| cat_medio_pago_cuenta_destino | categoria | 0.7778 | 0.8485 | 0.8116 | 33 | 36 | 0.9362 |
| cat_valoracion_general_servicio | categoria | 0.6364 | 0.6 | 0.6176 | 35 | 33 | 0.8367 |
