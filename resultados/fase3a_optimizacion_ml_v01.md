# Fase 3A — Grid Search controlado de los modelos clásicos (v01)

Folds de las Fases 1B/1C (SHA-256 `3b969af66de3edd9…`); TF-IDF reajustado en cada fold; umbrales originales; jerarquía aplicada. Validation usado una sola vez tras la selección. Test no utilizado.
Criterios: Micro-F1 < original − 0.01 o Hamming > original + 0.01; principal Macro-F1 OOF jerárquico; Macro-F1 ≥ máximo − 0.002; desempate: mayor Micro-F1, menos cambios, más regularización; si la mejora de Macro-F1 OOF < 0.005, se mantiene la configuración original.

## Rejillas y selección
### RL — rejilla (OOF)
| tfidf | C | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match | macro_f1_folds_media | macro_f1_folds_std | vocabulario_medio | avisos_convergencia |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (1,2) min_df=2 | 0.25 | 0.6394 | 0.5803 | 0.5278 | 0.8109 | 0.482 | 0.7503 | 0.6384 | 0.1123 | 0.3078 | 0.58 | 0.0073 | 3660 | 0 |
| (1,2) min_df=2 | 1.0 | 0.6871 | 0.6254 | 0.6072 | 0.7912 | 0.5567 | 0.7213 | 0.6761 | 0.0885 | 0.3775 | 0.6249 | 0.0101 | 3660 | 0 |
| (1,2) min_df=2 | 4.0 | 0.7165 | 0.6506 | 0.6778 | 0.7598 | 0.6312 | 0.6759 | 0.6969 | 0.0738 | 0.4293 | 0.6498 | 0.0092 | 3660 | 0 |
| (1,2) min_df=2 | 16.0 | 0.7266 | 0.6577 | 0.7149 | 0.7386 | 0.6758 | 0.6467 | 0.7013 | 0.0683 | 0.456 | 0.6564 | 0.013 | 3660 | 0 |
| (1,1) min_df=2 | 0.25 | 0.6295 | 0.5681 | 0.5079 | 0.8277 | 0.4547 | 0.7799 | 0.6383 | 0.1196 | 0.3059 | 0.5681 | 0.0012 | 1302 | 0 |
| (1,1) min_df=2 | 1.0 | 0.6805 | 0.6219 | 0.585 | 0.8131 | 0.5311 | 0.7591 | 0.6764 | 0.0938 | 0.3596 | 0.6215 | 0.0032 | 1302 | 0 |
| (1,1) min_df=2 | 4.0 | 0.7114 | 0.6513 | 0.6468 | 0.7903 | 0.5937 | 0.7249 | 0.699 | 0.0787 | 0.4122 | 0.6506 | 0.0035 | 1302 | 0 |
| (1,1) min_df=2 | 16.0 | 0.7174 | 0.6559 | 0.6768 | 0.7633 | 0.6259 | 0.6919 | 0.7052 | 0.0738 | 0.4316 | 0.655 | 0.0059 | 1302 | 0 |
| (1,2) min_df=1 | 0.25 | 0.6304 | 0.5739 | 0.5137 | 0.8155 | 0.4796 | 0.7428 | 0.6283 | 0.1174 | 0.2983 | 0.5732 | 0.0106 | 15359 | 0 |
| (1,2) min_df=1 | 1.0 | 0.6818 | 0.6179 | 0.5986 | 0.7918 | 0.5624 | 0.7 | 0.6684 | 0.0908 | 0.3676 | 0.6171 | 0.0121 | 15359 | 0 |
| (1,2) min_df=1 | 4.0 | 0.7143 | 0.6471 | 0.6692 | 0.7658 | 0.6443 | 0.6625 | 0.691 | 0.0752 | 0.421 | 0.6459 | 0.0091 | 15359 | 0 |
| (1,2) min_df=1 | 16.0 | 0.727 | 0.6529 | 0.7126 | 0.7421 | 0.6978 | 0.6273 | 0.6993 | 0.0684 | 0.4568 | 0.6515 | 0.0106 | 15359 | 0 |

