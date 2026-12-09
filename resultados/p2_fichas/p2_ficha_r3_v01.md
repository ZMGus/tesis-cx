# Ficha P2_RL_R3_v01

- Fase: P2
- Modelo: rl_R3
- Descripción: Regresión logística R3: {'ponderar': False, 'interaccion': True}

## procedencia_datos

```json
{
 "archivo_pares": "polaridad_pares_p1_v01.csv",
 "sha256_pares": "1dba06078060dc11a46fbdd5c887e91006509d3b8a1302282acefbb39ef93f75",
 "manifiesto_p1": "p1_polaridad_manifiesto_v01.json",
 "sha256_manifiesto_p1": "d3dc3d30ba0c7d553de5fb97e03654ab45c695ed9c23ab92e20c940c5b166f2d",
 "fuente_original": "CX_14167_BASE_COMPLETA_CATEGORIAS_SUBCATEGORIAS_POLARIDADES_v03.csv",
 "sha256_fuente_original": "3fd5737f22588a67d3519700fd8f3da24c7f0df6f346ac2b87be48ddde742f3c",
 "particiones_cargadas": [
  "train",
  "val"
 ],
 "pares_train": 5478,
 "pares_val": 1119,
 "sha256_folds": "c34cdc131fafda99c42cfdb599d81f9880fef17a39f60ed19619a9d5dcdf3111",
 "control_folds": [
  {
   "fold": 0,
   "pares_validacion": 1897,
   "comentarios_validacion": 850,
   "val_negativa": 814,
   "val_neutra": 86,
   "val_positiva": 997,
   "ent_negativa": 1592,
   "ent_neutra": 189,
   "ent_positiva": 1800
  },
  {
   "fold": 1,
   "pares_validacion": 1722,
   "comentarios_validacion": 779,
   "val_negativa": 778,
   "val_neutra": 80,
   "val_positiva": 864,
   "ent_negativa": 1628,
   "ent_neutra": 195,
   "ent_positiva": 1933
  },
  {
   "fold": 2,
   "pares_validacion": 1859,
   "comentarios_validacion": 888,
   "val_negativa": 814,
   "val_neutra": 109,
   "val_positiva": 936,
   "ent_negativa": 1592,
   "ent_neutra": 166,
   "ent_positiva": 1861
  }
 ],
 "commit_p1": "a59ad4c"
}
```

## preprocesamiento

```json
{
 "entrada": "Comentario original (sin transformar) + etiqueta del aspecto (one-hot); + TF-IDF replicado por categoría padre",
 "excluidos": [
  "pregunta",
  "rama",
  "nota",
  "BaseOrigen",
  "estados administrativos",
  "otras polaridades"
 ],
 "ajuste": "TF-IDF y categorías ajustados solo con el conjunto de ajuste (fracción de fold o todo train)",
 "caracteristicas_final": {
  "tfidf": 17692,
  "one_hot_etiqueta": 17,
  "interaccion_padre": 159228
 },
 "codificacion_clases": {
  "0": "negativa",
  "1": "neutra",
  "2": "positiva"
 }
}
```

## parametros_modelo

```json
{
 "pipeline_get_params": {
  "memory": null,
  "transform_input": null,
  "verbose": false,
  "rep__interaccion": true,
  "rep__tfidf_params": {
   "lowercase": true,
   "strip_accents": "unicode",
   "ngram_range": [
    1,
    2
   ],
   "min_df": 2,
   "max_df": 0.95,
   "sublinear_tf": true
  },
  "rl__C": 16.0,
  "rl__class_weight": null,
  "rl__dual": false,
  "rl__fit_intercept": true,
  "rl__intercept_scaling": 1,
  "rl__l1_ratio": null,
  "rl__max_iter": 5000,
  "rl__multi_class": "deprecated",
  "rl__n_jobs": null,
  "rl__penalty": "l2",
  "rl__random_state": 42,
  "rl__solver": "lbfgs",
  "rl__tol": 0.0001,
  "rl__verbose": 0,
  "rl__warm_start": false
 },
 "pesos_clase_final": null,
 "C_elegido_cv": 16.0,
 "reglas": {
  "cv": "StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42); y = clase_id; grupos = grupo_id_e2; solo train",
  "rejilla_C": [
   0.25,
   1.0,
   4.0,
   16.0
  ],
  "seleccion_C": "máximo Macro-F1 OOF; empate < 0,002 → mayor F1 de neutra OOF → menor C",
  "pesos": "clip(sqrt(N_max/N_c), 1, 5) con las etiquetas de la fracción de entrenamiento",
  "seleccion_familia_val": "mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)",
  "ponderacion_R3": "la elegida entre R1 y R2 con la regla anterior"
 },
 "sha256_reglas": "d57c6519aeea25b6ad5e63b9623109a22bfc2132f1ffca7e0af112a5c6c7da15",
 "n_iter_final": [
  65
 ],
 "avisos_convergencia_final": 0
}
```

