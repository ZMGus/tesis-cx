# P2 — Polaridad: líneas base y regresión logística (v01)

Pares de desarrollo: train 5478, validation 1119 (test no cargado). Reglas SHA-256 `d57c6519aeea25b6…`; folds `c34cdc131fafda99…`.

## Validación cruzada agrupada en train (OOF)

| config | C | Macro-F1 OOF | F1 neutra OOF |
|---|---|---|---|
| R1 | 0.25 | 0.5617 | 0.0 |
| R1 | 1.0 | 0.5763 | 0.0 |
| R1 | 4.0 | 0.5834 | 0.0139 |
| R1 | 16.0 | 0.5843 | 0.0197 |
| R2 | 0.25 | 0.5744 | 0.0388 |
| R2 | 1.0 | 0.5944 | 0.0604 |
| R2 | 4.0 | 0.5971 | 0.0643 |
| R2 | 16.0 | 0.6029 | 0.0952 |
| R3 | 0.25 | 0.5666 | 0.0 |
| R3 | 1.0 | 0.5841 | 0.0213 |
| R3 | 4.0 | 0.5917 | 0.0405 |
| R3 | 16.0 | 0.5962 | 0.0526 |

## Validation

| config | C | Macro-F1 | Weighted-F1 | Accuracy | F1 neutra | Recall neutra |
|---|---|---|---|---|---|---|
| B0 | — | 0.2252 | 0.3448 | 0.5103 | 0.0 | 0.0 |
| B1 | — | 0.4403 | 0.6341 | 0.6506 | 0.0 | 0.0 |
| R1 | 16.0 | 0.5838 | 0.8228 | 0.8374 | 0.0345 | 0.0204 |
| R2 | 16.0 | 0.5796 | 0.8191 | 0.8293 | 0.0286 | 0.0204 |
| R3 | 16.0 | 0.5783 | 0.8301 | 0.8481 | 0.0 | 0.0 |

Decisiones con validation: [{'decision': 'ponderación de R3', 'elegida': 'R1', 'regla': 'mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)', 'usa': 'validation'}, {'decision': 'configuración final de RL', 'elegida': 'R1', 'regla': 'mayor Macro-F1 en validation; diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (R1 < R2 < R3)', 'usa': 'validation'}]. **RL seleccionada: R1.**

Las cifras de validation se usaron para decidir y no constituyen evaluación independiente.
