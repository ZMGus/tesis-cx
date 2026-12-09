# Fase 5A — Optimización del fine-tuning de Tulio BERT ponderado (v01)

Tulio `f3d2aba7f1bd`, `max_len` 56, semilla 42; parámetros heredados de la Fase 2A salvo épocas y learning rate. 3 folds de la Fase 1B (SHA-256 `3b969af66de3edd9…`); `pos_weight` por fold; umbral 0,5 con jerarquía. Base reutilizada de la Fase 4 (OOF verificado); 12 entrenamientos nuevos. Reglas SHA-256 `cc93a1714de293ea…`. Test no utilizado.

**Selección (solo OOF): E4** {'epocas': 6, 'learning_rate': 3e-05} — congelada con SHA-256 `3f190044227f8025…` antes de cargar validation.

## Trayectoria del learning rate
| config | épocas | lr | pasos fold 0/1/2 | pasos todo train | warmup (fold 0) | lr máximo | lr fin época 4 | lr fin época 4 / máx. | lr final |
|---|---|---|---|---|---|---|---|---|---|
| Base | 4 | 2e-05 | 436/436/444 | 660 | 43 | 2.00e-05 | 0.00e+00 | 0.0 | 0.0 |
| E1 | 6 | 2e-05 | 654/654/666 | 990 | 65 | 2.00e-05 | 7.40e-06 | 0.37 | 0.0 |
| E2 | 8 | 2e-05 | 872/872/888 | 1320 | 87 | 2.00e-05 | 1.11e-05 | 0.555 | 0.0 |
| E3 | 6 | 1e-05 | 654/654/666 | 990 | 65 | 1.00e-05 | 3.70e-06 | 0.37 | 0.0 |
| E4 | 6 | 3e-05 | 654/654/666 | 990 | 65 | 3.00e-05 | 1.11e-05 | 0.37 | 0.0 |

## Métricas OOF (época final)
| config | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match | ap_macro | Δ micro_f1 | Δ macro_f1 | Δ hamming_loss | Δ ap_macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Base | 0.779 | 0.7235 | 0.7313 | 0.8334 | 0.6722 | 0.7909 | 0.0581 | 0.48 | 0.7912 | 0.0 | 0.0 | 0.0 | 0.0 |
| E1 | 0.8136 | 0.7625 | 0.7843 | 0.8452 | 0.7331 | 0.7996 | 0.0476 | 0.5714 | 0.826 | 0.0346 | 0.039 | -0.0105 | 0.0348 |
| E2 | 0.8316 | 0.7831 | 0.8137 | 0.8503 | 0.7655 | 0.8056 | 0.0423 | 0.6137 | 0.8403 | 0.0526 | 0.0596 | -0.0158 | 0.0491 |
| E3 | 0.7557 | 0.6959 | 0.7038 | 0.8158 | 0.646 | 0.762 | 0.0648 | 0.4312 | 0.7668 | -0.0233 | -0.0276 | 0.0067 | -0.0244 |
| E4 | 0.8341 | 0.786 | 0.8131 | 0.8562 | 0.7651 | 0.8119 | 0.0418 | 0.6232 | 0.8472 | 0.0551 | 0.0625 | -0.0163 | 0.056 |

## Macro-F1 OOF por fold
| config | 0 | 1 | 2 | folds que mejoran a la Base |
|---|---|---|---|---|
| Base | 0.7169 | 0.7355 | 0.7182 | 0 |
| E1 | 0.7623 | 0.7686 | 0.7567 | 3 |
| E2 | 0.7729 | 0.7951 | 0.7819 | 3 |
| E3 | 0.6938 | 0.7076 | 0.6853 | 0 |
| E4 | 0.7763 | 0.7957 | 0.7863 | 3 |

## Evaluación de las reglas
| config | Δ macro_f1 | Δ micro_f1 | Δ hamming_loss | folds con mejora | mejora_macro | micro | hamming | folds | candidata |
|---|---|---|---|---|---|---|---|---|---|
| E1 | 0.039 | 0.0346 | -0.0105 | 3 | True | True | True | True | True |
| E2 | 0.0596 | 0.0526 | -0.0158 | 3 | True | True | True | True | True |
| E3 | -0.0276 | -0.0233 | 0.0067 | 0 | False | False | False | False | False |
| E4 | 0.0625 | 0.0551 | -0.0163 | 3 | True | True | True | True | True |

