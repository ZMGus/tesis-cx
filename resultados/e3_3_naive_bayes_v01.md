# E3.3 — Naive Bayes multinomial + TF-IDF (v01)

Entrenado con train (2625); evaluado en train y validation (510). Test no utilizado.
Base SHA-256 `59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e`; asignaciones SHA-256 `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

TF-IDF (idéntico a E3.1 y E3.2): `{'lowercase': True, 'strip_accents': 'unicode', 'ngram_range': (1, 2), 'min_df': 2, 'max_df': 0.95, 'sublinear_tf': True}`; vocabulario: 5169 términos.
MultinomialNB, variantes: `{'alpha_1': {'alpha': 1.0, 'fit_prior': True}, 'alpha_regla': {'alpha': 0.01, 'fit_prior': True}}`; oficial: `alpha_regla` (α = 0.01).
Regla de α (solo train): mayor potencia de 10 candidata con alpha·n < min N_y (solo train); n = 5169; N_y mínimo = 279 (cat_valoracion_general_servicio).
Umbral P(y=1|x) > 0.5. Tratamiento jerárquico: propagación hacia arriba: sub=1 ⇒ categoría padre=1 (solo predicciones; etiquetas sin modificar).

## Métricas agregadas
| variante | conjunto | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|
| alpha_1 | train_cruda | 0.5918 | 0.2104 | 0.9489 | 0.43 | 0.6983 | 0.1639 | 0.0728 | 0.3143 |
| alpha_1 | train_jerarquica | 0.5927 | 0.2105 | 0.949 | 0.4309 | 0.6983 | 0.1641 | 0.0727 | 0.3143 |
| alpha_1 | val_cruda | 0.4165 | 0.1219 | 0.8151 | 0.2797 | 0.2744 | 0.0974 | 0.1012 | 0.1588 |
| alpha_1 | val_jerarquica | 0.4165 | 0.1219 | 0.8151 | 0.2797 | 0.2744 | 0.0974 | 0.1012 | 0.1588 |
| alpha_regla | train_cruda | 0.9606 | 0.962 | 0.9657 | 0.9556 | 0.975 | 0.9501 | 0.0096 | 0.872 |
| alpha_regla | train_jerarquica | 0.9616 | 0.9626 | 0.9634 | 0.9598 | 0.9743 | 0.952 | 0.0094 | 0.8804 |
| alpha_regla | val_cruda | 0.6308 | 0.5247 | 0.7386 | 0.5505 | 0.776 | 0.4239 | 0.0832 | 0.3137 |
| alpha_regla | val_jerarquica | 0.6309 | 0.5244 | 0.7357 | 0.5523 | 0.7749 | 0.4244 | 0.0834 | 0.3137 |

## Comparación con E3.1 y E3.2 (validation, jerárquica)
| métrica | RL (E3.1) | SVM (E3.2) | NB α=1 | NB α=0.01 | Δ vs RL | Δ vs SVM |
|---|---|---|---|---|---|---|
| micro_f1 | 0.6801 | 0.6976 | 0.4165 | 0.6309 | -0.0492 | -0.0667 |
| macro_f1 | 0.646 | 0.6626 | 0.1219 | 0.5244 | -0.1216 | -0.1382 |
| micro_precision | 0.5931 | 0.6844 | 0.8151 | 0.7357 | 0.1426 | 0.0513 |
| micro_recall | 0.7971 | 0.7113 | 0.2797 | 0.5523 | -0.2448 | -0.159 |
| macro_precision | 0.5688 | 0.6845 | 0.2744 | 0.7749 | 0.2061 | 0.0904 |
| macro_recall | 0.7631 | 0.6498 | 0.0974 | 0.4244 | -0.3387 | -0.2254 |
| samples_f1 | 0.6605 | 0.6641 | 0.3543 | 0.5972 | -0.0633 | -0.0669 |
| hamming_loss | 0.0968 | 0.0796 | 0.1012 | 0.0834 | -0.0134 | 0.0038 |
| exact_match | 0.3157 | 0.3863 | 0.1588 | 0.3137 | -0.002 | -0.0726 |

## Por etiqueta (validation, jerárquica, variante oficial)
| etiqueta | nivel | precision | recall | f1 | soporte | predichos | f1_train | f1_alpha_1 | f1_rl | f1_svm | delta_f1_svm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cat_tiempos_general | categoria | 0.7463 | 0.8 | 0.7722 | 250 | 268 | 0.9732 | 0.7924 | 0.7673 | 0.7769 | -0.0047 |
| sub_tiempos_general_recepcion_tiempos_pago | subcategoria | 0.6641 | 0.5346 | 0.5923 | 159 | 128 | 0.92 | 0.3941 | 0.663 | 0.6391 | -0.0468 |
| sub_tiempos_general_tiempos_atencion | subcategoria | 1.0 | 0.1905 | 0.32 | 21 | 4 | 0.9362 | 0.0 | 0.4138 | 0.381 | -0.061 |
| cat_monto_calculo_pago | categoria | 0.8462 | 0.4151 | 0.557 | 53 | 26 | 0.9382 | 0.0 | 0.6716 | 0.6667 | -0.1097 |
| cat_periodicidad_fraccionamiento_pago | categoria | 0.7895 | 0.4054 | 0.5357 | 37 | 19 | 0.9792 | 0.0 | 0.6353 | 0.697 | -0.1613 |
| cat_informacion_comunicacion | categoria | 0.6935 | 0.6615 | 0.6772 | 130 | 124 | 0.9709 | 0.2895 | 0.6962 | 0.7014 | -0.0242 |
| sub_informacion_comunicacion_avisos_estado | subcategoria | 0.6 | 0.2308 | 0.3333 | 52 | 20 | 0.956 | 0.0 | 0.518 | 0.4727 | -0.1394 |
| sub_informacion_comunicacion_requisitos | subcategoria | 1.0 | 0.5238 | 0.6875 | 21 | 11 | 0.9949 | 0.0 | 0.7755 | 0.6341 | 0.0534 |
| sub_informacion_comunicacion_detalle_pago | subcategoria | 0.6875 | 0.2895 | 0.4074 | 38 | 16 | 0.9687 | 0.0 | 0.5591 | 0.5526 | -0.1452 |
| cat_gestion_tramites_documentos | categoria | 0.6667 | 0.3922 | 0.4938 | 51 | 30 | 0.958 | 0.0 | 0.6232 | 0.6667 | -0.1729 |
| cat_calidad_de_atencion | categoria | 0.7963 | 0.7748 | 0.7854 | 111 | 108 | 0.9811 | 0.549 | 0.7903 | 0.8384 | -0.053 |
| sub_calidad_de_atencion_amabilidad_trato | subcategoria | 0.64 | 0.4706 | 0.5424 | 34 | 25 | 0.9595 | 0.0 | 0.6744 | 0.6857 | -0.1433 |
| sub_calidad_de_atencion_consultas_resolucion | subcategoria | 0.625 | 0.2381 | 0.3448 | 42 | 16 | 0.9767 | 0.0465 | 0.5962 | 0.6829 | -0.3381 |
| sub_calidad_de_atencion_medica_reposo | subcategoria | 0.8462 | 0.3793 | 0.5238 | 29 | 13 | 0.9848 | 0.0 | 0.5641 | 0.7059 | -0.1821 |
| cat_canales_digitales | categoria | 0.5714 | 0.1739 | 0.2667 | 23 | 7 | 0.9904 | 0.0 | 0.6047 | 0.6667 | -0.4 |
| cat_medio_pago_cuenta_destino | categoria | 1.0 | 0.3636 | 0.5333 | 33 | 12 | 0.9735 | 0.0 | 0.8116 | 0.8197 | -0.2864 |
| cat_valoracion_general_servicio | categoria | 1.0 | 0.3714 | 0.5417 | 35 | 13 | 0.9025 | 0.0 | 0.6176 | 0.6774 | -0.1357 |
