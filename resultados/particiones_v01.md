# Particiones v01

Semilla 42; base `Base_CX_v08_5_consolidada_ronda6_3650_ajuste_historico.csv`.
SHA-256 de las asignaciones: `b826527854390ba64a082d9dd65eea603269df37de132c79124ff0aaeb013a6a`.

## Tamaños
| Partición | Registros | % |
|---|---|---|
| train | 2625 | 71.9% |
| val | 510 | 14.0% |
| test | 514 | 14.1% |

Grupos: 3313 (grupos con texto duplicado: 67,
que abarcan 403 registros).

## Positivos por etiqueta
| Etiqueta | Prevalencia global | train | val | test |
|---|---|---|---|---|
| cat_tiempos_general | 0.527 | 1409 | 250 | 263 |
| sub_tiempos_general_recepcion_tiempos_pago | 0.301 | 773 | 159 | 165 |
| sub_tiempos_general_tiempos_atencion | 0.038 | 97 | 21 | 21 |
| cat_monto_calculo_pago | 0.097 | 246 | 53 | 53 |
| cat_periodicidad_fraccionamiento_pago | 0.067 | 170 | 37 | 37 |
| cat_informacion_comunicacion | 0.237 | 606 | 130 | 130 |
| sub_informacion_comunicacion_avisos_estado | 0.096 | 245 | 52 | 53 |
| sub_informacion_comunicacion_requisitos | 0.038 | 98 | 21 | 21 |
| sub_informacion_comunicacion_detalle_pago | 0.070 | 178 | 38 | 38 |
| cat_gestion_tramites_documentos | 0.094 | 240 | 51 | 51 |
| cat_calidad_de_atencion | 0.205 | 525 | 111 | 111 |
| sub_calidad_de_atencion_amabilidad_trato | 0.061 | 156 | 34 | 33 |
| sub_calidad_de_atencion_consultas_resolucion | 0.077 | 196 | 42 | 42 |
| sub_calidad_de_atencion_medica_reposo | 0.052 | 133 | 29 | 29 |
| cat_canales_digitales | 0.041 | 105 | 23 | 23 |
| cat_medio_pago_cuenta_destino | 0.060 | 154 | 33 | 33 |
| cat_valoracion_general_servicio | 0.058 | 148 | 35 | 28 |

## Advertencias (objetivos, no garantías)
- Ninguna.

## Limitaciones
- La estratificación opera sobre grupos (etiquetas del grupo = OR de sus filas); la
  biblioteca no pondera por tamaño del grupo, así que los porcentajes por registros
  pueden desviarse levemente del 70/15/15.
- Los umbrales de advertencia (mínimo 5 positivos en val/test; desviación
  relativa de prevalencia > 25%) son objetivos, no se forzó la partición.
