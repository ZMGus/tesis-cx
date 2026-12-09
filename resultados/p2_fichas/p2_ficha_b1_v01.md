# Ficha P2_B1_v01

- Fase: P2
- Modelo: b1
- Descripción: clase mayoritaria por etiqueta en train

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
 "pares_val": 1119
}
```

## preprocesamiento

```json
{
 "entrada": "ninguna (B0) / etiqueta del aspecto (B1)"
}
```

## parametros_modelo

```json
{
 "regla": "clase mayoritaria por etiqueta en train",
 "estimado_con": "train",
 "clase_por_etiqueta": {
  "cat_calidad_de_atencion": "positiva",
  "cat_canales_digitales": "negativa",
  "cat_gestion_tramites_documentos": "negativa",
  "cat_informacion_comunicacion": "negativa",
  "cat_medio_pago_cuenta_destino": "negativa",
  "cat_monto_calculo_pago": "negativa",
  "cat_periodicidad_fraccionamiento_pago": "negativa",
  "cat_tiempos_general": "positiva",
  "cat_valoracion_general_servicio": "positiva",
  "sub_calidad_de_atencion_amabilidad_trato": "positiva",
  "sub_calidad_de_atencion_consultas_resolucion": "positiva",
  "sub_calidad_de_atencion_medica_reposo": "negativa",
  "sub_informacion_comunicacion_avisos_estado": "negativa",
  "sub_informacion_comunicacion_detalle_pago": "negativa",
  "sub_informacion_comunicacion_requisitos": "negativa",
  "sub_tiempos_general_recepcion_tiempos_pago": "positiva",
  "sub_tiempos_general_tiempos_atencion": "positiva"
 }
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
 "validation": {
  "macro_f1": 0.4403,
  "weighted_f1": 0.6341,
  "accuracy": 0.6506,
  "por_clase": {
   "negativa": {
    "precision": 0.6424,
    "recall": 0.6012,
    "f1": 0.6211,
    "soporte": 499
   },
   "neutra": {
    "precision": 0.0,
    "recall": 0.0,
    "f1": 0.0,
    "soporte": 49
   },
   "positiva": {
    "precision": 0.6564,
    "recall": 0.7496,
    "f1": 0.6999,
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
     300,
     0,
     199
    ],
    [
     24,
     0,
     25
    ],
    [
     143,
     0,
     428
    ]
   ]
  },
  "distribucion_predicciones": {
   "negativa": 467,
   "neutra": 0,
   "positiva": 652
  }
 }
}
```

