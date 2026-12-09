# Ficha P2_RL_R1_v01

- Fase: P2
- Modelo: rl_R1
- Descripción: Regresión logística R1: {'ponderar': False, 'interaccion': False}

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
  78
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
   "macro_f1": 0.5617,
   "weighted_f1": 0.8009,
   "accuracy": 0.8218,
   "por_clase": {
    "negativa": {
     "precision": 0.793,
     "recall": 0.8803,
     "f1": 0.8344,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.0,
     "recall": 0.0,
     "f1": 0.0,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8493,
     "recall": 0.8523,
     "f1": 0.8508,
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
      2118,
      0,
      288
     ],
     [
      140,
      0,
      135
     ],
     [
      413,
      0,
      2384
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2671,
    "neutra": 0,
    "positiva": 2807
   }
  },
  "1.0": {
   "macro_f1": 0.5763,
   "weighted_f1": 0.8215,
   "accuracy": 0.843,
   "por_clase": {
    "negativa": {
     "precision": 0.8168,
     "recall": 0.9044,
     "f1": 0.8584,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.0,
     "recall": 0.0,
     "f1": 0.0,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8681,
     "recall": 0.8731,
     "f1": 0.8706,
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
      0,
      230
     ],
     [
      134,
      0,
      141
     ],
     [
      354,
      1,
      2442
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2664,
    "neutra": 1,
    "positiva": 2813
   }
  },
  "4.0": {
   "macro_f1": 0.5834,
   "weighted_f1": 0.8257,
   "accuracy": 0.8461,
   "por_clase": {
    "negativa": {
     "precision": 0.8247,
     "recall": 0.9036,
     "f1": 0.8624,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1667,
     "recall": 0.0073,
     "f1": 0.0139,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8689,
     "recall": 0.8792,
     "f1": 0.874,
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
      2174,
      1,
      231
     ],
     [
      133,
      2,
      140
     ],
     [
      329,
      9,
      2459
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2636,
    "neutra": 12,
    "positiva": 2830
   }
  },
  "16.0": {
   "macro_f1": 0.5843,
   "weighted_f1": 0.8244,
   "accuracy": 0.8434,
   "por_clase": {
    "negativa": {
     "precision": 0.8258,
     "recall": 0.9023,
     "f1": 0.8624,
     "soporte": 2406
    },
    "neutra": {
     "precision": 0.1034,
     "recall": 0.0109,
     "f1": 0.0197,
     "soporte": 275
    },
    "positiva": {
     "precision": 0.8674,
     "recall": 0.8745,
     "f1": 0.8709,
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
      2171,
      3,
      232
     ],
     [
      130,
      3,
      142
     ],
     [
      328,
      23,
      2446
     ]
    ]
   },
   "distribucion_predicciones": {
    "negativa": 2629,
    "neutra": 29,
    "positiva": 2820
   }
  }
 },
 "cv_por_fold": [
  {
   "C": 0.25,
   "fold": 0,
   "macro_f1": 0.5508,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 34,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 0.25,
   "fold": 1,
   "macro_f1": 0.5682,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 33,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 0.25,
   "fold": 2,
   "macro_f1": 0.5669,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 30,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 0,
   "macro_f1": 0.571,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 47,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 1,
   "macro_f1": 0.5807,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 46,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 1.0,
   "fold": 2,
   "macro_f1": 0.5776,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 41,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 0,
   "macro_f1": 0.5803,
   "f1_neutra": 0.0215,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 69,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 1,
   "macro_f1": 0.5897,
   "f1_neutra": 0.0235,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 66,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 4.0,
   "fold": 2,
   "macro_f1": 0.5817,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 58,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 0,
   "macro_f1": 0.5794,
   "f1_neutra": 0.0211,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 74,
   "caracteristicas": {
    "tfidf": 12886,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 1,
   "macro_f1": 0.5945,
   "f1_neutra": 0.0417,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 75,
   "caracteristicas": {
    "tfidf": 12679,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  },
  {
   "C": 16.0,
   "fold": 2,
   "macro_f1": 0.5805,
   "f1_neutra": 0.0,
   "pesos": null,
   "avisos_convergencia": 0,
   "n_iter": 77,
   "caracteristicas": {
    "tfidf": 13401,
    "one_hot_etiqueta": 17,
    "interaccion_padre": 0
   }
  }
 ],
 "validation": {
  "macro_f1": 0.5838,
  "weighted_f1": 0.8228,
  "accuracy": 0.8374,
  "por_clase": {
   "negativa": {
    "precision": 0.8105,
    "recall": 0.8998,
    "f1": 0.8528,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.1111,
    "recall": 0.0204,
    "f1": 0.0345,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.8759,
    "recall": 0.8529,
    "f1": 0.8642,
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
     449,
     2,
     48
    ],
    [
     27,
     1,
     21
    ],
    [
     78,
     6,
     487
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 554,
   "neutra": 9,
   "positiva": 556
  }
 },
 "tiempo_entrenamiento_s": 0.77,
 "seleccionada_familia": true,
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

