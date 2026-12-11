# Statistical Learning: 7.4 Generalized Additive Models and Local Regression

**STATS-PY — Statistical Learning with Python** · Clase 55 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=3aMB51GMUyQ)

## Resumen

El video presenta la regresión local, que ajusta funciones lineales ponderadas sobre ventanas de datos que se desplazan, y la compara con loess y los smoothing splines. Después introduce los modelos aditivos generalizados (GAM), que permiten combinar funciones no lineales de varias variables manteniendo la interpretabilidad, y muestra cómo ajustarlos en R, incluso para clasificación binaria. Cierra mencionando los paquetes gam y mgcv y anticipa el tema de métodos basados en árboles.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Regresión local, Ajuste lineal ponderado por kernel, Loess, Smoothing splines, Modelo aditivo generalizado (GAM), Splines naturales y grados de libertad, Interpretabilidad de modelos aditivos, plot.gam, ANOVA para comparar modelos, Clasificación logística con GAM (family binomial), Suavizadores bivariados y producto tensorial, Bandas de error de pendientes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3aMB51GMUyQ) | **Regresión local con ajuste lineal ponderado** | Se explica cómo se ajusta una recta por mínimos cuadrados ponderados sobre una ventana de puntos que se desliza, con pesos dados por un kernel. |
| [02:02](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=122s) | **Ventajas en bordes y loess frente a splines** | Se justifica usar lineal local en lugar de constante (mejor en los bordes) y se compara loess con los smoothing splines cúbicos, que dan resultados similares con grados de libertad parecidos. |
| [03:04](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=184s) | **Idea de los modelos aditivos generalizados** | Se presenta el GAM como un modelo donde y es una suma de funciones no lineales de cada variable, lo que lo hace interpretable al graficar las contribuciones de cada término. |
| [04:40](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=280s) | **Ajuste de GAM con splines naturales en R** | Se muestra cómo ajustar un modelo aditivo con lm usando splines naturales de 5 grados de libertad y un factor, y cómo graficar las funciones con plot.gam. |
| [06:17](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=377s) | **Términos mixtos, ANOVA y suavizadores en gam** | Se explica que pueden combinarse términos lineales y no lineales, comparar modelos con ANOVA para decidir si un término debe ser lineal, y usar smoothing splines o loess dentro de gam. |
| [07:21](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=441s) | **Interacciones con suavizadores bivariados** | Se aclara que los GAM no incluyen interacciones por defecto y se muestran formas de incorporarlas, como suavizadores bivariados y el producto tensorial de bases de splines. |
| [08:24](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=504s) | **GAM para clasificación binaria y bandas de error** | Se modela el logit de la probabilidad como aditivo usando family binomial, y se interpreta el gráfico de contribuciones al logit con bandas de error en forma de moño. |
| [09:58](https://www.youtube.com/watch?v=3aMB51GMUyQ&t=598s) | **Paquetes gam y mgcv y próximo tema** | Se resumen las herramientas disponibles para ajustar funciones no lineales, mencionando los paquetes gam y mgcv, y se anticipa el tema de métodos basados en árboles como CART. |
