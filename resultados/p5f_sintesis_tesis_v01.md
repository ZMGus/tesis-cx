# P5F — Síntesis de hallazgos e insights CX para la tesis (v01)

> **Naturaleza del documento.**
> - Los **hallazgos** reúnen evidencia cuantitativa (P5C–P5E) y una muestra de comentarios, ambas calculadas sobre **predicciones** de los modelos oficiales: Tulio E4 para el tema y Tulio T1 para la polaridad.
> - Los **insights** son **propuestas analíticas sujetas a revisión humana**, no decisiones automáticas del modelo.
> - Pertenecer al frente 1 de Pareto **no equivale a gravedad ni a impacto empresarial**. No se infieren causas, costes ni hechos operativos.
> - Los textos de los comentarios no aparecen aquí. Están en `datos/derivados/p5f_evidencia_textual_v01.md`, fuera de Git, y se citan por su identificador (p. ej., `M01-O2`).

## 1. Fuentes y trazabilidad

| Etapa | Commit | Producto usado |
|---|---|---|
| P4B, inferencia integrada | `f4814ff` | Predicciones de tema y polaridad de los 14 167 comentarios |
| P5C, indicadores | `1baff92` | Frecuencias, concentraciones e intervalos de Wilson por nivel y estrato |
| P5D, frentes de Pareto | `04d84aa` | Frente 1 oficial ($n \ge 93$) y sensibilidad ($n \ge 39$) |
| P5E, estabilidad | `b9e98cb` | Bootstrap agrupado y estratificado (1 000 réplicas, semilla 2030) y escenarios S1–S4 |
| P5F, fichas | (pendiente) | `notebooks/30_hallazgos_evidencia_p5f_v01.ipynb` → 26 fichas y 128 evidencias (semilla 2031) |

- **Hashes:** los de entradas y salidas están en `resultados/p5f_manifiesto_v01.json`.
- **Fichas completas:** están en `resultados/p5f_hallazgos_v01.md`, sin textos.
- **Estratos:**

  | Estrato | Preguntas |
  |---|---|
  | Antigua · mejora | Q2 «Mejora por expectativas no cumplidas» y Q3 «Mejora general» |
  | Antigua · destacados | Q4 «Aspectos destacados» |
  | Nueva · mejora | QID4 y QID39, con la misma intención que Q2 y Q3 |
  | Nueva · destacados | QID40 |

**Cómo leer las cifras de las tablas:**
- **Concentración:** la proporción de comentarios con la polaridad de la línea entre los que mencionan el aspecto, con su IC95 de Wilson.
- **Estabilidad:** el porcentaje de réplicas bootstrap en que el aspecto queda en el frente 1 en el escenario oficial S1. Si un aspecto aparece en los dos niveles, se toma el valor mínimo.

## 2. Principales hallazgos

### 2.1 Oportunidades de mejora (polaridad negativa, preguntas de mejora)

| Ficha | Estrato | Aspecto (código) | $n$ | Negativos | Concentración [IC95] | Estabilidad S1 / S3 sin neutras |
|---|---|---|---|---|---|---|
| M01 | Nueva · mejora | Monto y cálculo del pago (C02) | 461 | 423 | 91,8 % [88,9–93,9] | 100 % / 100 % |
| M02 | Nueva · mejora | Información y comunicación del proceso (C04) | 592 | 464 | 78,4 % [74,9–81,5] | 93,2 % / 93,2 % |
| M03 | Nueva · mejora | Detalle y explicación del pago (C04.3) | 191 | 176 | 92,1 % [87,4–95,2] | 58,3 % / 100 % |
| M06 | Antigua · mejora | Información y comunicación del proceso (C04) | 650 | 631 | 97,1 % [95,5–98,1] | 100 % / 100 % |
| M07 | Antigua · mejora | Monto y cálculo del pago (C02) | 480 | 472 | 98,3 % [96,7–99,2] | 92,4 % / 29,1 % |
| M08 | Antigua · mejora | Detalle y explicación del pago (C04.3) | 272 | 270 | 99,3 % [97,4–99,8] | 88,6 % / 97,6 % |
| M04 | Antigua · mejora | Tiempos en general (C01) | 958 | 826 | 86,2 % [83,9–88,3] | 100 % / 100 % (por volumen) |
| M05 | Antigua · mejora | Recepción y tiempos de pago (C01.1) | 800 | 704 | 88,0 % [85,6–90,1] | 100 % / 100 % (por volumen) |

