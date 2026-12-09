# Especificación de priorización — P5B (v01)

**Alcance.** Este documento fija las fórmulas, los denominadores y los parámetros que implementa `src/cx_tesis/priorizacion.py` y que se usarán en P5C y P5D. Todavía no contiene resultados.

**Entradas.** Se leen sin modificarlas:

| Archivo | Contenido que se usa |
|---|---|
| `datos/derivados/p4b_predicciones_largo_v01.csv` | Pares aspecto–polaridad predichos |
| `datos/derivados/p4b_cobertura_v01.csv` | Los 14 167 comentarios procesados, con encuesta y pregunta |
| `datos/derivados/metadatos_respuesta_v01.csv` | `RecordedDate` |

## 1. Líneas de priorización

Las dos líneas usan las mismas fórmulas y solo cambia la polaridad objetivo $c$:

- **Oportunidades de mejora:** $c$ = negativa.
- **Fortalezas:** $c$ = positiva.

Cada línea se calcula y se informa por separado.

## 2. Estratos (no se agregan entre sí)

Cada estrato combina una encuesta con una intención de pregunta:

| Encuesta | Intención | Preguntas |
|---|---|---|
| `BaseOrigen` = Antigua | mejora | Q2, Q3 |
| `BaseOrigen` = Antigua | destacados | Q4 |
| `BaseOrigen` = Nueva | mejora | QID4, QID39 |
| `BaseOrigen` = Nueva | destacados | QID40 |

Separar por intención es necesario porque la pregunta que ve cada cliente depende de su nota. Separar por encuesta es necesario porque cambiaron el instrumento y el enrutamiento. Por eso los indicadores no se comparan ni se suman entre estratos.

## 3. Unidades y jerarquía

Hay dos niveles, y **nunca se suman entre sí**:

- **Nivel 1:** las 9 categorías padre. Un comentario cuenta como máximo una vez por padre.
- **Nivel 2:** 17 unidades:
  - las 8 subcategorías;
  - los residuales `<padre>__sin_subcategoria` de C01, C04 y C06, que recogen los comentarios con el padre activo y ninguna hija de ese padre;
  - las 6 categorías que no tienen subcategorías.

**Reglas comunes:**

- **Polaridad:** una subcategoría usa la polaridad de su propio par; el residual usa la del par del padre. No se hereda ninguna polaridad.
- **Multietiqueta:** un comentario puede contar en varias unidades del mismo nivel, así que las frecuencias suman más del 100 %.
- **Comprobaciones:** antes de calcular, el módulo verifica que:
  - todo aspecto activo tenga una polaridad válida;
  - no haya pares (comentario, etiqueta) duplicados;
  - toda subcategoría tenga su padre activo.

## 4. Indicadores por (estrato, unidad)

| Símbolo | Definición |
|---|---|
| $N_s$ | Comentarios procesados del estrato $s$, incluidos los que no tienen aspectos |
| $n_{su}$ | Comentarios únicos del estrato $s$ con la unidad $u$ |
| $k_{su}^{c}$ | Comentarios con la unidad $u$ y polaridad predicha $c$ |
| Frecuencia | $n_{su} / N_s$, con intervalo de Wilson |
| **Volumen** | $k_{su}^{c}$ |
| **Concentración** | $k_{su}^{c} / n_{su}$, con intervalo de Wilson. No está definida si $n_{su} = 0$ |
| Concentración sin neutra (sensibilidad) | $k^{c} / (k^{neg} + k^{pos})$ |

Las unidades sin comentarios se conservan con $n = 0$. Las polaridades ausentes producen $k = 0$, nunca un valor faltante.

**Neutra.** Se informa su recuento, pero no recibe peso propio y no se interpreta como prevalencia real (DEC-030).

## 5. Incertidumbre y soporte mínimo

- **Intervalo de Wilson** (método *score*) con z = 1,96:

  $$\frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}$$

  Se eligió porque mantiene la cobertura con $n$ pequeño y con $\hat p$ cerca de 0 o de 1, a diferencia del intervalo de Wald.

