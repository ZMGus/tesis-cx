# P2 — Polaridad: Tulio BERT (v01)

`dccuchile/tulio-chilean-spanish-bert` @ `f3d2aba7f1bd`, cabeza de 3 clases; max_len 80 (truncados {'train': 0.0491, 'val': 0.0554}); 6 épocas, lr 3e-5, batch 16. Test no cargado.

| run | Macro-F1 | Weighted-F1 | Accuracy | F1 neutra | Recall neutra | duración (s) |
|---|---|---|---|---|---|---|
| T1_s42 | 0.7148 | 0.9013 | 0.9053 | 0.2857 | 0.2449 | 423.9 |
| T2_s42 | 0.6903 | 0.8914 | 0.8972 | 0.2278 | 0.1837 | 431.9 |
| T1_s7 | 0.6873 | 0.8963 | 0.8999 | 0.2069 | 0.1837 | 436.4 |
| T1_s123 | 0.7104 | 0.9012 | 0.9062 | 0.2716 | 0.2245 | 437.2 |

**Seleccionado (validation): T1** — mayor Macro-F1 en validation (época final); diferencia < 0,01 → mayor F1 de neutra; persiste → más simple (T1 < T2). Las semillas 7 y 123 solo miden estabilidad.

Estabilidad (T1): macro_f1 media 0.7042 rango 0.0275; weighted_f1 media 0.8996 rango 0.005; accuracy media 0.9038 rango 0.0063; f1_neutra media 0.2547 rango 0.0788
