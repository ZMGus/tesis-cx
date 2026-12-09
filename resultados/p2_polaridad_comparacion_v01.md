# P2 — Comparación RL frente a Tulio y selección provisional (v01)

Validation (1 119 pares, 497 grupos E2). Test no cargado. Las métricas de validation se usaron para decidir.

| modelo | Macro-F1 | Weighted-F1 | Accuracy | F1 neutra | Recall neutra |
|---|---|---|---|---|---|
| B0 | 0.2252 | 0.3448 | 0.5103 | 0.0 | 0.0 |
| B1 | 0.4403 | 0.6341 | 0.6506 | 0.0 | 0.0 |
| RL R1 * | 0.5838 | 0.8228 | 0.8374 | 0.0345 | 0.0204 |
| RL R2 | 0.5796 | 0.8191 | 0.8293 | 0.0286 | 0.0204 |
| RL R3 | 0.5783 | 0.8301 | 0.8481 | 0.0 | 0.0 |
| Tulio T1_s42 * | 0.7148 | 0.9013 | 0.9053 | 0.2857 | 0.2449 |
| Tulio T2_s42 | 0.6903 | 0.8914 | 0.8972 | 0.2278 | 0.1837 |
| Tulio T1_s7 | 0.6873 | 0.8963 | 0.8999 | 0.2069 | 0.1837 |
| Tulio T1_s123 | 0.7104 | 0.9012 | 0.9062 | 0.2716 | 0.2245 |

Bootstrap agrupado emparejado (descriptivo, 2000 réplicas): Δ Macro-F1 Tulio − RL = 0.131 IC95 [0.0724, 0.1875]; Δ F1 neutra = 0.2512 IC95 [0.0907, 0.4015].

Regla: Tulio si Δ Macro-F1 ≥ +0,02 y F1 neutra(Tulio) ≥ F1 neutra(RL) − 0,05; en otro caso RL (parsimonia), si supera las líneas base. Resultado: **Tulio T1** (provisional).
