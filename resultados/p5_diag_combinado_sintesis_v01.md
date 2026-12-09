# Diagnóstico complementario: sensibilidad de la priorización al combinar encuestas (v01)

> **Carácter.** Análisis exploratorio de sensibilidad. **No reemplaza ni modifica** la priorización oficial (P5B–P5F), que se mantiene estratificada por encuesta e intención de pregunta. No genera rankings ni insights nuevos.

## 1. Procedencia

| Elemento | Valor |
|---|---|
| Script | `scripts/p5_diag_combinado_v01.py`. Es una copia literal del ejecutado, con SHA-256 `38c2235a26963a56baaf86488dae9520aa7cc844534c4e3d7122e9e4dbd39a16` |
| Uso | `python scripts/p5_diag_combinado_v01.py <raíz del proyecto>`. Solo lee archivos y no escribe ninguno |
| Ejecución | Única, el 2026-11-02, sobre el commit `8e05e16` (P5F). No se repitió |
| Salida agregada | `resultados/p5_diag_combinado_salida_v01.txt` (transcripción literal de la consola; SHA-256 `039370c4…5b579`) |
| Entradas (verificadas por el script frente a los manifiestos) | `p4b_predicciones_largo_v01.csv` (`7f709b02…`), `p4b_cobertura_v01.csv` (`d10ef3c1…`) y `src/cx_tesis/priorizacion.py` (`701e6a8f…`, igual al manifiesto de P5B) |
| Control de reproducción | El escenario oficial reproduce exactamente los frentes de P5D (`p5d_prioridades_v01.csv`, `a99651c0…`) con soporte 93 y 39 |

Se usan las mismas fórmulas, la misma jerarquía de dos niveles, los mismos frentes de Pareto (volumen y concentración) y los mismos soportes (93 y 39) que en P5D. Lo único que cambia es la definición del estrato.

## 2. Escenarios

| Escenario | Estratos | Composición |
|---|---|---|
| **Oficial** | Encuesta × intención (4) | Antigua · mejora (Q2, Q3): 2 309; Antigua · destacados (Q4): 5 538; Nueva · mejora (QID4, QID39): 2 626; Nueva · destacados (QID40): 3 694 |
| **Combinado por intención** | Intención (2) | Mejora: 4 935 (el 47 % de la Antigua); destacados: 9 232 (el 60 % de la Antigua) |
| **Global** | Uno solo | 14 167 comentarios, con preguntas que piden críticas y preguntas que piden elogios |

**Las agrupaciones combinadas no son poblaciones equivalentes:**
- En la Antigua, las preguntas de mejora solo se muestran con nota de 1 a 6. En la Nueva, QID4 también la responden clientes con nota de 5 a 7.
- Las dos encuestas cubren periodos distintos.

## 3. Resultados

### 3.1 Estabilidad de los principales hallazgos

**La estabilidad es mayor en las categorías padre que en el nivel de detalle.** Varias subcategorías cambian de frente en los escenarios combinados:
- **Detalle y explicación del pago (C04.3):** no era elegible en «Nueva · destacados» oficial, con 51 comentarios. En los aspectos destacados combinados pasa a ser la **única** unidad del frente 1.
- **Unidades que salen del frente 1 al combinar los aspectos destacados:** Monto y cálculo del pago (C02), Avisos, fechas y seguimiento (C04.1) y Recepción y tiempos de pago (C01.1), que formaban el frente 1 oficial de «Nueva · destacados».

**Oportunidades de mejora (categorías padre):**
- Monto y cálculo del pago (C02) e Información y comunicación del proceso (C04) están en el frente 1 de **todos** los estratos de los tres escenarios.
- En el nivel de detalle, Detalle y explicación del pago (C04.3), Monto y cálculo del pago (C02) y Recepción y tiempos de pago (C01.1) forman el frente 1 de la mejora combinada y del escenario global.

**Fortalezas:**
- Tiempos en general (C01) y Valoración general del servicio (C10) están en el frente 1 de todos los escenarios en el nivel de categorías padre. La única excepción es «Antigua · mejora» del escenario oficial, donde solo está C10.
- En el nivel de detalle, el residual de Tiempos en general (C01.R) y C10 se mantienen en el frente 1 en todos los escenarios, salvo en «Antigua · mejora» oficial.

### 3.2 Cambios en los frentes de Pareto

