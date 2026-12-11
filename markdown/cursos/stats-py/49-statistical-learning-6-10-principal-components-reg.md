# Statistical Learning: 6.10 Principal Components Regression and Partial Least Squares

**STATS-PY — Statistical Learning with Python** · Clase 49 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=Uo19ST0IEZI)

## Resumen

La clase presenta la regresión por componentes principales (PCR), que primero resume las variables predictoras con componentes principales de máxima varianza y después ajusta mínimos cuadrados sobre ellos. Compara ese enfoque con partial least squares, que elige las direcciones de forma supervisada, y lo relaciona con ridge regression. Cierra con la idea de que estos métodos sirven cuando hay muchas variables y pocas observaciones.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Componentes principales (principal components), Regresión por componentes principales (PCR), Partial least squares (PLS), Varianza máxima y direcciones no correlacionadas, Compromiso sesgo-varianza (bias-variance tradeoff), Número de componentes M, Validación cruzada (cross-validation), Error cuadrático medio de test (test MSE), Relación entre PCR y ridge regression, Alta dimensionalidad (muchas variables, pocas observaciones)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Uo19ST0IEZI) | **Introducción a la regresión por componentes principales** | Se presenta PCR como un procedimiento de dos pasos: obtener componentes principales y luego aplicar mínimos cuadrados sobre ellos. |
| [00:32](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=32s) | **Definición de componentes principales** | El primer componente es la combinación lineal de variables con mayor varianza, y los siguientes son las combinaciones de máxima varianza no correlacionadas con los anteriores. |
| [01:04](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=64s) | **Ejemplo en 2D con población y gasto publicitario** | Con dos variables de 100 ciudades se muestra que pocos componentes pueden capturar la mayor parte de la variación de los datos. |
| [02:42](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=162s) | **Geometría: dirección de máxima dispersión y distancias mínimas** | El primer componente es la recta que maximiza la dispersión de los puntos proyectados y, a la vez, minimiza la suma de distancias cuadradas a ella. |
| [04:18](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=258s) | **El primer componente como predictor resumido** | Se propone usar el primer componente en lugar de las variables originales para predecir la respuesta, porque resume bien ambas variables. |
| [05:53](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=353s) | **Sesgo, varianza y MSE según el número de componentes** | Con más componentes baja el sesgo y sube la varianza, y el MSE muestra una forma de U con un mínimo en un número intermedio de componentes. |
| [07:29](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=449s) | **Supuesto de que la alta varianza implica relación con y** | Se discute por qué elegir componentes solo por varianza de los predictores puede fallar, y se argumenta que en datos observacionales lo medido suele ser relevante. |
| [09:33](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=573s) | **Elegir M mediante validación cruzada** | Se recomienda estimar el error de test con validación cruzada para seleccionar el número de componentes M. |
| [11:08](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=668s) | **Resultado decepcionante en el dataset Credit** | La validación cruzada elige M cercano a p, es decir, mínimos cuadrados comunes, por lo que PCR no mejora sobre la regresión lineal clásica en ese caso. |
| [11:41](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=701s) | **Partial least squares: componentes supervisados** | PLS construye los componentes Z1 a Zm usando también la respuesta y, a diferencia de PCR, que los obtiene sin mirar y. |
| [13:14](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=794s) | **Cómo se calcula PLS y su ganancia práctica** | Se explica que el primer componente de PLS es proporcional a la correlación entre y y X, pero en la práctica su ventaja sobre PCR suele ser pequeña. |
| [14:16](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=856s) | **Conexión entre PCR, PLS y ridge regression** | PCR puede verse como una versión discreta de ridge regression, que encoge las variables de forma continua en lugar de por saltos. |
| [14:47](https://www.youtube.com/watch?v=Uo19ST0IEZI&t=887s) | **Cierre: selección de modelos con muchas variables** | Se concluye que estos métodos son útiles cuando hay muchas variables y pocas observaciones, porque mínimos cuadrados sobreajustaría en esos casos. |
