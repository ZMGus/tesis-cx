# Ficha P2_RL_R2_v01

- Fase: P2
- Modelo: rl_R2
- Descripción: Regresión logística R2: {'ponderar': True, 'interaccion': False}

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
 "entrada": "Comentario original (sin transformar) + etiqueta del aspecto (one-hot)",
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
  "interaccion_padre": 0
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
  "rep__interaccion": false,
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
  "rl__class_weight": {
   "0": 1.0781977511987038,
   "1": 3.189186274100196,
   "2": 1.0
  },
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
 "pesos_clase_final": {
  "negativa": 1.078198,
  "neutra": 3.189186,
  "positiva": 1.0
 },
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
  95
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
   "macro_f1": 0.5744,
   "weighted_f1": 0.8024,
   "accuracy": 0.8198,
   "por_clase": {
    "negativa": {
     "precision": 0.7892,
     "recall": 0.8886,
     "f1": 0.836,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1765,
     "recall": 0.0218,
     "f1": 0.0388,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8581,
     "recall": 0.8391,
     "f1": 0.8485,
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
      2138,
      6,
      262
     ],
     [
      143,
      6,
      126
     ],
     [
      428,
      22,
      2347
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2709,
    "neutra": 34,
    "positiva": 2735
   }
  },
  "1.0": {
   "macro_f1": 0.5944,
   "weighted_f1": 0.8215,
   "accuracy": 0.8373,
   "por_clase": {
    "negativa": {
     "precision": 0.8138,
     "recall": 0.9044,
     "f1": 0.8567,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1786,
     "recall": 0.0364,
     "f1": 0.0604,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8737,
     "recall": 0.8584,
     "f1": 0.866,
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
      2176,
      11,
      219
     ],
     [
      137,
      10,
      128
     ],
     [
      361,
      35,
      2401
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2674,
    "neutra": 56,
    "positiva": 2748
   }
  },
  "4.0": {
   "macro_f1": 0.5971,
   "weighted_f1": 0.8237,
   "accuracy": 0.8388,
   "por_clase": {
    "negativa": {
     "precision": 0.8218,
     "recall": 0.9007,
     "f1": 0.8594,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1642,
     "recall": 0.04,
     "f1": 0.0643,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8713,
     "recall": 0.8641,
     "f1": 0.8677,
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
      2167,
      13,
      226
     ],
     [
      133,
      11,
      131
     ],
     [
      337,
      43,
      2417
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2637,
    "neutra": 67,
    "positiva": 2774
   }
  },
  "16.0": {
   "macro_f1": 0.6029,
   "weighted_f1": 0.8184,
   "accuracy": 0.8275,
   "por_clase": {
    "negativa": {
     "precision": 0.8246,
     "recall": 0.8932,
     "f1": 0.8575,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1379,
     "recall": 0.0727,
     "f1": 0.0952,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8669,
     "recall": 0.8452,
     "f1": 0.8559,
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
      2149,
      19,
      238
     ],
     [
      130,
      20,
      125
     ],
     [
      327,
      106,
      2364
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2606,
    "neutra": 145,
    "positiva": 2727
   }
  }
 },
 "cv_por_fold": [
  {
   "C": 0.25,
   "fold": 0,
   "macro_f1": 0.5715,
   "f1_neutra": 0.0583,
   "pesos": [
    1.0633,
    3.0861,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 36,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 0.25,
   "fold": 1,
   "macro_f1": 0.574,
   "f1_neutra": 0.0227,
   "pesos": [
    1.0897,
    3.1485,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 39,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 0.25,
   "fold": 2,
   "macro_f1": 0.5778,
   "f1_neutra": 0.0339,
   "pesos": [
    1.0812,
    3.3483,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 37,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 0,
   "macro_f1": 0.6097,
   "f1_neutra": 0.1239,
   "pesos": [
    1.0633,
    3.0861,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 48,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 1,
   "macro_f1": 0.5863,
   "f1_neutra": 0.0217,
   "pesos": [
    1.0897,
    3.1485,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 50,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 2,
   "macro_f1": 0.5862,
   "f1_neutra": 0.0317,
   "pesos": [
    1.0812,
    3.3483,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 49,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 0,
   "macro_f1": 0.6113,
   "f1_neutra": 0.1228,
   "pesos": [
    1.0633,
    3.0861,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 67,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 1,
   "macro_f1": 0.5915,
   "f1_neutra": 0.04,
   "pesos": [
    1.0897,
    3.1485,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 65,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 2,
   "macro_f1": 0.5893,
   "f1_neutra": 0.0312,
   "pesos": [
    1.0812,
    3.3483,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 76,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 0,
   "macro_f1": 0.6095,
   "f1_neutra": 0.1217,
   "pesos": [
    1.0633,
    3.0861,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 91,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 1,
   "macro_f1": 0.5886,
   "f1_neutra": 0.0374,
   "pesos": [
    1.0897,
    3.1485,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 93,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 2,
   "macro_f1": 0.6055,
   "f1_neutra": 0.1111,
   "pesos": [
    1.0812,
    3.3483,
    1.0
   ],
   "avisos_convergencia": 0,
   "n_iter": 86,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  }
 ],
 "validation": {
  "macro_f1": 0.5796,
  "weighted_f1": 0.8191,
  "accuracy": 0.8293,
  "por_clase": {
   "negativa": {
    "precision": 0.8127,
    "recall": 0.8958,
    "f1": 0.8522,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.0476,
    "recall": 0.0204,
    "f1": 0.0286,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.8759,
    "recall": 0.8406,
    "f1": 0.8579,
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
     447,
     5,
     47
    ],
    [
     27,
     1,
     21
    ],
    [
     76,
     15,
     480
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 550,
   "neutra": 21,
   "positiva": 548
  }
 },
 "tiempo_entrenamiento_s": 0.87,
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

