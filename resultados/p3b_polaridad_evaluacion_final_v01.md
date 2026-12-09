# P3B — Evaluación final de polaridad (v01)

Partición `test`: 1131 pares comentario–aspecto de referencia (506 comentarios, 489 grupos E2). Protocolo congelado en el commit `5ddf5a7ee702` (manifiesto `f12cb5499a4171e2…`). Evaluación única; argmax; sin cambios tras observar los resultados.

| modelo | Macro-F1 [IC95] | Weighted-F1 | Accuracy | F1 neg | F1 neu | F1 pos | P neu | R neu |
|---|---|---|---|---|---|---|---|---|
| RL R1 | 0.579 [0.5594, 0.5964] | 0.8216 | 0.8435 | 0.8688 | 0.0 | 0.8681 | 0.0 | 0.0 |
| Tulio T1 | 0.7291 [0.6761, 0.7811] | 0.9077 | 0.9142 | 0.9416 | 0.303 | 0.9428 | 0.3947 | 0.2459 |

Matrices de confusión (filas = real negativa/neutra/positiva; columnas = predicción):

- RL R1: [[467, 2, 56], [27, 0, 34], [56, 2, 487]]
- Tulio T1: [[492, 17, 16], [16, 15, 30], [12, 6, 527]]

Neutra: {"RL R1": {"neutras_reales": 61, "correctas": 0, "como_negativa": 27, "como_positiva": 34, "falsos_positivos": 4, "fp_desde_negativa": 2, "fp_desde_positiva": 2, "precision": 0.0, "recall": 0.0, "f1": 0.0}, "Tulio T1": {"neutras_reales": 61, "correctas": 15, "como_negativa": 16, "como_positiva": 30, "falsos_positivos": 23, "fp_desde_negativa": 17, "fp_desde_positiva": 6, "precision": 0.3947, "recall": 0.2459, "f1": 0.303}}

Bootstrap agrupado emparejado (2 000 réplicas, semilla 2029, grupo E2): {"macro_f1": {"delta_observado_tulio_menos_rl": 0.1501, "ic95": [0.0967, 0.2032], "p_delta_positivo": 1.0, "conclusion": "favorable a Tulio T1"}, "f1_neutra": {"delta_observado_tulio_menos_rl": 0.303, "ic95": [0.1555, 0.4486], "p_delta_positivo": 1.0, "conclusion": "favorable a Tulio T1"}}. Réplicas sin ejemplos por clase: {'negativa': 0, 'neutra': 0, 'positiva': 0}.

Los IC miden la incertidumbre de muestreo de estos dos artefactos; no incluyen la variabilidad entre semillas (P2). Un IC que incluye 0 es no concluyente.