Seleccionada: TF-IDF (1,2) min_df=2, C=16.0

### SVM — rejilla (OOF)
| tfidf | C | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match | macro_f1_folds_media | macro_f1_folds_std | vocabulario_medio | avisos_convergencia |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (1,2) min_df=2 | 0.1 | 0.6881 | 0.628 | 0.6103 | 0.7885 | 0.5643 | 0.7167 | 0.6734 | 0.0878 | 0.3726 | 0.6276 | 0.0094 | 3660 | 0 |
| (1,2) min_df=2 | 0.3 | 0.7149 | 0.6489 | 0.6723 | 0.7633 | 0.6281 | 0.6763 | 0.6954 | 0.0747 | 0.4251 | 0.6481 | 0.0062 | 3660 | 0 |
| (1,2) min_df=2 | 1.0 | 0.7285 | 0.6575 | 0.7251 | 0.7319 | 0.6944 | 0.633 | 0.7007 | 0.067 | 0.4621 | 0.656 | 0.015 | 3660 | 0 |
| (1,2) min_df=2 | 3.0 | 0.7222 | 0.6474 | 0.7405 | 0.7047 | 0.7205 | 0.5996 | 0.6943 | 0.0666 | 0.4636 | 0.6459 | 0.0164 | 3660 | 0 |
| (1,1) min_df=2 | 0.1 | 0.6833 | 0.6257 | 0.5875 | 0.8164 | 0.5351 | 0.7629 | 0.6778 | 0.0929 | 0.3634 | 0.6255 | 0.0032 | 1302 | 0 |
| (1,1) min_df=2 | 0.3 | 0.7093 | 0.6498 | 0.64 | 0.7954 | 0.5882 | 0.7297 | 0.6983 | 0.08 | 0.4122 | 0.6495 | 0.0044 | 1302 | 0 |
| (1,1) min_df=2 | 1.0 | 0.7152 | 0.651 | 0.677 | 0.758 | 0.6291 | 0.6781 | 0.699 | 0.0741 | 0.4293 | 0.65 | 0.0113 | 1302 | 0 |
| (1,1) min_df=2 | 3.0 | 0.7125 | 0.6436 | 0.6917 | 0.7346 | 0.6471 | 0.6464 | 0.6926 | 0.0728 | 0.4267 | 0.643 | 0.0153 | 1302 | 0 |
| (1,2) min_df=1 | 0.1 | 0.6829 | 0.6222 | 0.6011 | 0.7903 | 0.572 | 0.699 | 0.6672 | 0.0901 | 0.3657 | 0.6215 | 0.0117 | 15359 | 0 |
| (1,2) min_df=1 | 0.3 | 0.7169 | 0.6507 | 0.6772 | 0.7616 | 0.664 | 0.6531 | 0.6925 | 0.0738 | 0.4274 | 0.6496 | 0.0091 | 15359 | 0 |
| (1,2) min_df=1 | 1.0 | 0.7306 | 0.6504 | 0.737 | 0.7242 | 0.7423 | 0.5973 | 0.697 | 0.0656 | 0.4701 | 0.6482 | 0.0149 | 15359 | 0 |
| (1,2) min_df=1 | 3.0 | 0.7278 | 0.6411 | 0.7616 | 0.6968 | 0.7866 | 0.5634 | 0.6903 | 0.064 | 0.4785 | 0.6389 | 0.0167 | 15359 | 0 |

Seleccionada: TF-IDF (1,2) min_df=2, C=1.0 (original)

