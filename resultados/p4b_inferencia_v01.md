# P4B — Inferencia integrada sobre la base CX (v01)

Predicciones operativas (no evaluación) de Tulio E4 temático + Tulio T1 de polaridad sobre 14167 comentarios; commit de integración `7e9f3ebf9566`; duración 33.4 s.

- Comentarios con al menos un aspecto: 13557; sin aspectos: 610; pares aspecto–polaridad: 24575 (media 1.735 por comentario).
- Polaridad de los pares: {'negativa': 8112, 'neutra': 994, 'positiva': 15469} ({'negativa': 33.01, 'neutra': 4.04, 'positiva': 62.95} %).
- Controles de calidad: todos superados (10).

## Frecuencia por etiqueta (comentarios con la etiqueta predicha; padre e hijas no se suman)

| código | nivel | comentarios | % | negativa | neutra | positiva |
|---|---|---|---|---|---|---|
| C01 | categoria | 8795 | 62.08 | 1418 | 218 | 7159 |
| C01.1 | subcategoria | 4625 | 32.65 | 1182 | 158 | 3285 |
| C01.2 | subcategoria | 254 | 1.79 | 104 | 6 | 144 |
| C02 | categoria | 1219 | 8.6 | 980 | 9 | 230 |
| C03 | categoria | 542 | 3.83 | 323 | 70 | 149 |
| C04 | categoria | 2369 | 16.72 | 1340 | 211 | 818 |
| C04.1 | subcategoria | 1199 | 8.46 | 573 | 172 | 454 |
| C04.2 | subcategoria | 207 | 1.46 | 181 | 0 | 26 |
| C04.3 | subcategoria | 643 | 4.54 | 573 | 24 | 46 |
| C05 | categoria | 694 | 4.9 | 464 | 16 | 214 |
| C06 | categoria | 1309 | 9.24 | 322 | 26 | 961 |
| C06.1 | subcategoria | 326 | 2.3 | 42 | 5 | 279 |
| C06.2 | subcategoria | 377 | 2.66 | 162 | 9 | 206 |
| C06.3 | subcategoria | 263 | 1.86 | 129 | 10 | 124 |
| C07 | categoria | 173 | 1.22 | 111 | 4 | 58 |
| C08 | categoria | 390 | 2.75 | 147 | 52 | 191 |
| C10 | categoria | 1190 | 8.4 | 61 | 4 | 1125 |

La clase neutra tiene bajo recall en test (0,25): su proporción predicha está probablemente infraestimada. Las cifras describen predicciones y no son métricas de desempeño.