## entorno

```json
{
 "python": "3.12.15",
 "sistema": "Windows",
 "versiones": {
  "numpy": "2.2.6",
  "pandas": "2.3.3",
  "scikit-learn": "1.7.2",
  "joblib": "1.5.3",
  "torch": "2.13.0+cu126",
  "transformers": "4.57.6",
  "tokenizers": "0.22.2",
  "iterative-stratification": "0.1.9"
 },
 "gpu": {
  "consultada": false
 },
 "semillas": {
  "global": 42,
  "cv": 42
 },
 "git_commit": "a59ad4c8cf76fb4d8e87acd19e0b377763ced3b3",
 "git_cambios_sin_commit": true,
 "fecha": "2026-10-29T17:00:54"
}
```

## resultados

```json
{
 "cv_oof_por_C": {
  "0.25": {
   "macro_f1": 0.5666,
   "weighted_f1": 0.8078,
   "accuracy": 0.829,
   "por_clase": {
    "negativa": {
     "precision": 0.7954,
     "recall": 0.8953,
     "f1": 0.8424,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.0,
     "recall": 0.0,
     "f1": 0.0,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8617,
     "recall": 0.8534,
     "f1": 0.8576,
     "soporte": 2797
    }
   },
   "matriz_confusion": {
    "filas_real_columnas_pred": [
     "negativa",
     "neutra",
     "positiva"
    ],
    "valores": [
     [
      2154,
      0,
      252
     ],
     [
      144,
      0,
      131
     ],
     [
      410,
      0,
      2387
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2708,
    "neutra": 0,
    "positiva": 2770
   }
  },
  "1.0": {
   "macro_f1": 0.5841,
   "weighted_f1": 0.8236,
   "accuracy": 0.8441,
   "por_clase": {
    "negativa": {
     "precision": 0.8146,
     "recall": 0.9094,
     "f1": 0.8594,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.4286,
     "recall": 0.0109,
     "f1": 0.0213,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8736,
     "recall": 0.8699,
     "f1": 0.8717,
     "soporte": 2797
    }
   },
   "matriz_confusion": {
    "filas_real_columnas_pred": [
     "negativa",
     "neutra",
     "positiva"
    ],
    "valores": [
     [
      2188,
      2,
      216
     ],
     [
      136,
      3,
      136
     ],
     [
      362,
      2,
      2433
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2686,
    "neutra": 7,
    "positiva": 2785
   }
  },
  "4.0": {
   "macro_f1": 0.5917,
   "weighted_f1": 0.8261,
   "accuracy": 0.8452,
   "por_clase": {
    "negativa": {
     "precision": 0.8204,
     "recall": 0.9111,
     "f1": 0.8633,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.2857,
     "recall": 0.0218,
     "f1": 0.0405,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8732,
     "recall": 0.8695,
     "f1": 0.8714,
     "soporte": 2797
    }
   },
   "matriz_confusion": {
    "filas_real_columnas_pred": [
     "negativa",
     "neutra",
     "positiva"
    ],
    "valores": [
     [
      2192,
      2,
      212
     ],
     [
      128,
      6,
      141
     ],
     [
      352,
      13,
      2432
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2672,
    "neutra": 21,
    "positiva": 2785
   }
  },
  "16.0": {
   "macro_f1": 0.5962,
   "weighted_f1": 0.8273,
   "accuracy": 0.8456,
   "por_clase": {
    "negativa": {
     "precision": 0.8228,
     "recall": 0.9106,
     "f1": 0.8645,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.2759,
     "recall": 0.0291,
     "f1": 0.0526,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8733,
     "recall": 0.8699,
     "f1": 0.8716,
     "soporte": 2797
    }
   },
   "matriz_confusion": {
    "filas_real_columnas_pred": [
     "negativa",
     "neutra",
     "positiva"
    ],
    "valores": [
     [
      2191,
      4,
      211
     ],
     [
      125,
      8,
      142
     ],
     [
      347,
      17,
      2433
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2663,
    "neutra": 29,
    "positiva": 2786
   }
  }
 },
 "cv_por_fold": [
  {
   "C": 0.25,
   "fold": 0,
   "macro_f1": 0.556,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 31,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 115974
   }
  },
  {
   "C": 0.25,
   "fold": 1,
   "macro_f1": 0.5746,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 33,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 114111
   }
  },
  {
   "C": 0.25,
   "fold": 2,
   "macro_f1": 0.5702,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 31,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 120609
   }
  },
  {
   "C": 1.0,
   "fold": 0,
   "macro_f1": 0.5897,
   "f1_neutra": 0.0645,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 41,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 115974
   }
  },
  {
   "C": 1.0,
   "fold": 1,
   "macro_f1": 0.5841,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 39,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 114111
   }
  },
  {
   "C": 1.0,
   "fold": 2,
   "macro_f1": 0.5795,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 40,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 120609
   }
  },
  {
   "C": 4.0,
   "fold": 0,
   "macro_f1": 0.5999,
   "f1_neutra": 0.0825,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 51,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 115974
   }
  },
  {
   "C": 4.0,
   "fold": 1,
   "macro_f1": 0.5983,
   "f1_neutra": 0.0449,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 51,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 114111
   }
  },
  {
   "C": 4.0,
   "fold": 2,
   "macro_f1": 0.5793,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 45,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 120609
   }
  },
  {
   "C": 16.0,
   "fold": 0,
   "macro_f1": 0.6017,
   "f1_neutra": 0.0816,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 53,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 115974
   }
  },
  {
   "C": 16.0,
   "fold": 1,
   "macro_f1": 0.5956,
   "f1_neutra": 0.043,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 52,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 114111
   }
  },
  {
   "C": 16.0,
   "fold": 2,
   "macro_f1": 0.5924,
   "f1_neutra": 0.0354,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 49,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 120609
   }
  }
 ],
 "validation": {
  "macro_f1": 0.5783,
  "weighted_f1": 0.8301,
  "accuracy": 0.8481,
  "por_clase": {
   "negativa": {
    "precision": 0.8159,
    "recall": 0.9058,
    "f1": 0.8585,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.0,
    "recall": 0.0,
    "f1": 0.0,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.8828,
    "recall": 0.8704,
    "f1": 0.8765,
    "soporte": 571
   }
  },
  "matriz_confusion": {
   "filas_real_columnas_pred": [
    "negativa",
    "neutra",
    "positiva"
   ],
   "valores": [
    [
     452,
     1,
     46
    ],
    [
     29,
     0,
     20
    ],
    [
     73,
     1,
     497
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 554,
   "neutra": 2,
   "positiva": 563
  }
 },
 "tiempo_entrenamiento_s": 3.15,
 "seleccionada_familia": false,
 "criterio_seleccion": "mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)",
 "decisiones_validation": [
  {
   "decision": "ponderación de R3",
   "elegida": "R1",
   "regla": "mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)",
   "usa": "validation"
  },
  {
   "decision": "configuración final de RL",
   "elegida": "R1",
   "regla": "mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)",
   "usa": "validation"
  }
 ],
 "advertencia": "validation usado para decisiones; no es evaluación independiente"
}
```