- **Absorción de patrones de la Nueva:** al combinar por intención, el frente propio de «Nueva · destacados» en el nivel de detalle desaparece. Ese frente estaba formado por Monto y cálculo, Avisos, fechas y seguimiento, y Recepción y tiempos. En su lugar se reproduce el frente de la Antigua, formado solo por Detalle y explicación del pago, porque la Antigua aporta el 60 % de esos comentarios.
- **Entradas por volumen:**
  - En la mejora combinada entra Tiempos en general (C01), con 1 267 negativos y una concentración del 56,3 %.
  - En el escenario global entra con solo un 16,1 %.
  - En fortalezas, Recepción y tiempos de pago (C01.1) entra en la mejora combinada con un 26,7 % de positivos.
- **Dilución de las concentraciones:**

  | Aspecto (oportunidades) | Oficial, mejora (Antigua / Nueva) | Mejora combinada | Global |
  |---|---|---|---|
  | Información y comunicación del proceso (C04) | 97,1 % / 78,4 % | 88,2 % | 56,6 % |
  | Monto y cálculo del pago (C02) | 98,3 % / 91,8 % | 95,1 % | 80,4 % |
  | Tiempos en general (C01) | 86,2 % (Antigua) | 56,3 % | 16,1 % |

  En fortalezas, Tiempos en general pasa del 96–97 % (destacados) al 81,4 % en el escenario global.

### 3.3 Efectos del soporte mínimo

- **Escenario oficial:** los soportes de 93 y 39 dan frentes distintos. Entran Funcionamiento de canales digitales (C07), Orientación sobre requisitos (C04.2) y Detalle y explicación del pago (C04.3), y sale Monto y cálculo del pago en el nivel de detalle de «Nueva · destacados».
- **Escenarios combinados:** casi todas las unidades superan los 93 comentarios, así que **los dos soportes dan el mismo frente**.
- **Caso límite:** Funcionamiento de canales digitales (C07) entra al frente 1 de la mejora combinada al reunir exactamente 93 comentarios, una cifra que ninguna encuesta alcanza por separado. Combinar aumenta el número de comentarios, pero no la evidencia sobre una misma población.

## 4. Limitaciones de combinar instrumentos

**Alcance de la explicación.** Las diferencias entre escenarios no se pueden atribuir exclusivamente al instrumento. La agregación cambia por sí misma los denominadores, la composición y la elegibilidad, y puede influir en los resultados. Por otra parte, el diseño no permite separar los efectos del instrumento y de la agregación de posibles **cambios reales en la experiencia de los clientes** entre periodos. Los factores que siguen son **posibles contribuyentes**, no causas demostradas:

1. **Composición desigual:** la Antigua domina por volumen y oculta patrones de la Nueva.
2. **Preguntas distintas bajo la misma intención:** QID4 recoge también elogios, lo que reduce la negatividad de la «mejora» combinada.
3. **Mezcla de preguntas opuestas en el escenario global:** promedia preguntas que piden críticas y preguntas que piden elogios. La concentración refleja el tipo de pregunta y el frente 1 se forma sobre todo por volumen.
4. **Periodos distintos:** la Nueva empieza en abril de 2025, así que la combinación no permite análisis temporales comparables.
5. **Análisis sin bootstrap:** no se calculó la estabilidad de los escenarios combinados.

## 5. Conclusión y justificación de la estratificación oficial

- **Robustez en las categorías padre:** los temas centrales se mantienen con cualquier agrupación de las encuestas:
  - oportunidades: Monto y cálculo del pago e Información y comunicación del proceso;
  - fortalezas: Tiempos en general y Valoración general del servicio.
- **Menor robustez en el nivel de detalle:** varias subcategorías, como Detalle y explicación del pago, cambian de frente según el escenario.
- **Lo que cambia al combinar:**
  - entran aspectos por volumen;
  - se diluyen las concentraciones;
  - se pierden patrones de la encuesta Nueva;
  - desaparecen las diferencias entre los soportes de 93 y 39.
- **Alcance de la explicación:** estos cambios pueden deberse a la propia agregación y no permiten aislar cambios reales en la experiencia de los clientes.
- **Decisión:** se mantiene la estratificación oficial por encuesta e intención como base de la priorización. El combinado por intención se presenta solo como prueba de robustez. El global no se usa como resultado y solo ilustra la necesidad de estratificar.
