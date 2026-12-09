# Fase P1 — Preparación del modelado de polaridad CX (v01)

Fuente `CX_14167_BASE_COMPLETA_CATEGORIAS_SUBCATEGORIAS_POLARIDADES_v03.csv` (SHA-256 `3fd5737f22588a67d3519700fd8f3da24c7f0df6f346ac2b87be48ddde742f3c`). Particiones de E2 reutilizadas (`b826527854390ba6…`). Sin entrenamiento ni inferencia; test solo con conteos descriptivos.

## Validaciones

- 14 167 comentarios, `ResponseID` únicos; contexto idéntico a v08.5; 3649 completos, 10517 pendientes, 1 parcial.
- 7728 etiquetas activas, todas con polaridad; 0 activas sin polaridad; 0 inactivas o pendientes con polaridad; solo ['negativa', 'neutra', 'positiva']; 0 violaciones jerárquicas.
- Corrección temática puntual frente a v08.5: 1 celda (cat_gestion_tramites_documentos: 1→0, partición train, sin polaridad).
- 228 de 2233 comentarios con más de un par tienen polaridades distintas.
- Duplicados: 22 de 85 pares grupo–etiqueta repetidos con polaridad inconsistente (ruido de etiqueta; no es fuga).

## Distribución de clases (pares)

|  | negativa | neutra | positiva | total |
|---|---|---|---|---|
| train | 2406 | 275 | 2797 | 5478 |
| val | 499 | 49 | 571 | 1119 |
| test | 525 | 61 | 545 | 1131 |

## Correspondencia con E2

- 3 649 comentarios completos = 3 649 asignaciones E2 (1:1); por partición {'train': 2625, 'test': 514, 'val': 510}.
- 0 comentarios y 0 grupos de duplicados en más de una partición; cada par hereda la partición de su comentario.
- 129 comentarios sin etiquetas activas no generan pares.

## Riesgos metodológicos

- **Neutra escasa** (5,0 %; 49 en validation): F1 de neutra inestable; Macro-F1 como criterio principal; considerar `class_weight`/pesos de clase en P2 (decisión con validation).
- **Atajo por pregunta de origen:** polaridad casi determinada por la rama (tabla siguiente). Configuración principal sin pregunta; ablación opcional con validation.
- **QID4:** 229 de 587 comentarios con nota 6–7 (contexto no verificable); 465 pares marcados `contexto_verificado=False`.
- **Prior por etiqueta:** algunas etiquetas son casi monopolares; comparar con una línea base trivial (clase mayoritaria por etiqueta) en P2.
- **Misma partición que la tarea temática:** test ya se usó en la Fase 7B temática, pero nunca para polaridad; ningún modelo vio polaridades. No se reutilizan predicciones temáticas como entrada.
- **Ruido de etiqueta** en duplicados y una sola anotación consolidada.

| pregunta_campo | negativa | neutra | positiva |
|---|---|---|---|
| Q2 | 1480 | 37 | 34 |
| Q3 | 341 | 12 | 30 |
| Q4 | 304 | 89 | 2180 |
| QID39 | 314 | 8 | 11 |
| QID4 | 852 | 190 | 320 |
| QID40 | 139 | 49 | 1338 |

## Arquitectura propuesta (P2; sin entrenar)

- **Entrada común:** (comentario, etiqueta objetivo) → {negativa=0, neutra=1, positiva=2}; mismas particiones; selección y ajuste solo con validation; test cerrado.
- **RL + TF-IDF:** TF-IDF del comentario ajustado solo con train + codificación one-hot de la etiqueta; `LogisticRegression` multinomial. Limitación: con concatenación simple, el mismo comentario solo cambia de predicción entre etiquetas por el término de la etiqueta; evaluar en P2 interacciones etiqueta×texto o texto con marcador de etiqueta, con validation.
- **Tulio BERT:** `dccuchile/tulio-chilean-spanish-bert` @ `f3d2aba7f1bd` (en caché local, el mismo de E4/5A), entrada de par de segmentos `[CLS] nombre de la etiqueta [SEP] comentario [SEP]`, cabeza lineal de 3 clases con entropía cruzada; `max_len` a fijar con train en P2.
- **Métricas:** Macro-F1 (principal), weighted-F1, accuracy, P/R/F1 por clase, matriz de confusión, métricas por etiqueta con soporte suficiente; registro completo con `cx_tesis.registro_experimentos`.

## Archivos creados

- `notebooks/19_polaridad_preparacion_p1_v01.ipynb`
- `datos/derivados/polaridad_pares_p1_v01.csv` (fuera de Git; SHA-256 `1dba06078060dc11a46fbdd5c887e91006509d3b8a1302282acefbb39ef93f75`)
- `resultados/p1_polaridad_manifiesto_v01.json`, `resultados/p1_polaridad_plantillas_fichas_v01.json`, `resultados/p1_polaridad_preparacion_v01.md`
- `src/cx_tesis/registro_experimentos.py`, `tests/test_registro_experimentos.py`