**Señales transversales** (críticas dentro de respuestas de aspectos destacados):
- Información y comunicación del proceso (C04):
  - 17,0 % de negativos en la Nueva (M09);
  - 24,2 % en la Antigua (M13);
  - estabilidad del 100 % en ambas.
- Detalle y explicación del pago (C04.3) en la Antigua: 74,4 %, con estabilidad del 99,9 % (M14).
- Recepción y tiempos de pago (C01.1) en la Nueva: 3,1 % (M11). Entra solo por volumen.

### 2.2 Fortalezas (polaridad positiva, aspectos destacados)

| Ficha | Estrato | Aspecto (código) | $n$ | Positivos | Concentración [IC95] | Estabilidad S1 / S3 |
|---|---|---|---|---|---|---|
| F01 | Nueva · destacados | Tiempos en general (C01) | 2 681 | 2 598 | 96,9 % [96,2–97,5] | 100 % / 100 % |
| F02 | Nueva · destacados | Tiempos en general, sin subcategoría (C01.R) | 1 476 | 1 450 | 98,2 % [97,4–98,8] | 99,3 % / 100 % |
| F04 | Antigua · destacados | Tiempos en general (C01) | 3 862 | 3 716 | 96,2 % [95,6–96,8] | 100 % / 100 % |
| F05 | Antigua · destacados | Tiempos en general, sin subcategoría (C01.R) | 1 916 | 1 886 | 98,4 % [97,8–98,9] | 100 % / 100 % |
| F03 | Nueva · destacados | Valoración general del servicio (C10) | 321 | 317 | 98,8 % [96,8–99,5] | 71,6 % / 26,9 % |
| F06 | Antigua · destacados | Valoración general del servicio (C10) | 596 | 588 | 98,7 % [97,4–99,3] | 63,3 % / 35,2 % |

Para C10, la estabilidad indicada es la del nivel 2. En las categorías padre (nivel 1) es del 98,6–100 %.

**Señales transversales** (elogios dentro de preguntas de mejora de la Nueva):
- Tiempos en general (C01): 787 positivos, con un 60,8 % y estabilidad del 100 % (F07).
- Recepción y tiempos de pago (C01.1): 390 positivos, con un 49,3 % y estabilidad del 53,8 % (F10).

## 3. Insights propuestos

**Resumen.** Hay cinco insights distintos y sustentados, y una hipótesis aparte:

| ID | Tipo | Tema |
|---|---|---|
| I1 | Tema crítico (oportunidad) | Comprensión del monto y de su cálculo |
| I2 | Tema crítico (oportunidad) | Información proactiva sobre el pago |
| I3 | Patrón dual (fortaleza y oportunidad) | Oportunidad del pago |
| I4 | Hallazgo metodológico sobre el instrumento | QID4 recoge elogios en la encuesta Nueva |
| I5 | Patrón de fortaleza general | Valoración general amplia pero poco específica |
| H1 | **Hipótesis pendiente de validación**, no confirmada | Comentarios anteriores al pago |

**Cómo leer los indicadores:**
- **Concentración:** proporción de comentarios con la polaridad de la línea.
- **Frente 1:** el aspecto no está dominado a la vez en volumen y concentración.
- **Estabilidad bootstrap:** robustez frente al remuestreo.

Ninguno de los tres mide gravedad ni impacto empresarial.

Cada insight separa tres planos:
- **[E] Evidencia:** lo observado.
- **[I] Interpretación:** una lectura analítica revisable.
- **[R] Recomendación:** la acción o la validación sugerida.

### I1. La comprensión del monto y de su cálculo es la oportunidad de mejora más sólida

- **Hallazgos que lo sustentan:** M01, M07, M03, M08 y M14.
- **[E] Cuantitativa:**
  - En las preguntas de mejora, Monto y cálculo del pago concentra un 91,8 % de negativos en la Nueva (423 comentarios) y un 98,3 % en la Antigua (472).
  - Detalle y explicación del pago tiene un 92,1 % y un 99,3 %.
  - En «Nueva · mejora», C02 está en el frente 1 en el 100 % de las réplicas y escenarios.
  - En la Antigua, Detalle y explicación del pago aparece incluso en los aspectos destacados, con un 74,4 % de negativos (M14).