## Historial por época (OOF agregado)
| config | epoca | lr_fin_epoca_fold0 | train_perdida_ponderada | oof_perdida_ponderada | oof_bce | oof_epoca | oof_micro_f1 | oof_macro_f1 | oof_micro_precision | oof_micro_recall | oof_macro_precision | oof_macro_recall | oof_hamming_loss | oof_exact_match | oof_ap_macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 1 | 1.8506e-05 | 0.6326 | 0.4704 | 0.3375 | 1.0 | 0.6063 | 0.5037 | 0.5928 | 0.6204 | 0.6003 | 0.4865 | 0.0989 | 0.2217 | 0.5635 |
| E1 | 2 | 1.4805e-05 | 0.4118 | 0.3525 | 0.2596 | 2.0 | 0.7345 | 0.6715 | 0.6696 | 0.8133 | 0.6144 | 0.7499 | 0.0722 | 0.4046 | 0.7391 |
| E1 | 3 | 1.1104e-05 | 0.3093 | 0.3004 | 0.2109 | 3.0 | 0.7792 | 0.7215 | 0.7515 | 0.8091 | 0.6884 | 0.7652 | 0.0563 | 0.4876 | 0.7849 |
| E1 | 4 | 7.4024e-06 | 0.25 | 0.2709 | 0.1934 | 4.0 | 0.7923 | 0.74 | 0.7461 | 0.8447 | 0.6877 | 0.8113 | 0.0544 | 0.5219 | 0.8103 |
| E1 | 5 | 3.7012e-06 | 0.2152 | 0.2576 | 0.1775 | 5.0 | 0.8085 | 0.7562 | 0.7767 | 0.843 | 0.7225 | 0.7991 | 0.049 | 0.5543 | 0.8247 |
| E1 | 6 | 0.0 | 0.1974 | 0.2527 | 0.1735 | 6.0 | 0.8136 | 0.7625 | 0.7843 | 0.8452 | 0.7331 | 0.7996 | 0.0476 | 0.5714 | 0.826 |
| E2 | 1 | 1.9439e-05 | 0.6491 | 0.4893 | 0.3503 | 1.0 | 0.5924 | 0.4615 | 0.5904 | 0.5945 | 0.614 | 0.4287 | 0.1004 | 0.2168 | 0.5337 |
| E2 | 2 | 1.6662e-05 | 0.4217 | 0.3543 | 0.2615 | 2.0 | 0.7307 | 0.6672 | 0.6639 | 0.8124 | 0.6109 | 0.7471 | 0.0735 | 0.4004 | 0.7377 |
| E2 | 3 | 1.3885e-05 | 0.3095 | 0.2963 | 0.2079 | 3.0 | 0.7796 | 0.722 | 0.7531 | 0.8082 | 0.6873 | 0.7688 | 0.0561 | 0.493 | 0.7885 |
| E2 | 4 | 1.1108e-05 | 0.2418 | 0.263 | 0.1848 | 4.0 | 0.798 | 0.7466 | 0.7586 | 0.8416 | 0.7012 | 0.808 | 0.0523 | 0.5371 | 0.8156 |
| E2 | 5 | 8.3312e-06 | 0.1992 | 0.2476 | 0.1649 | 5.0 | 0.8164 | 0.7658 | 0.793 | 0.8412 | 0.7473 | 0.7896 | 0.0465 | 0.5836 | 0.8309 |
| E2 | 6 | 5.5541e-06 | 0.1715 | 0.2338 | 0.1564 | 6.0 | 0.8262 | 0.7774 | 0.8004 | 0.8536 | 0.7523 | 0.8073 | 0.0441 | 0.6057 | 0.8343 |
| E2 | 7 | 2.7771e-06 | 0.1534 | 0.2282 | 0.1504 | 7.0 | 0.8293 | 0.7808 | 0.8061 | 0.8538 | 0.7599 | 0.8071 | 0.0432 | 0.6141 | 0.839 |
| E2 | 8 | 0.0 | 0.1441 | 0.2268 | 0.148 | 8.0 | 0.8316 | 0.7831 | 0.8137 | 0.8503 | 0.7655 | 0.8056 | 0.0423 | 0.6137 | 0.8403 |
| E3 | 1 | 9.253e-06 | 0.6752 | 0.555 | 0.3866 | 1.0 | 0.4832 | 0.1877 | 0.5617 | 0.424 | 0.5155 | 0.1685 | 0.1114 | 0.189 | 0.4386 |
| E3 | 2 | 7.4024e-06 | 0.5028 | 0.4379 | 0.3281 | 2.0 | 0.6463 | 0.593 | 0.5693 | 0.7472 | 0.5476 | 0.6619 | 0.1004 | 0.2427 | 0.6396 |
| E3 | 3 | 5.5518e-06 | 0.4147 | 0.3834 | 0.2808 | 3.0 | 0.7121 | 0.6578 | 0.6645 | 0.7671 | 0.6222 | 0.7057 | 0.0761 | 0.3528 | 0.7049 |
| E3 | 4 | 3.7012e-06 | 0.362 | 0.3532 | 0.2588 | 4.0 | 0.7356 | 0.6764 | 0.6872 | 0.7912 | 0.6319 | 0.7381 | 0.0698 | 0.3954 | 0.7419 |
| E3 | 5 | 1.8506e-06 | 0.3306 | 0.3368 | 0.2472 | 5.0 | 0.7515 | 0.6919 | 0.6991 | 0.8124 | 0.6413 | 0.7587 | 0.066 | 0.4179 | 0.7589 |
| E3 | 6 | 0.0 | 0.3148 | 0.3314 | 0.2423 | 6.0 | 0.7557 | 0.6959 | 0.7038 | 0.8158 | 0.646 | 0.762 | 0.0648 | 0.4312 | 0.7668 |
| E4 | 1 | 2.7759e-05 | 0.6037 | 0.4237 | 0.3057 | 1.0 | 0.6464 | 0.5906 | 0.6067 | 0.6915 | 0.6016 | 0.6137 | 0.0929 | 0.2651 | 0.6261 |
| E4 | 2 | 2.2207e-05 | 0.3596 | 0.3103 | 0.2265 | 2.0 | 0.753 | 0.6952 | 0.6869 | 0.8332 | 0.6324 | 0.7853 | 0.0671 | 0.4465 | 0.7714 |
| E4 | 3 | 1.6655e-05 | 0.253 | 0.2613 | 0.1796 | 3.0 | 0.8039 | 0.7552 | 0.7748 | 0.8352 | 0.721 | 0.8002 | 0.05 | 0.5512 | 0.8159 |
| E4 | 4 | 1.1104e-05 | 0.1918 | 0.2348 | 0.1629 | 4.0 | 0.8176 | 0.7674 | 0.7752 | 0.8649 | 0.7205 | 0.8287 | 0.0474 | 0.5821 | 0.8323 |
| E4 | 5 | 5.5518e-06 | 0.1571 | 0.2252 | 0.1466 | 5.0 | 0.8319 | 0.7826 | 0.813 | 0.8516 | 0.7644 | 0.8062 | 0.0423 | 0.6221 | 0.8457 |
| E4 | 6 | 0.0 | 0.1393 | 0.2204 | 0.1439 | 6.0 | 0.8341 | 0.786 | 0.8131 | 0.8562 | 0.7651 | 0.8119 | 0.0418 | 0.6232 | 0.8472 |
| Base | 1 | - | 0.6145 | - | - | - | - | - | - | - | - | - | - | - | - |
| Base | 2 | - | 0.4072 | - | - | - | - | - | - | - | - | - | - | - | - |
| Base | 3 | - | 0.32 | - | - | - | - | - | - | - | - | - | - | - | - |
| Base | 4 | - | 0.2798 | - | - | - | 0.779 | 0.7235 | 0.7313 | 0.8334 | 0.6722 | 0.7909 | 0.0581 | 0.48 | 0.7912 |

