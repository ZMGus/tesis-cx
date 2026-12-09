# P3A — Congelación de la evaluación final de polaridad (v01)

Manifiesto `p3a_polaridad_manifiesto_test_v01.json`, SHA-256 del contenido `f12cb5499a4171e2f0672d0139f804a43a7b15c29fe7beabdfbc6a22b6f82eec`. Commit base `adfbf63`. **Test no cargado.**

## Modelos congelados

- **Tulio T1** (principal): `p2_tulio_polaridad_T1_s42_v01`, `model.safetensors` `46788b6040e2b788…`, max_len 80, semilla 42, CE sin pesos.
- **RL R1** (comparación): `p2_rl_polaridad_r1_v01`, `pipeline.joblib` `5b34acf806b0229a…`, TF-IDF + one-hot, C = 16, sin pesos.

## Reproducción de validation

- RL: 0 celdas distintas (6 decimales); métricas iguales: True.
- Tulio: máx. |Δp| = 5.27e-07; argmax distintos: 0; métricas iguales: True.

## Protocolo

- Principal: Macro-F1 (3 clases). Complementarias: P/R/F1 por clase, Weighted-F1, accuracy, matriz 3×3, distribución de predicciones, métricas por aspecto con soporte suficiente; foco en neutra.
- Comparación Tulio − RL: Δ Macro-F1 y Δ F1 neutra; bootstrap agrupado emparejado (grupo E2), 2 000 réplicas, semilla 2029, IC percentil 95 %; F1 = 0 si una clase falta en una réplica (se informa).
- Un IC que incluye 0 es no concluyente y no implica equivalencia. Los IC no incluyen la variabilidad entre semillas (P2).
- Argmax; sin umbrales, pesos, label smoothing, calibración ni reglas manuales. Modelo oficial: Tulio T1, con independencia del resultado.

## Código congelado

- `src/cx_tesis/polaridad.py` `ae1da1b473a73614…`
- `src/cx_tesis/registro_experimentos.py` `f8e05cf5ba552fff…`
- `src/cx_tesis/modelado.py` `bc2442b23d1c719e…`
- `src/cx_tesis/particiones.py` `25c3b45beb69c9ec…`
- `src/cx_tesis/rutas.py` `bba389edae439086…`