- **[E] Cualitativa:** la muestra incluye:
  - montos que varían de un mes a otro;
  - pagos que se perciben inferiores a lo esperado;
  - dudas sobre la base de cálculo y el porcentaje aplicado;
  - peticiones de un comprobante con los días pagados, el valor por día y los descuentos (M01-O1, M01-O2, M03-O2, M03-O3, M07-O1, M08-O2, M14-O1).

  Como contraste, hay comentarios que destacan la puntualidad y la claridad del cálculo (M03-C1, M10-C1).
- **[I]** La insatisfacción parece centrarse en entender cómo se llega al monto, no solo en el monto en sí. Los datos no permiten distinguir entre errores de cálculo reales y falta de explicación.
- **[R] Oportunidad:** revisar si la comunicación del pago incluye un desglose: días pagados, base de cálculo, porcentaje y descuentos.
- **[R] Validación:**
  - contrastar con registros operativos si existen errores de cálculo;
  - verificar con expertos si el desglose ya se entrega y por qué canal.
- **Limitaciones y supuestos:**
  - La estabilidad de C02 en la Antigua depende de las neutras: baja de 92,4 % a 29,1 % sin ellas.
  - La de C04.3 en la Nueva cambia en sentido contrario: de 58,3 % a 100 %.
  - Monto y Detalle se solapan temáticamente, por lo que las fronteras entre categorías son imperfectas.

### I2. Recibir información proactiva sobre el pago es una expectativa transversal, también entre clientes satisfechos

- **Hallazgos que lo sustentan:** M02, M06, M09, M13 y M12.
- **[E] Cuantitativa:**
  - Información y comunicación del proceso es la única oportunidad que está en el frente 1 de los **cuatro estratos**, con una estabilidad del 93–100 %.
  - En las preguntas de mejora concentra un 78,4 % de negativos en la Nueva y un 97,1 % en la Antigua.
  - En los aspectos destacados también aparece, con un 17,0 % en la Nueva y un 24,2 % en la Antigua: son críticas dentro de evaluaciones positivas.
- **[E] Cualitativa:** se pide:
  - un aviso cuando el pago está disponible;
  - la fecha, el monto y los días que se pagan;
  - un comprobante o una planilla.

  También hay comentarios que dicen no haber recibido notificación o que antes se enviaba un correo (M02-O3, M06-O2, M06-O3, M09-O3, M12-O1, M12-O2, M13-O2). Como contraste, otros valoran que se informara la fecha y el medio de pago (M02-C1, M12-C1, M13-C1).
- **[I]** La comunicación del estado del pago funciona como un complemento esperado incluso cuando el pago es oportuno. Su ausencia aparece como reproche secundario en respuestas positivas.
- **[R] Oportunidad:** evaluar una notificación estándar de pago, con fecha, monto, días y comprobante, y su cobertura por canal.
- **[R] Validación:** comprobar si la notificación existe y si cambió en el tiempo. La muestra sugiere un posible cambio, pero no está verificado.
- **Limitaciones:** la frontera entre C04 y su detalle C04.3 depende del clasificador. La señal transversal es minoritaria en volumen.

### I3. La oportunidad del pago es a la vez la principal fortaleza y una fuente de reclamo cuando falla

- **Hallazgos que lo sustentan:** F01, F02, F04, F05, F07, M04, M05 y M11.
- **[E] Cuantitativa:**
  - **Como fortaleza:** Tiempos en general es la más robusta. Tiene un 96–97 % de positivos en los aspectos destacados de ambas encuestas (2 598 y 3 716 comentarios) y está en el frente 1 en el 100 % de las réplicas y escenarios.
  - **Persistencia:** en la Nueva aparece en el frente 1 de los aspectos destacados en los 6 trimestres (P5D).
  - **Como oportunidad:** en «Antigua · mejora» es la mayor por volumen: 826 comentarios de Tiempos en general y 704 de Recepción y tiempos de pago, con un 86–88 % de negativos. Entran por volumen, porque su concentración es inferior a la media del estrato.