## Diagnóstico de convergencia y sobreajuste
| config | época Macro-F1 máx. | Macro-F1 máx. | Macro-F1 final | caída desde máx. | época BCE OOF mín. | BCE OOF final − mín. | subidas consecutivas BCE | brecha BCE OOF − train | señal de sobreajuste |
|---|---|---|---|---|---|---|---|---|---|
| E1 | 6 | 0.7625 | 0.7625 | 0.0 | 6 | 0.0 | 0 | 0.0553 | False |
| E2 | 8 | 0.7831 | 0.7831 | 0.0 | 8 | 0.0 | 0 | 0.0827 | False |
| E3 | 6 | 0.6959 | 0.6959 | 0.0 | 6 | 0.0 | 0 | 0.0166 | False |
| E4 | 6 | 0.786 | 0.786 | 0.0 | 6 | 0.0 | 0 | 0.0811 | False |

## F1 OOF por etiqueta
| etiqueta | soporte | Base | E1 | E2 | E3 | E4 |
|---|---|---|---|---|---|---|
| cat_tiempos_general | 1409 | 0.8739 | 0.8949 | 0.9107 | 0.8543 | 0.9152 |
| sub_tiempos_general_recepcion_tiempos_pago | 773 | 0.8007 | 0.8341 | 0.8562 | 0.7725 | 0.855 |
| sub_tiempos_general_tiempos_atencion | 97 | 0.5263 | 0.5469 | 0.5652 | 0.4462 | 0.5431 |
| cat_monto_calculo_pago | 246 | 0.6215 | 0.7175 | 0.7484 | 0.6057 | 0.7679 |
| cat_periodicidad_fraccionamiento_pago | 170 | 0.7273 | 0.7989 | 0.8239 | 0.6735 | 0.809 |
| cat_informacion_comunicacion | 606 | 0.8238 | 0.8516 | 0.862 | 0.8147 | 0.8571 |
| sub_informacion_comunicacion_avisos_estado | 245 | 0.6486 | 0.6968 | 0.7161 | 0.6159 | 0.7256 |
| sub_informacion_comunicacion_requisitos | 98 | 0.7155 | 0.7523 | 0.787 | 0.7265 | 0.7778 |
| sub_informacion_comunicacion_detalle_pago | 178 | 0.722 | 0.7822 | 0.813 | 0.7133 | 0.8174 |
| cat_gestion_tramites_documentos | 240 | 0.6695 | 0.6987 | 0.7212 | 0.6441 | 0.7216 |
| cat_calidad_de_atencion | 525 | 0.8658 | 0.8733 | 0.87 | 0.8419 | 0.874 |
| sub_calidad_de_atencion_amabilidad_trato | 156 | 0.6089 | 0.7012 | 0.7597 | 0.584 | 0.7781 |
| sub_calidad_de_atencion_consultas_resolucion | 196 | 0.7173 | 0.7335 | 0.7413 | 0.7028 | 0.7482 |
| sub_calidad_de_atencion_medica_reposo | 133 | 0.7715 | 0.7608 | 0.7568 | 0.7557 | 0.7795 |
| cat_canales_digitales | 105 | 0.7249 | 0.765 | 0.7905 | 0.6723 | 0.7981 |
| cat_medio_pago_cuenta_destino | 154 | 0.7961 | 0.8066 | 0.8239 | 0.7557 | 0.8289 |
| cat_valoracion_general_servicio | 148 | 0.686 | 0.7485 | 0.766 | 0.6507 | 0.7654 |