### NB — rejilla (OOF)
| tfidf | alpha | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match | macro_f1_folds_media | macro_f1_folds_std | vocabulario_medio | avisos_convergencia |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (1,2) min_df=2 | 0.003 | 0.6427 | 0.5014 | 0.7602 | 0.5567 | 0.7846 | 0.3972 | 0.6078 | 0.076 | 0.3905 | 0.4999 | 0.0124 | 3660 | 0 |
| (1,2) min_df=2 | 0.01 | 0.6529 | 0.5215 | 0.7657 | 0.5691 | 0.7878 | 0.4178 | 0.6187 | 0.0743 | 0.3977 | 0.5199 | 0.0105 | 3660 | 0 |
| (1,2) min_df=2 | 0.03 | 0.6574 | 0.5263 | 0.7742 | 0.5713 | 0.8053 | 0.4209 | 0.6215 | 0.0731 | 0.3992 | 0.5249 | 0.0138 | 3660 | 0 |
| (1,2) min_df=2 | 0.1 | 0.6406 | 0.4649 | 0.795 | 0.5364 | 0.8483 | 0.3574 | 0.5975 | 0.0739 | 0.3798 | 0.4633 | 0.0148 | 3660 | 0 |
| (1,1) min_df=2 | 0.003 | 0.5976 | 0.4383 | 0.7626 | 0.4913 | 0.8238 | 0.3291 | 0.5631 | 0.0812 | 0.3356 | 0.4364 | 0.0021 | 1302 | 0 |
| (1,1) min_df=2 | 0.01 | 0.6012 | 0.4449 | 0.7675 | 0.4941 | 0.8325 | 0.3341 | 0.5669 | 0.0805 | 0.3375 | 0.4432 | 0.0031 | 1302 | 0 |
| (1,1) min_df=2 | 0.03 | 0.604 | 0.4481 | 0.7756 | 0.4946 | 0.8449 | 0.3351 | 0.568 | 0.0796 | 0.3398 | 0.4468 | 0.0077 | 1302 | 0 |
| (1,1) min_df=2 | 0.1 | 0.5878 | 0.3946 | 0.7897 | 0.4682 | 0.8737 | 0.2895 | 0.5467 | 0.0806 | 0.32 | 0.3932 | 0.014 | 1302 | 0 |
| (1,2) min_df=1 | 0.003 | 0.6277 | 0.4998 | 0.7076 | 0.564 | 0.709 | 0.4105 | 0.6002 | 0.0822 | 0.3604 | 0.4979 | 0.0133 | 15359 | 0 |
| (1,2) min_df=1 | 0.01 | 0.6383 | 0.5082 | 0.7251 | 0.57 | 0.7452 | 0.4143 | 0.6082 | 0.0793 | 0.3722 | 0.5067 | 0.0151 | 15359 | 0 |
| (1,2) min_df=1 | 0.03 | 0.6277 | 0.4555 | 0.7563 | 0.5364 | 0.7991 | 0.3552 | 0.5918 | 0.0781 | 0.3634 | 0.4536 | 0.0154 | 15359 | 0 |
| (1,2) min_df=1 | 0.1 | 0.5699 | 0.2967 | 0.793 | 0.4448 | 0.8871 | 0.221 | 0.5222 | 0.0824 | 0.3124 | 0.2953 | 0.0192 | 15359 | 0 |

Seleccionada: TF-IDF (1,2) min_df=2, alpha=0.01 (original)

## Validation: original, optimizado y referencia con umbrales 1C
| modelo | versión | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | samples_f1 | hamming_loss | exact_match |
|---|---|---|---|---|---|---|---|---|---|---|
| RL | original (E3) | 0.6801 | 0.646 | 0.5931 | 0.7971 | 0.5688 | 0.7631 | 0.6605 | 0.0968 | 0.3157 |
| RL | optimizado (3A) | 0.7003 | 0.671 | 0.6831 | 0.7185 | 0.6806 | 0.6678 | 0.6658 | 0.0794 | 0.3843 |
| RL | umbrales 1C (ref.) | 0.6924 | 0.6487 | 0.6406 | 0.7534 | 0.621 | 0.7038 | 0.6536 | 0.0864 | 0.3392 |
| SVM | original (E3) | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.6641 | 0.0796 | 0.3863 |
| SVM | optimizado (3A) | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.6641 | 0.0796 | 0.3863 |
| SVM | umbrales 1C (ref.) | 0.6976 | 0.6626 | 0.6844 | 0.7113 | 0.6845 | 0.6498 | 0.6641 | 0.0796 | 0.3863 |
| NB | original (E3) | 0.6309 | 0.5244 | 0.7357 | 0.5523 | 0.7749 | 0.4244 | 0.5972 | 0.0834 | 0.3137 |
| NB | optimizado (3A) | 0.6309 | 0.5244 | 0.7357 | 0.5523 | 0.7749 | 0.4244 | 0.5972 | 0.0834 | 0.3137 |
| NB | umbrales 1C (ref.) | 0.6359 | 0.5637 | 0.6496 | 0.6229 | 0.636 | 0.5276 | 0.6136 | 0.092 | 0.3196 |