- **[E] Cualitativa:**
  - **Elogios:** rapidez, puntualidad y pago en la fecha anunciada (F01-O1, F02-O2, F05-O1, F05-O3).
  - **Reclamos:** demoras que se perciben como excesivas, pagos aún no recibidos y atrasos atribuidos a otros pasos del proceso (M05-O1, M05-O2, M04-O2, M11-O1).
- **[I]** El cumplimiento de plazos parece el eje central de la experiencia: es lo que más se destaca cuando se cumple y lo que más se menciona cuando no. No se puede afirmar que sea una causa.
- **[R] Fortaleza que preservar:** la puntualidad del pago.
- **[R] Validación:** seguimiento de los plazos reales de pago frente a lo comunicado. Esto exige datos operativos que no están en la base.
- **Limitaciones:**
  - Las cifras de la Antigua y la Nueva no son comparables directamente, porque cambian el instrumento y el enrutamiento.
  - En «Nueva · destacados», la presencia de C01.1 en el frente 1 de oportunidades se debe solo al volumen (3,1 % de negativos; estabilidad del 58,2 %) y no debe leerse como una prioridad.

### H1. Hipótesis pendiente de validación: algunos comentarios podrían ser anteriores al pago o a su resolución

> No es un insight confirmado. Se registra para validarlo con datos externos.

- **Hallazgos que lo sustentan:** M04, M05, M11, F04 y F10.
- **[E] Cualitativa:** varias evidencias, en distintas fichas y polaridades predichas, dicen que el pago aún no se ha recibido o que no pueden evaluar porque no han cobrado (M04-O1, M05-N1, M11-O1, M11-O2, F04-N1, F10-N1, M06-O3).
- **[E] Cuantitativa:** **no se ha cuantificado**. Sería un análisis nuevo, fuera del alcance de P5F.
- **[I]** Parte de la insatisfacción con los tiempos podría reflejar que la encuesta se responde antes de que el pago termine. Es una **hipótesis**, no un hallazgo establecido.
- **[R] Validación:** contrastar la fecha de la encuesta con la fecha efectiva del pago y, si se confirma, revisar el momento del envío de la encuesta.
- **Limitaciones:** se basa en una muestra pequeña (128 evidencias). Puede no ser representativa.

### I4. Hallazgo metodológico sobre el instrumento: en la encuesta Nueva, la pregunta de mejora QID4 recoge muchos elogios

- **Hallazgos que lo sustentan:** F07, F08, F09 y F10, y P5C.
- **[E] Cuantitativa:**
  - En «Nueva · mejora», el 37,8 % de los pares de nivel 1 son positivos (P5C), frente al 6,1 % en «Antigua · mejora».
  - Tiempos en general reúne 787 comentarios positivos en ese estrato, 749 de ellos en QID4 (F07). Es una fortaleza estable en el 100 % de las réplicas, dentro de una pregunta de mejora.
  - QID4 la responden también clientes con nota 5–7 (P5C).
- **[E] Cualitativa:** respuestas a QID4 que solo nombran la puntualidad o la eficacia como algo positivo, sin pedir ninguna mejora (F07-O2, F07-O3, F08-O1).
- **[I]** QID4 parece funcionar, al menos en parte, como pregunta abierta de valoración en la encuesta Nueva. Por eso, «mejora» no equivale a insatisfacción y los indicadores de este estrato combinan críticas y elogios.
- **[R] Validación:**
  - revisar el texto y el enrutamiento de QID4 en el instrumento;
  - en análisis futuros, separar por nota además de por pregunta.
- **Limitaciones:**
  - No se ha verificado la redacción exacta de la pregunta.
  - Es un hallazgo metodológico sobre la medición, no sobre el servicio.

### I5. La valoración general positiva es amplia pero poco específica

- **Hallazgos que lo sustentan:** F03, F06, F09 y F11.
- **[E] Cuantitativa:**
  - Valoración general del servicio tiene un 98,7–98,8 % de positivos en los aspectos destacados.
  - Su estabilidad en el nivel de detalle es moderada (63–72 %) y baja al 27–35 % sin neutras.
  - En «Antigua · mejora» solo cumple el soporte en el 71,3 % de las réplicas ($n$ = 102).