## Validation
| variante | micro_f1 | macro_f1 | micro_precision | micro_recall | macro_precision | macro_recall | hamming_loss | exact_match | ap_macro |
|---|---|---|---|---|---|---|---|---|---|
| Tulio ponderado 0,5 (2A) | 0.7902 | 0.7441 | 0.741 | 0.8463 | 0.6936 | 0.8111 | 0.058 | 0.4824 | 0.8252 |
| Tulio ponderado + umbrales F4 (ref.) | 0.7927 | 0.75 | 0.7732 | 0.8132 | 0.7333 | 0.7732 | 0.0549 | 0.5098 | 0.8252 |
| Tulio E4 0,5 (5A) | 0.8468 | 0.8174 | 0.8276 | 0.8668 | 0.7992 | 0.8401 | 0.0405 | 0.6353 | 0.8686 |

## F1 por etiqueta en validation
| etiqueta | Tulio ponderado 0,5 (2A) | Tulio ponderado + umbrales F4 (ref.) | Tulio E4 0,5 (5A) |
|---|---|---|---|
| cat_tiempos_general | 0.8755 | 0.873 | 0.9105 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.8443 | 0.8447 | 0.8902 |
| sub_tiempos_general_tiempos_atencion | 0.5 | 0.52 | 0.6047 |
| cat_monto_calculo_pago | 0.7818 | 0.7358 | 0.8704 |
| cat_periodicidad_fraccionamiento_pago | 0.7595 | 0.7945 | 0.8831 |
| cat_informacion_comunicacion | 0.8 | 0.803 | 0.8321 |
| sub_informacion_comunicacion_avisos_estado | 0.6466 | 0.6406 | 0.6777 |
| sub_informacion_comunicacion_requisitos | 0.72 | 0.7442 | 0.8936 |
| sub_informacion_comunicacion_detalle_pago | 0.6897 | 0.7273 | 0.7692 |
| cat_gestion_tramites_documentos | 0.6726 | 0.6852 | 0.7523 |
| cat_calidad_de_atencion | 0.88 | 0.8716 | 0.8879 |
| sub_calidad_de_atencion_amabilidad_trato | 0.6897 | 0.7179 | 0.8169 |
| sub_calidad_de_atencion_consultas_resolucion | 0.6744 | 0.6585 | 0.7 |
| sub_calidad_de_atencion_medica_reposo | 0.8 | 0.7719 | 0.807 |
| cat_canales_digitales | 0.76 | 0.7826 | 0.8085 |
| cat_medio_pago_cuenta_destino | 0.8615 | 0.875 | 0.9552 |
| cat_valoracion_general_servicio | 0.6944 | 0.7042 | 0.8358 |
