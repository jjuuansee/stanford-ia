# Statistical Learning: 4.6 Gaussian Discriminant Analysis (One Variable)

**STATS-PY — Statistical Learning with Python** · Clase 26 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=14JVlzWHKgk)

## Resumen

El video explica Gaussian Discriminant Analysis con una sola variable: modelar la densidad de cada clase como una gaussiana y aplicar la regla de Bayes para clasificar. Muestra que una varianza común entre clases da funciones discriminantes lineales, deriva la frontera de decisión con priors iguales y cómo estimar esos parámetros a partir de datos con la varianza agrupada (pooled variance).

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Gaussian Discriminant Analysis, densidad gaussiana por clase, regla de Bayes, prior de clase, función discriminante lineal, varianza común entre clases, frontera de decisión (decision boundary), truco del logaritmo, media muestral por clase, varianza agrupada (pooled variance)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=14JVlzWHKgk) | **Densidad gaussiana por clase con una variable** | Se presenta la forma matemática de la densidad normal para la clase k, con media y varianza específicas de cada clase. |
| [00:32](https://www.youtube.com/watch?v=14JVlzWHKgk&t=32s) | **Varianza común: funciones lineales o cuadráticas** | Se asume la misma varianza en todas las clases y se explica que esa decisión determina si la función discriminante es lineal o cuadrática. |
| [01:05](https://www.youtube.com/watch?v=14JVlzWHKgk&t=65s) | **Aplicar Bayes y simplificar con logaritmos** | Se reemplaza la densidad en la fórmula de Bayes, se toman logaritmos y se descartan términos que no dependen de k hasta llegar a una función lineal en x. |
| [02:42](https://www.youtube.com/watch?v=14JVlzWHKgk&t=162s) | **Frontera de decisión con priors iguales** | Con probabilidades a priori iguales, la frontera cae en el promedio de las dos medias, y se propone demostrarlo como ejercicio. |
| [04:14](https://www.youtube.com/watch?v=14JVlzWHKgk&t=254s) | **Cancelación del término cuadrático en x²** | Se aclara por qué el término x² desaparece en el cociente: aparece igual en numerador y denominador, sin coeficientes específicos de clase. |
| [04:47](https://www.youtube.com/watch?v=14JVlzWHKgk&t=287s) | **Estimación de priors y medias desde datos** | Se pasa de poblaciones a datos observados: los priors son proporciones por clase y las medias se calculan como promedios muestrales dentro de cada clase. |
| [06:23](https://www.youtube.com/watch?v=14JVlzWHKgk&t=383s) | **Varianza agrupada y frontera estimada** | Se presenta la fórmula de la varianza agrupada, interpretada como promedio ponderado de las varianzas por clase, y se concluye que la frontera estimada queda cerca de 0. |