- **[E] Cualitativa:** comentarios genéricos de aprobación, de una a tres palabras o con una nota numérica, que no especifican qué se valora (F03-O1, F03-O3, F06-O2, F09-O1, F09-O2).
- **[I]** Expresa satisfacción global, pero aporta poca información sobre qué conservar. Los datos no permiten explicar por qué estos comentarios son genéricos.
- **[R] Utilidad práctica:**
  1. Usarla como **indicador de referencia del clima general**, junto a las fortalezas específicas (I3), sin tratarla como una prioridad propia.
  2. Contrastar su peso con el de las fortalezas específicas para estimar qué parte de la valoración positiva se puede traducir en acciones concretas.
  3. Considerar en futuras ediciones de la encuesta si la pregunta de aspectos destacados podría pedir un ejemplo concreto. Esta propuesta se debe validar con los responsables del instrumento.
- **Limitaciones:** es sensible a cómo se trata la clase neutra y al soporte.

## 4. Candidatos de baja evidencia (no priorizados)

Solo aparecen con el soporte de sensibilidad ($n \ge 39$) o dependen del escenario (P5D y P5E):
- **Funcionamiento de canales digitales (C07):** 41–48 comentarios por estrato.
- **Orientación sobre requisitos (C04.2):** 81 comentarios en «Nueva · mejora».
- **Avisos, fechas y seguimiento (C04.1)** en «Nueva · destacados»: estabilidad del 56,7 %.

Merecen seguimiento con más datos, no una priorización.

## 5. Limitaciones metodológicas

1. **Predicciones, no referencias:**
   - los errores de tema y de polaridad se propagan;
   - la muestra textual deja ver algunos errores de polaridad, como elogios a la rapidez clasificados como negativos (F05-C1) y comentarios mixtos;
   - la clase neutra tiene un recall bajo en test (0,25).
2. **Poblaciones distintas:** la Antigua y la Nueva, y las preguntas de mejora y de destacados, no son comparables directamente. La intención de la pregunta depende de la nota.
3. **Alcance del bootstrap:** recoge la variabilidad del muestreo de comentarios, pero no el error de los clasificadores ni la sensibilidad a la composición de los lotes de inferencia (P4A).
4. **Ausencia de medidas de importancia:** no hay variables de severidad, coste ni impacto. El frente de Pareto ordena por evidencia observable, no por importancia para el negocio.
5. **Muestra textual pequeña:** 3 + 1 + 1 comentarios por ficha. Ilustra los hallazgos, pero no los cuantifica.
6. **Insights como propuestas:** requieren validación por expertos de CX y con datos operativos.

## 6. Figuras y tablas para la tesis

Todas son reutilizables desde `resultados/figuras/`, fuera de Git; se regeneran con los notebooks 28 y 29.

| Figura | Archivo | Uso sugerido |
|---|---|---|
| Frentes de Pareto, oportunidades por categoría padre | `p5d_frentes_oportunidades_mejora_nivel1_v01.png` | Resultado principal de la priorización |
| Frentes de Pareto, oportunidades por detalle | `p5d_frentes_oportunidades_mejora_nivel2_v01.png` | Detalle de las subcategorías |
| Frentes de Pareto, fortalezas (padre y detalle) | `p5d_frentes_fortalezas_nivel{1,2}_v01.png` | Fortalezas |
| Estabilidad bootstrap por escenario | `p5e_estabilidad_{oportunidades_mejora,fortalezas}_nivel{1,2}_v01.png` | Validación de la robustez |

| Tabla | Archivo |
|---|---|
| Prioridades y estabilidad (resumen) | Secciones 2.1 y 2.2 de este documento |
| Fichas de evidencia completas (cuantitativas) | `resultados/p5f_hallazgos_v01.md` |
| Indicadores por estrato y soporte | `resultados/p5c_indicadores_v01.md` |
| Sensibilidad 93/39 y recurrencia | `resultados/p5d_priorizacion_v01.md` |
| Estabilidad bootstrap | `resultados/p5e_validacion_v01.md` |

## 7. Asuntos que requieren interpretación humana

- **QID4 y enrutamiento (I4):** confirmar la redacción y el enrutamiento de QID4 en la encuesta Nueva.
- **Comunicación del pago (I1 e I2):** validar con el área responsable si existen el desglose y la notificación de pago, y si cambiaron.
- **Momento de la encuesta (H1):** contrastar la fecha de la encuesta con la del pago.
- **Prioridad de negocio:** si se requiere, la deben asignar expertos con criterios de impacto, que no están disponibles en los datos.
