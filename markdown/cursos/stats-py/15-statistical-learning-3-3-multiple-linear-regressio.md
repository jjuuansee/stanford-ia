# Statistical Learning: 3.3 Multiple Linear Regression

**STATS-PY — Statistical Learning with Python** · Clase 15 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=o9hoLdylWKo)

## Resumen

El video es la clase 3.3 del curso STATS-PY (Statistical Learning con Python) sobre regresión lineal múltiple: el modelo con varios predictores, su interpretación de coeficientes cuando las variables están correlacionadas, y el cálculo de estimadores de mínimos cuadrados. Usa el ejemplo de publicidad (TV, radio, newspaper vs. sales) para mostrar cómo cambian las conclusiones según las correlaciones entre predictores, y advierte contra inferir causalidad solo a partir de datos observacionales.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** regresión lineal múltiple, hiperplano, mínimos cuadrados, coeficientes betas, correlación entre predictores, interpretación de coeficientes, causalidad vs. correlación, estadístico t, valor p, datos observacionales, multicolinealidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o9hoLdylWKo) | **Origen del nombre 'regresión' y el modelo múltiple** | Se explica el origen histórico del término regression (regresión hacia la media) y se introduce la regresión lineal múltiple con varios predictores. |
| [01:02](https://www.youtube.com/watch?v=o9hoLdylWKo&t=62s) | **Modelo múltiple y el hiperplano de ajuste** | Se plantea la ecuación con intercepto y un beta por predictor, usando el ejemplo de publicidad (TV, radio, newspaper vs. sales), y se muestra que el ajuste es un hiperplano en lugar de una recta. |
| [02:37](https://www.youtube.com/watch?v=o9hoLdylWKo&t=157s) | **Interpretación de coeficientes y efecto de la correlación** | Se explica que cada coeficiente mide el cambio en Y con los demás predictores fijos, y que la correlación entre predictores vuelve difícil esa interpretación y eleva la varianza de los coeficientes. |
| [04:12](https://www.youtube.com/watch?v=o9hoLdylWKo&t=252s) | **Por qué evitar afirmaciones causales** | Se argumenta que al cambiar un predictor los demás suelen cambiar también (presupuesto fijo, mayor gasto general), por lo que no se pueden hacer afirmaciones de causalidad con datos observacionales. |
| [05:49](https://www.youtube.com/watch?v=o9hoLdylWKo&t=349s) | **Lecturas recomendadas y frase de George Box** | Se recomienda el capítulo 'The Woes of Regression Coefficients' de Mosteller y Tukey, y se cita a George Box: 'all models are wrong, but some are useful'. |
| [06:20](https://www.youtube.com/watch?v=o9hoLdylWKo&t=380s) | **Ejemplos: monedas y tackles de fútbol americano** | Dos ejercicios para pensar: el coeficiente de monedas de penny/nickel/dime cambia al incluir el total de cambio, y el coeficiente negativo de altura en tackles según el peso. |
| [09:01](https://www.youtube.com/watch?v=o9hoLdylWKo&t=541s) | **Perturbar el sistema para conclusiones causales** | Se retoma la idea de Box de que para saber qué pasa al perturbar un sistema hay que perturbarlo, no solo observarlo pasivamente. |
| [10:05](https://www.youtube.com/watch?v=o9hoLdylWKo&t=605s) | **Estimadores de mínimos cuadrados múltiples** | Se define el criterio de minimizar la suma de cuadrados de los residuos alrededor del hiperplano, y se comenta que hoy se calculan con software y no a mano. |
| [12:11](https://www.youtube.com/watch?v=o9hoLdylWKo&t=731s) | **Lectura de la tabla de coeficientes de publicidad** | Se interpretan coeficientes, errores estándar, estadístico t y valores p de TV, radio y newspaper, condicionados a los otros predictores. |
| [14:22](https://www.youtube.com/watch?v=o9hoLdylWKo&t=862s) | **Correlación entre predictores y pérdida de significancia** | La correlación de 0.35 entre radio y newspaper hace que el efecto de newspaper quede absorbido por radio, mientras que TV y radio, poco correlacionados, aportan efectos complementarios. |
