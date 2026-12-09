# Ficha P2_TULIO_T1_s123_v01

- Fase: P2
- Modelo: tulio_T1_s123
- Descripción: Tulio BERT T1, semilla 123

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
 "semilla": 123,
 "perdida": "CrossEntropyLoss sin pesos",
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
  "macro_f1": 0.7104,
  "weighted_f1": 0.9012,
  "accuracy": 0.9062,
  "por_clase": {
   "negativa": {
    "precision": 0.9225,
    "recall": 0.9299,
    "f1": 0.9261,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.3438,
    "recall": 0.2245,
    "f1": 0.2716,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.9229,
    "recall": 0.944,
    "f1": 0.9333,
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
     464,
     7,
     28
    ],
    [
     21,
     11,
     17
    ],
    [
     18,
     14,
     539
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 503,
   "neutra": 32,
   "positiva": 584
  }
 },
 "historial_por_epoca": [
  {
   "epoca": 1,
   "lr_fin_epoca": 2.7766e-05,
   "train_perdida": 0.5116,
   "val_ce": 0.3715,
   "val_macro_f1": 0.6066,
   "val_f1_neutra": 0.0
  },
  {
   "epoca": 2,
   "lr_fin_epoca": 2.2213e-05,
   "train_perdida": 0.2846,
   "val_ce": 0.3309,
   "val_macro_f1": 0.6477,
   "val_f1_neutra": 0.0923
  },
  {
   "epoca": 3,
   "lr_fin_epoca": 1.6659e-05,
   "train_perdida": 0.1938,
   "val_ce": 0.4141,
   "val_macro_f1": 0.682,
   "val_f1_neutra": 0.2029
  },
  {
   "epoca": 4,
   "lr_fin_epoca": 1.1106e-05,
   "train_perdida": 0.1328,
   "val_ce": 0.5201,
   "val_macro_f1": 0.7209,
   "val_f1_neutra": 0.3099
  },
  {
   "epoca": 5,
   "lr_fin_epoca": 5.5532e-06,
   "train_perdida": 0.0862,
   "val_ce": 0.5709,
   "val_macro_f1": 0.699,
   "val_f1_neutra": 0.2432
  },
  {
   "epoca": 6,
   "lr_fin_epoca": 0.0,
   "train_perdida": 0.0615,
   "val_ce": 0.5795,
   "val_macro_f1": 0.7104,
   "val_f1_neutra": 0.2716
  }
 ],
 "tiempo_entrenamiento_s": 437.2,
 "vram_pico_gib": 2.07,
 "huella_pesos": "d530d0e186f6ea3e8c721695807b0ab103e301f03fd3eec2d90e991001646395",
 "artefacto": null,
 "sha256_artefacto": null,
 "seleccionada_familia": false,
 "uso": "solo estabilidad; modelo descartado",
 "advertencia": "validation usado para decidir; no es evaluación independiente"
}
```

