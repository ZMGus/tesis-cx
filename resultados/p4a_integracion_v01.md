# P4A — Integración tema → polaridad (v01)

Tulio E4 temático (umbral 0,5, jerarquía) → Tulio T1 de polaridad por aspecto predicho. Sin entrenamiento; test no usado.

- Equivalencia temática con 7A (validation, SHA-256 de puntuaciones): True.
- Control A (reproducción del procedimiento original de T1, orden y lotes de P2): {'pares': 1119, 'max_abs_dif': 5.269203185997995e-07, 'etiquetas_distintas': 0, 'tolerancia': 0.001}.
- Control B (sensibilidad de la polaridad a los lotes de la cadena): {'pares_comunes': 970, 'max_abs_dif': 0.01707997919845583, 'pares_dif_mayor_1e3': 10, 'etiquetas_cambiadas': 0, 'proporcion_cambiadas': 0.0, 'margen_mediano_todos': 0.9993, 'margen_mediano_dif_mayor_1e3': 0.3242, 'margen_maximo_cambiadas': None}.
- Sensibilidad temática (orden permutado): {'celdas': 8670, 'max_abs_dif': 0.007323026657104492, 'celdas_dif_mayor_1e3': 171, 'decisiones_cambiadas': 0, 'decisiones_activas_originales': 1172, 'proporcion_sobre_activas': 0.0, 'max_distancia_a_0_5_cambiadas': None, 'puntuaciones_a_menos_de_0_01_de_0_5': 17}.
- Reproducibilidad de una ejecución completa (mismas entradas, orden y lotes): garantizada. Invariancia de una predicción individual ante otros agrupamientos: no garantizada.
- Casos sintéticos: {'una_categoria': 0, 'varias': 5, 'ninguna': 1, 'con_padre_e_hija': 5, 'con_polaridades_distintas': 1}.

## Propagación de errores en validation (diagnóstico)

- Detección de aspectos: {'referencia': 1119, 'predichos': 1172, 'vp': 970, 'fp': 202, 'fn': 149, 'precision': 0.8276, 'recall': 0.8668, 'f1': 0.8468}
- Polaridad en aspectos correctos: {'n': 970, 'macro_f1': 0.6943, 'accuracy': 0.9113, 'f1_neutra': 0.2121, 'soporte': {'negativa': 410, 'neutra': 38, 'positiva': 522}}
- Conjunta aspecto + polaridad: {'correctos': 884, 'precision': 0.7543, 'recall': 0.79, 'f1': 0.7717}
- Neutras de referencia no alcanzadas por la etapa temática: 11; polaridad asignada a falsos positivos temáticos: {'negativa': 115, 'neutra': 21, 'positiva': 66}.

Validation se usó en el desarrollo: estas cifras no son una estimación independiente. Formato canónico: largo (una fila por comentario–aspecto); el ancho es derivado.