- **Soporte mínimo:**
  - **Regla:** una unidad tiene soporte si $n_{su} \ge n_{\min}(h)$. $n_{\min}(h)$ es el menor $n$ cuya semiamplitud de Wilson, en el peor caso ($\hat p = 0{,}5$), no supera $h$.
  - **Por qué esta regla:** no depende del valor observado.
  - **Valores de referencia:**

    | $h$ | 0,05 | 0,075 | 0,10 | 0,15 |
    |---|---|---|---|---|
    | $n_{\min}$ | 381 | 167 | 93 | 39 |

  - **Criterio principal (aprobado):** **$h$ = 0,10**, equivalente a ±10 puntos porcentuales y $n_{\min}$ = 93 (`soporte_suficiente`).
  - **Escenario de sensibilidad:** $h$ = 0,15, con $n_{\min}$ = 39 (`soporte_sensibilidad`).
  - **Unidades sin soporte:** todas las unidades permanecen visibles en los resultados. Las que no tienen soporte se marcan como «evidencia insuficiente» y no entran en los frentes principales.

- **Puntuaciones de los modelos:** no se usan. Solo se usan las polaridades predichas.

## 6. Frentes de Pareto (dentro de cada estrato)

- **Criterios:** se maximizan el volumen $k^{c}$ y la concentración $k^{c}/n$.
- **Dominancia:** $a$ domina a $b$ si $a \ge b$ en ambos criterios y $a > b$ en al menos uno.
  - Dos unidades con valores idénticos comparten frente.
  - Dos unidades incomparables también comparten frente.
- **Asignación de frentes:** ordenación no dominada por capas. El frente 1 lo forman las unidades que nadie domina; se retiran y se repite el proceso con las restantes.
  - Dos unidades incomparables entre sí pueden acabar en frentes distintos, si una tercera domina solo a una de ellas.
- **Dos clasificaciones:**
  - **Frentes principales (`frente`):** solo con las unidades que cumplen el soporte principal. También pueden calcularse con el de sensibilidad.
  - **Clasificación exploratoria (`frente_exploratorio`):** con todas las unidades que tienen al menos un comentario. Es solo descriptiva y no sirve para priorizar.
- **Orden dentro de cada frente** (reproducible y sin pesos):
  1. `n_dominados`, de mayor a menor: cuántas unidades elegibles domina.
  2. Si persiste el empate, el orden oficial de la taxonomía. Es un desempate técnico y se declara sin significado sustantivo.
  - Dentro de un frente ninguna unidad domina a otra, así que **este orden es solo de presentación y no demuestra mayor prioridad**.
- **Estabilidad (en P5D):** se informará la probabilidad bootstrap de pertenecer al frente 1, remuestreando comentarios por grupo de texto. Será la medida de estabilidad que acompañe al orden.

## 7. Recurrencia temporal (solo en la encuesta Nueva)

- **Periodos:** trimestres de `RecordedDate`.
- **Periodos completos:** un trimestre es completo si el intervalo observado de la encuesta lo cubre, con 7 días de tolerancia en los extremos. Solo se usan los trimestres completos.
- **Cálculo:** dentro de cada trimestre se calculan los mismos indicadores y frentes.
- **Resumen por (estrato, unidad):**
  - **Períodos válidos:** número de trimestres con soporte.
  - **Períodos en frente 1:** número de trimestres en que la unidad está en el frente 1.
  - **Persistencia:** proporción de los períodos válidos en que la unidad está en el frente 1.
  - **Pendiente de la concentración:** mínimos cuadrados frente al índice del trimestre. Es solo descriptiva: no es una prueba de tendencia ni tiene significado causal.
- **Por qué solo la Nueva:** la Antigua tiene poco volumen en 2023, no tiene registros entre enero y abril de 2024 y usa otro instrumento.

## 8. Decisiones tomadas y pendientes

1. **Soporte mínimo (decidido):** $h$ = 0,10 como criterio principal y $h$ = 0,15 como sensibilidad.
2. **Suavizado bayesiano (beta-binomial):** **no se implementa por ahora** (decisión del responsable).
   - **Qué exigiría:**
     - elegir el *prior*, que podría ser la proporción del estrato o la global;
     - elegir el método de estimación, por momentos o por máxima verosimilitud.
   - **Problema de estimación:** cada estrato tiene solo 9 unidades (nivel 1) o 17 (nivel 2), así que la varianza entre unidades queda mal estimada.
   - **Alternativa adoptada:** el soporte mínimo excluye explícitamente las unidades con pocos datos, en lugar de modificarlas.
   - **Si se reconsidera:** podría usarse en P5D como análisis de sensibilidad.
3. Si se usa como sensibilidad el límite inferior de Wilson de la concentración en lugar del valor puntual.
4. La frecuencia trimestral frente a la semestral, si el soporte por trimestre resulta insuficiente.
