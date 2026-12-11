# Statistical Learning: 13.1 Introduction to Hypothesis Testing II

**STATS-PY — Statistical Learning with Python** · Clase 99 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=klFG10_XajI)

## Resumen

Se explica cómo tomar la decisión final en un test de hipótesis: rechazar o no rechazar la hipótesis nula según el p-value y un umbral alfa. Se presenta la tabla de errores tipo I y tipo II, por qué el error tipo I suele ser más grave y cómo controlarlo. Cierra con la diferencia entre significancia estadística y significancia práctica, sobre todo con muestras grandes.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** p-value, Hipótesis nula (H0), Hipótesis alternativa (Ha), Fail to reject, Nivel de significancia (alpha), Error tipo I, Error tipo II, Potencia (power), Trade-off entre errores, Tamaño muestral, Significancia estadística vs práctica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=klFG10_XajI) | **Decisión binaria: rechazar o no rechazar H0** | Un p-value chico da evidencia contra H0, pero hay que decidir si alcanza, y nunca se 'acepta' H0, solo se hace fail to reject. |
| [01:04](https://www.youtube.com/watch?v=klFG10_XajI&t=64s) | **El umbral de 0.05 es arbitrario** | El cutoff para rechazar depende de cuánto cuesta equivocarse y no es un estándar universal. |
| [01:37](https://www.youtube.com/watch?v=klFG10_XajI&t=97s) | **Tabla de decisiones contra la realidad** | Se presenta la matriz 2x2 que cruza la decisión tomada (rechazar o no) con la verdad (H0 o Ha), que nunca se conoce. |
| [02:40](https://www.youtube.com/watch?v=klFG10_XajI&t=160s) | **Escenarios correctos y error tipo II** | Se recorren los casos bien resueltos y el error tipo II, usando la analogía del jurado que absuelve a un culpable sin evidencia suficiente. |
| [04:14](https://www.youtube.com/watch?v=klFG10_XajI&t=254s) | **Error tipo I: rechazar una H0 verdadera** | Se define el error tipo I como condenar al inocente, el error que se busca controlar en un test. |
| [05:16](https://www.youtube.com/watch?v=klFG10_XajI&t=316s) | **Por qué el error tipo I pesa más** | H0 es el estado de creencia por defecto, así que rechazarla exige mucha evidencia, y en medicina preocupa sobre todo un falso beneficio de un tratamiento. |
| [06:52](https://www.youtube.com/watch?v=klFG10_XajI&t=412s) | **Trade-off entre errores y potencia** | Reducir un tipo de error suele aumentar el otro, y la potencia es 1 menos la probabilidad del error tipo II. |
| [07:23](https://www.youtube.com/watch?v=klFG10_XajI&t=443s) | **Controlar el error tipo I con alpha** | Rechazar H0 solo cuando el p-value es menor que alpha garantiza que la tasa de error tipo I no supere alpha. |
| [08:26](https://www.youtube.com/watch?v=klFG10_XajI&t=506s) | **Tamaño muestral y p-values muy chicos** | Con muestras enormes, como las de Google o la física de partículas, cualquier diferencia pequeña produce un p-value diminuto. |
| [09:30](https://www.youtube.com/watch?v=klFG10_XajI&t=570s) | **Significancia estadística frente a práctica** | Un resultado estadísticamente significativo no implica un efecto grande ni científicamente relevante, porque H0 casi nunca es exactamente cierta. |
| [10:00](https://www.youtube.com/watch?v=klFG10_XajI&t=600s) | **Cierre y comentarios fuera de tema** | Se cierra el tema y el docente comenta una anécdota personal sobre la remodelación de su casa de huéspedes. |
