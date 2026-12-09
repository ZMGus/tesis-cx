# E3.2 — SVM lineal + TF-IDF (v01)

Entrenado con train (2625); evaluado en train y validation (510). Test no utilizado.
Base SHA-256 `59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e`; asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

TF-IDF (idéntico a E3.1): `{'lowercase': True, 'strip_accents': 'unicode', 'ngram_range': (1, 2), 'min_df': 2, 'max_df': 0.95, 'sublinear_tf': True}`; vocabulario: 5169 términos.
LinearSVC: `{'C': 1.0, 'loss': 'squared_hinge', 'class_weight': 'balanced', 'dual': 'auto', 'max_iter': 10000, 'random_state': 42}`; umbral de decisión f(x) > 0.0; avisos de no convergencia: 0.
Tratamiento jerárquico: propagación hacia arriba: sub=1 ⇒ categoría padre=1 (solo predicciones; etiquetas sin modificar).

## Métricas agregadas
| conjunto | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| train_cruda | 0.9874 | 0.985 | 0.977 | 0.998 | 0.9717 | 0.9988 | 0.0031 | 0.9539 |
| train_jerarquica | 0.9842 | 0.9839 | 0.9699 | 0.9989 | 0.9693 | 0.999 | 0.0039 | 0.955 |
| val_cruda | 0.7041 | 0.6658 | 0.7131 | 0.6953 | 0.6962 | 0.6436 | 0.0754 | 0.3745 |
| val_jerarquica | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.0796 | 0.3863 |

## Comparación con E3.1 (validation, jerárquica)
| métrica | RL (E3.1) | SVM (E3.2) | Δ |
|---|---|---|---|
| micro_f1 | 0.6801 | 0.6976 | 0.0175 |
| macro_f1 | 0.646 | 0.6626 | 0.0166 |
| micro_precision | 0.5931 | 0.6844 | 0.0913 |
| micro_recall | 0.7971 | 0.7113 | -0.0858 |
| macro_precision | 0.5688 | 0.6845 | 0.1157 |
| macro_recall | 0.7631 | 0.6498 | -0.1133 |
| samples_f1 | 0.6605 | 0.6641 | 0.0036 |
| hamming_loss | 0.0968 | 0.0796 | -0.0172 |
| exact_match | 0.3157 | 0.3863 | 0.0706 |

## Por etiqueta (validation, jerárquica)
| etiqueta | nivel | precision | recall | f1 | soporte | predichos | f1_train | f1_rl | delta_f1 |
|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | categoria | 0.7481 | 0.808 | 0.7769 | 250 | 270 | 0.9867 | 0.7673 | 0.0096 |
| sub_tiempos_general_recepcion_tiempos_pago | subcategoria | 0.6034 | 0.6792 | 0.6391 | 159 | 179 | 0.9766 | 0.663 | -0.0239 |
| sub_tiempos_general_tiempos_atencion | subcategoria | 0.381 | 0.381 | 0.381 | 21 | 21 | 0.9652 | 0.4138 | -0.0328 |
| cat_monto_calculo_pago | categoria | 0.6731 | 0.6604 | 0.6667 | 53 | 52 | 0.984 | 0.6716 | -0.0049 |
| cat_periodicidad_fraccionamiento_pago | categoria | 0.7931 | 0.6216 | 0.697 | 37 | 29 | 0.9884 | 0.6353 | 0.0617 |
| cat_informacion_comunicacion | categoria | 0.6392 | 0.7769 | 0.7014 | 130 | 158 | 0.983 | 0.6962 | 0.0052 |
| sub_informacion_comunicacion_avisos_estado | subcategoria | 0.4483 | 0.5 | 0.4727 | 52 | 58 | 0.9742 | 0.518 | -0.0453 |
| sub_informacion_comunicacion_requisitos | subcategoria | 0.65 | 0.619 | 0.6341 | 21 | 20 | 0.9949 | 0.7755 | -0.1414 |
| sub_informacion_comunicacion_detalle_pago | subcategoria | 0.5526 | 0.5526 | 0.5526 | 38 | 38 | 0.9889 | 0.5591 | -0.0065 |
| cat_gestion_tramites_documentos | categoria | 0.6667 | 0.6667 | 0.6667 | 51 | 51 | 0.9897 | 0.6232 | 0.0435 |
| cat_calidad_de_atencion | categoria | 0.8136 | 0.8649 | 0.8384 | 111 | 118 | 0.9896 | 0.7903 | 0.0481 |
| sub_calidad_de_atencion_amabilidad_trato | subcategoria | 0.6667 | 0.7059 | 0.6857 | 34 | 36 | 0.9905 | 0.6744 | 0.0113 |
| sub_calidad_de_atencion_consultas_resolucion | subcategoria | 0.7 | 0.6667 | 0.6829 | 42 | 40 | 1.0 | 0.5962 | 0.0867 |
| sub_calidad_de_atencion_medica_reposo | subcategoria | 0.8182 | 0.6207 | 0.7059 | 29 | 22 | 0.9744 | 0.5641 | 0.1418 |
| cat_canales_digitales | categoria | 0.8125 | 0.5652 | 0.6667 | 23 | 16 | 0.9859 | 0.6047 | 0.062 |
| cat_medio_pago_cuenta_destino | categoria | 0.8929 | 0.7576 | 0.8197 | 33 | 28 | 0.9968 | 0.8116 | 0.0081 |
| cat_valoracion_general_servicio | categoria | 0.7778 | 0.6 | 0.6774 | 35 | 27 | 0.9574 | 0.6176 | 0.0598 |
