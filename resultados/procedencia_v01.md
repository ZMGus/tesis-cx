# Procedencia v01 (E0)

Fecha: 2026-10-19T12:20:29

## Comprobaciones

| Comprobación | Esperado | Obtenido | Estado |
|---|---|---|---|
| Sin archivos ~$* | 0 | 0 | OK |
| Hash Base_9000_Respuestas_antigua.xlsx | 5A7B7D535A5580F4 | 5A7B7D535A5580F4 | OK |
| Hash Base_22000_respeustas_nueva.xlsx | 74950A9FB158F619 | 74950A9FB158F619 | OK |
| Hash Base_CX_v08_5 (fuente) | 079D5A89C2F2BD97 | 59B5852B0CE9F067 | DIFERENTE |
| Hash Diccionario_CX_v08_2 | 44340EB5E0275221 | 44340EB5E0275221 | OK |
| Hash Tesis (2).pdf | F2DC881F91C0F68F | F2DC881F91C0F68F | OK |
| Hash Base_Antigua.xlsx | 45B5D69FC79F496E | 45B5D69FC79F496E | OK |
| Hash Base_Nueva.xlsx | A302367350140A17 | A302367350140A17 | OK |
| Hash base_comentarios_CX.csv | 2CE422E17D310B9A | 2CE422E17D310B9A | OK |
| Columnas solo en Antigua | 9 | 9 | OK |
| Columnas solo en Nueva | 7 | 7 | OK |
| 9000 vs Antigua: IDs y orden | True | True | OK |
| 22000 vs Nueva: IDs y orden | True | True | OK |
| 9000 vs Antigua: columnas con diferencias | {} | {} | OK |
| 22000 vs Nueva: columnas con diferencias | {'QID4': 5, 'QID39': 4, 'QID40': 1} | {'QID4': 5, 'QID39': 4, 'QID40': 1} | OK |
| Resolución: registros | 9 | 9 | OK |
| Resolución: celdas descartadas | 10 | 10 | OK |
| Resolución: campo conservado | {'QID40': 8, 'QID4': 1} | {'QID40': 8, 'QID4': 1} | OK |
| Resolución: 1 campo conservado por registro | 9 | 9 | OK |
| Resolución: (a)=(b) | 9 | 9 | OK |
| Reproducción vs base_comentarios_CX.csv: filas | [14167, 14167] | [14167, 14167] | OK |
| Reproducción vs base_comentarios_CX.csv: IDs y orden | (0, 0, True) | (0, 0, True) | OK |
| Reproducción vs base_comentarios_CX.csv: celdas distintas | 0 | 0 | OK |
| Reproducción vs v08.5[:7]: filas | [14167, 14167] | [14167, 14167] | OK |
| Reproducción vs v08.5[:7]: IDs y orden | (0, 0, True) | (0, 0, True) | OK |
| Reproducción vs v08.5[:7]: celdas distintas | 0 | 0 | OK |
| Antigua: textos crudos | 7975 | 7975 | OK |
| Antigua: sin letras | 128 | 128 | OK |
| Antigua: registros multicampo | 0 | 0 | OK |
| Antigua: registros finales | 7847 | 7847 | OK |
| Nueva: textos crudos | 6449 | 6449 | OK |
| Nueva: registros con texto | 6439 | 6439 | OK |
| Nueva: registros multicampo | 9 | 9 | OK |
| Nueva: textos descartados | 10 | 10 | OK |
| Nueva: sin letras | 119 | 119 | OK |
| Nueva: registros finales | 6320 | 6320 | OK |
| Total crudos | 14424 | 14424 | OK |
| Total finales | 14167 | 14167 | OK |
| Distribución por pregunta (tesis) | [9376, 3809, 1239] | [9376, 3809, 1239] | OK |
| Antigua: textos incoherentes | 0 | 0 | OK |
| Nueva: QID4 con nota 6-7 | 1045 | 1045 | OK |
| Nueva: QID4 con nota 5 | 1 | 1 | OK |
| Nueva: QID39 con nota distinta de 5 | 4 | 4 | OK |
| Nueva: QID40 con nota < 6 | 1 | 1 | OK |
| Metadatos: cobertura | 14167 | 14167 | OK |
| Entradas y notebooks sin cambios | [] | [] | OK |

Total: 46 | OK: 45 | DIFERENTE: 1

## Hashes SHA-256 (después)

| Archivo | SHA-256 |
|---|---|
| Base_9000_Respuestas_antigua.xlsx | 5a7b7d535a5580f442092217d04a2170cbb03792b1fc674b693fa1f0ab558fbe |
| Base_22000_respeustas_nueva.xlsx | 74950a9fb158f619baadc87a36f724f92971c56558357c928482948498208456 |
| Base_CX_v08_5 (fuente) | 59b5852b0ce9f06735587bb364a96637ea1081dd4d677ee2abfe7480afc6566e |
| Diccionario_CX_v08_2 | 44340eb5e02752213705fff95d4199c1fce8992d61699c4031ba2e5b55d48e7f |
| Tesis (2).pdf | f2dc881f91c0f68f001904edd7320082b285e402a7a6543ff641af88dcb27ac4 |
| Base_Antigua.xlsx | 45b5d69fc79f496eecadc66b5b5045458747651400be6e03ef0b2fcdee344975 |
| Base_Nueva.xlsx | a302367350140a17e6e4caf10b832413c0d992900c614ef022f01543b1643008 |
| base_comentarios_CX.csv | 2ce422e17d310b9a9b11577791d191ab6e8b15b6de3d37c5efe52bed4e5127c2 |
| Preparacion_comentarios_CX.ipynb | 5b670f237c83492532bf3849a724b928e8031437ad5825a2ede24b1efc25de52 |
| prueba.ipynb | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| resolucion_multicampo_v01.csv | 000fa7f0bb4bae2bad5d0c59501a5c7513507e33344f191eebabdc3b7af8b74a |
| base_comentarios_reproducida_v01.csv | 2ce422e17d310b9a9b11577791d191ab6e8b15b6de3d37c5efe52bed4e5127c2 |
| metadatos_respuesta_v01.csv | da59db5774230a776b12e2409515440a4e9c4d34cdbcea5c82016ab8b87e191a |

## Discrepancias

- Hash Base_CX_v08_5 (fuente): esperado=079D5A89C2F2BD97; obtenido=59B5852B0CE9F067
