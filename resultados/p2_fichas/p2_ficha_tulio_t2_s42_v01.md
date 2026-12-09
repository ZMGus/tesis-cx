# Ficha P2_TULIO_T2_s42_v01

- Fase: P2
- Modelo: tulio_T2_s42
- Descripción: Tulio BERT T2, semilla 42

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
 "commit_p1": "a59ad4c"
}
```

## preprocesamiento

```json
{
 "entrada": "par (aspecto, comentario) con el tokenizador oficial: [CLS] aspecto [SEP] comentario [SEP]",
 "aspecto": "'Nombre padre > Nombre sub' o nombre de la categoría (manifiesto P1)",
 "max_len": 80,
 "truncamiento": "only_second (solo el comentario)",
 "truncados": {
  "train": 0.0491,
  "val": 0.0554
 },
 "tokenizador": {
  "clase": "BertTokenizerFast",
  "vocabulario": 31002,
  "minusculas": false,
  "revision": "f3d2aba7f1bd3b3c36db5b5e61166954b39603b9"
 },
 "excluidos": [
  "pregunta",
  "rama",
  "nota",
  "BaseOrigen",
  "estados administrativos",
  "otras polaridades"
 ],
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
 "modelo_base": "dccuchile/tulio-chilean-spanish-bert",
 "revision": "f3d2aba7f1bd3b3c36db5b5e61166954b39603b9",
 "inicio": "checkpoint preentrenado original (no el modelo temático)",
 "cabeza": "lineal 768→3 (BertForSequenceClassification), inicialización aleatoria con la semilla",
 "config_hf": {
  "num_labels": 3,
  "hidden_size": 768,
  "num_hidden_layers": 12,
  "hidden_dropout_prob": 0.1,
  "attention_probs_dropout_prob": 0.1,
  "classifier_dropout": null,
  "vocab_size": 31002
 },
 "epocas": 6,
 "learning_rate": 3e-05,
 "batch_fisico": 4,
 "acumulacion_gradiente": 4,
 "batch_efectivo": 16,
 "weight_decay": 0.01,
 "sin_decaimiento": [
  "bias",
  "LayerNorm.weight"
 ],
 "proporcion_warmup": 0.1,
 "max_grad_norm": 1.0,
 "batch_inferencia": 32,
 "optimizador": "AdamW",
 "planificador": "lineal con warmup (get_linear_schedule_with_warmup)",
 "precision": "bf16 autocast",
 "early_stopping": false,
 "seleccion_epoca": "ninguna (época final)",
 "truncamiento": "only_second",
 "max_len_regla": "percentil 95 de la longitud del par en train, tope 128",
 "checkpoints_intermedios": false,
 "adamw": {
  "betas": [
   0.9,
   0.999
  ],
  "eps": 1e-08,
  "amsgrad": false
 },
 "semilla": 42,
 "perdida": "CrossEntropyLoss con pesos {'negativa': 1.078198, 'neutra': 3.189186, 'positiva': 1.0}",
 "pasos_optimizador": 2058,
 "pasos_warmup": 205,
 "regla_familia": "mayor Macro-F1 en validation (época final); diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (T1 < T2)"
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
  "consultada": true,
  "cuda": true,
  "dispositivo": "NVIDIA GeForce RTX 4060 Ti",
  "bf16": true
 },
 "semillas": {
  "oficial": 42,
  "estabilidad": [
   7,
   123
  ]
 },
 "git_commit": "a59ad4c8cf76fb4d8e87acd19e0b377763ced3b3",
 "git_cambios_sin_commit": true,
 "fecha": "2026-10-29T17:06:13"
}
```

## resultados

```json
{
 "validation": {
  "macro_f1": 0.6903,
  "weighted_f1": 0.8914,
  "accuracy": 0.8972,
  "por_clase": {
   "negativa": {
    "precision": 0.9014,
    "recall": 0.9339,
    "f1": 0.9173,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.3,
    "recall": 0.1837,
    "f1": 0.2278,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.9248,
    "recall": 0.9264,
    "f1": 0.9256,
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
     466,
     8,
     25
    ],
    [
     22,
     9,
     18
    ],
    [
     29,
     13,
     529
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 517,
   "neutra": 30,
   "positiva": 572
  }
 },
 "historial_por_epoca": [
  {
   "epoca": 1,
   "lr_fin_epoca": 2.7766e-05,
   "train_perdida": 0.6021,
   "val_ce": 0.4584,
   "val_macro_f1": 0.5993,
   "val_f1_neutra": 0.0
  },
  {
   "epoca": 2,
   "lr_fin_epoca": 2.2213e-05,
   "train_perdida": 0.3763,
   "val_ce": 0.3718,
   "val_macro_f1": 0.6838,
   "val_f1_neutra": 0.2093
  },
  {
   "epoca": 3,
   "lr_fin_epoca": 1.6659e-05,
   "train_perdida": 0.2711,
   "val_ce": 0.4362,
   "val_macro_f1": 0.6938,
   "val_f1_neutra": 0.2391
  },
  {
   "epoca": 4,
   "lr_fin_epoca": 1.1106e-05,
   "train_perdida": 0.1984,
   "val_ce": 0.4797,
   "val_macro_f1": 0.6622,
   "val_f1_neutra": 0.1379
  },
  {
   "epoca": 5,
   "lr_fin_epoca": 5.5532e-06,
   "train_perdida": 0.1294,
   "val_ce": 0.6117,
   "val_macro_f1": 0.6866,
   "val_f1_neutra": 0.2385
  },
  {
   "epoca": 6,
   "lr_fin_epoca": 0.0,
   "train_perdida": 0.0962,
   "val_ce": 0.6032,
   "val_macro_f1": 0.6903,
   "val_f1_neutra": 0.2278
  }
 ],
 "tiempo_entrenamiento_s": 431.9,
 "vram_pico_gib": 2.07,
 "huella_pesos": "d335b315ab861b8517265f8a4dc97c038d7ebe910f85dd2bebbfed469abf8dc9",
 "artefacto": "p2_tulio_polaridad_T2_s42_v01",
 "sha256_artefacto": {
  "config.json": "6003fec7bbbc03faa7c94d81d6ffd5f201c24002f4043fff53e53886d4dd1fd0",
  "model.safetensors": "ee4906f86ddcff4e0bb33f8d0cb7b6696e940be66c5913419f12f86a56ddf9fc",
  "special_tokens_map.json": "5aa43c2f985a25296d5a5ce621c2f77376ca8091a47993c492fd5460b895b140",
  "tokenizer.json": "0a75e70d2d695f9492744b62cd62af1146bac4f235fdd5a92d6bbd74e2328932",
  "tokenizer_config.json": "da90051f8523f328d02115345df697e4e56a2c23e9e25124d204d7fc705af4a3",
  "vocab.txt": "b8f1c939e21273bd19cd885d0b6d7eb11244240ef81f62e30dcf84b4c970ce36"
 },
 "seleccionada_familia": false,
 "uso": "oficial (semilla 42)",
 "advertencia": "validation usado para decidir; no es evaluación independiente"
}
```