## F1 por etiqueta (validation)
| modelo | etiqueta | soporte_val | f1_original | f1_optimizado | f1_umbrales_1c | predichos_optimizado | delta_f1 |
|---|---|---|---|---|---|---|---|
| RL | cat_tiempos_general | 250 | 0.7673 | 0.7754 | 0.7794 | 271 | 0.0081 |
| RL | sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.663 | 0.6291 | 0.6485 | 178 | -0.0339 |
| RL | sub_tiempos_general_tiempos_atencion | 21 | 0.4138 | 0.4286 | 0.4138 | 21 | 0.0148 |
| RL | cat_monto_calculo_pago | 53 | 0.6716 | 0.6972 | 0.6942 | 56 | 0.0256 |
| RL | cat_periodicidad_fraccionamiento_pago | 37 | 0.6353 | 0.7164 | 0.6944 | 30 | 0.0811 |
| RL | cat_informacion_comunicacion | 130 | 0.6962 | 0.7063 | 0.7114 | 156 | 0.0101 |
| RL | sub_informacion_comunicacion_avisos_estado | 52 | 0.518 | 0.4643 | 0.5271 | 60 | -0.0537 |
| RL | sub_informacion_comunicacion_requisitos | 21 | 0.7755 | 0.7143 | 0.6957 | 21 | -0.0612 |
| RL | sub_informacion_comunicacion_detalle_pago | 38 | 0.5591 | 0.5867 | 0.5542 | 37 | 0.0276 |
| RL | cat_gestion_tramites_documentos | 51 | 0.6232 | 0.6542 | 0.6508 | 56 | 0.031 |
| RL | cat_calidad_de_atencion | 111 | 0.7903 | 0.8482 | 0.8384 | 113 | 0.0579 |
| RL | sub_calidad_de_atencion_amabilidad_trato | 34 | 0.6744 | 0.6761 | 0.675 | 37 | 0.0017 |
| RL | sub_calidad_de_atencion_consultas_resolucion | 42 | 0.5962 | 0.6747 | 0.6383 | 41 | 0.0785 |
| RL | sub_calidad_de_atencion_medica_reposo | 29 | 0.5641 | 0.7273 | 0.6269 | 26 | 0.1632 |
| RL | cat_canales_digitales | 23 | 0.6047 | 0.6154 | 0.5641 | 16 | 0.0107 |
| RL | cat_medio_pago_cuenta_destino | 33 | 0.8116 | 0.8254 | 0.7879 | 30 | 0.0138 |
| RL | cat_valoracion_general_servicio | 35 | 0.6176 | 0.6667 | 0.5283 | 28 | 0.0491 |
| SVM | cat_tiempos_general | 250 | 0.7769 | 0.7769 | 0.7769 | 270 | 0.0 |
| SVM | sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.6391 | 0.6391 | 0.6391 | 179 | 0.0 |
| SVM | sub_tiempos_general_tiempos_atencion | 21 | 0.381 | 0.381 | 0.381 | 21 | 0.0 |
| SVM | cat_monto_calculo_pago | 53 | 0.6667 | 0.6667 | 0.6667 | 52 | 0.0 |
| SVM | cat_periodicidad_fraccionamiento_pago | 37 | 0.697 | 0.697 | 0.697 | 29 | 0.0 |
| SVM | cat_informacion_comunicacion | 130 | 0.7014 | 0.7014 | 0.7014 | 158 | 0.0 |
| SVM | sub_informacion_comunicacion_avisos_estado | 52 | 0.4727 | 0.4727 | 0.4727 | 58 | 0.0 |
| SVM | sub_informacion_comunicacion_requisitos | 21 | 0.6341 | 0.6341 | 0.6341 | 20 | 0.0 |
| SVM | sub_informacion_comunicacion_detalle_pago | 38 | 0.5526 | 0.5526 | 0.5526 | 38 | 0.0 |
| SVM | cat_gestion_tramites_documentos | 51 | 0.6667 | 0.6667 | 0.6667 | 51 | 0.0 |
| SVM | cat_calidad_de_atencion | 111 | 0.8384 | 0.8384 | 0.8384 | 118 | 0.0 |
| SVM | sub_calidad_de_atencion_amabilidad_trato | 34 | 0.6857 | 0.6857 | 0.6857 | 36 | 0.0 |
| SVM | sub_calidad_de_atencion_consultas_resolucion | 42 | 0.6829 | 0.6829 | 0.6829 | 40 | 0.0 |
| SVM | sub_calidad_de_atencion_medica_reposo | 29 | 0.7059 | 0.7059 | 0.7059 | 22 | 0.0 |
| SVM | cat_canales_digitales | 23 | 0.6667 | 0.6667 | 0.6667 | 16 | 0.0 |
| SVM | cat_medio_pago_cuenta_destino | 33 | 0.8197 | 0.8197 | 0.8197 | 28 | 0.0 |
| SVM | cat_valoracion_general_servicio | 35 | 0.6774 | 0.6774 | 0.6774 | 27 | 0.0 |
| NB | cat_tiempos_general | 250 | 0.7722 | 0.7722 | 0.748 | 268 | 0.0 |
| NB | sub_tiempos_general_recepcion_tiempos_pago | 159 | 0.5923 | 0.5923 | 0.6192 | 128 | 0.0 |
| NB | sub_tiempos_general_tiempos_atencion | 21 | 0.32 | 0.32 | 0.2667 | 4 | 0.0 |
| NB | cat_monto_calculo_pago | 53 | 0.557 | 0.557 | 0.5495 | 26 | 0.0 |
| NB | cat_periodicidad_fraccionamiento_pago | 37 | 0.5357 | 0.5357 | 0.6 | 19 | 0.0 |
| NB | cat_informacion_comunicacion | 130 | 0.6772 | 0.6772 | 0.6622 | 124 | 0.0 |
| NB | sub_informacion_comunicacion_avisos_estado | 52 | 0.3333 | 0.3333 | 0.3761 | 20 | 0.0 |
| NB | sub_informacion_comunicacion_requisitos | 21 | 0.6875 | 0.6875 | 0.6316 | 11 | 0.0 |
| NB | sub_informacion_comunicacion_detalle_pago | 38 | 0.4074 | 0.4074 | 0.5161 | 16 | 0.0 |
| NB | cat_gestion_tramites_documentos | 51 | 0.4938 | 0.4938 | 0.5905 | 30 | 0.0 |
| NB | cat_calidad_de_atencion | 111 | 0.7854 | 0.7854 | 0.7788 | 108 | 0.0 |
| NB | sub_calidad_de_atencion_amabilidad_trato | 34 | 0.5424 | 0.5424 | 0.6133 | 25 | 0.0 |
| NB | sub_calidad_de_atencion_consultas_resolucion | 42 | 0.3448 | 0.3448 | 0.4179 | 16 | 0.0 |
| NB | sub_calidad_de_atencion_medica_reposo | 29 | 0.5238 | 0.5238 | 0.5417 | 13 | 0.0 |
| NB | cat_canales_digitales | 23 | 0.2667 | 0.2667 | 0.303 | 7 | 0.0 |
| NB | cat_medio_pago_cuenta_destino | 33 | 0.5333 | 0.5333 | 0.6792 | 12 | 0.0 |
| NB | cat_valoracion_general_servicio | 35 | 0.5417 | 0.5417 | 0.6897 | 13 | 0.0 |

## Etiquetas que mejoran, empeoran o se mantienen (|Δ| > 0,005)
| resultado | RL | SVM | NB |
|---|---|---|---|
| mejoran | 13 | 0 | 0 |
| empeoran | 3 | 0 | 0 |
| se mantienen | 1 | 17 | 17 |
