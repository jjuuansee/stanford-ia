# Lecture 8 - Data Splits, Models & Cross-Validation

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 8 de 21 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=rjbkWSTjHzM)

## Resumen

El profesor Andrew Ng explica bias y variance como clave para diagnosticar y mejorar algoritmos de aprendizaje, junto con regularización. Después presenta cómo separar los datos en train, dev y test, y cómo elegir modelos con hold-out cross-validation y k-fold cross-validation. Cierra con feature selection mediante forward search.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** bias, variance, underfitting, overfitting, regularización L2, parámetro lambda, estimación MAP, split train/dev/test, hold-out cross-validation, k-fold cross-validation, leave-one-out, forward search para feature selection

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:03](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=3s) | **Introducción: bias y variance como objetivo de la clase** | Se presenta el objetivo de la clase, que es entender bias y variance como un concepto fácil de entender pero difícil de dominar. |
| [02:10](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=130s) | **Logística: entregas y sección del viernes** | Se recuerdan las fechas de entrega del Problem Set 1 y 2 y se anuncia que la parte matemática de la teoría se verá en la sección del viernes. |
| [04:51](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=291s) | **Underfitting y overfitting con ejemplos de precios de casas** | Con el ejemplo de precios de casas se comparan un ajuste lineal, uno cuadrático y un polinomio de quinto grado, asociados a high bias y high variance. |
| [10:12](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=612s) | **Bias y variance en problemas de clasificación** | Se muestra que el mismo fenómeno aparece en clasificación binaria con logistic regression y features polinomiales o SVM con kernels. |
| [12:52](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=772s) | **Regularización: penalidad L2 en regresión y clasificación** | Se introduce el término de regularización lambda por la norma de theta al cuadrado, se explica cómo controla el sobreajuste y se aplica tanto a linear regression como a logistic regression. |
| [19:21](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=1161s) | **Por qué SVM no sobreajusta y regularización por parámetro** | Se explica que minimizar la norma de w, es decir maximizar el margen, limita la complejidad aunque el espacio de features sea infinito, y se discute por qué no conviene una lambda por cada parámetro ni la normalización de features. |
| [29:00](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=1740s) | **Regularización como estimación MAP desde la visión bayesiana** | Se muestra que asumir un prior gaussiano sobre theta lleva a la misma regularización, comparando la visión frecuentista con la bayesiana. |
| [37:41](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=2261s) | **Complejidad del modelo, lambda y curvas de error** | Se analiza cómo el error de entrenamiento baja con la complejidad mientras el error de generalización forma una curva en U, y cómo lambda se comporta de forma similar. |
| [40:57](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=2457s) | **Selección de modelo con train, dev y test** | Se explica por qué elegir el modelo con el error de entrenamiento lleva a sobreajuste, cómo usar el dev set para seleccionar y por qué reportar el dev set está sesgado. |
| [53:33](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=3213s) | **Tamaño de los splits según el tamaño del dataset** | Se comparan las reglas clásicas de 70/30 o 60/20/20 con los splits de 90/5/5 o 98/1/1 para datasets muy grandes, según la diferencia de performance que se quiera detectar. |
| [58:22](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=3502s) | **Hold-out cross-validation y uso correcto del test set** | Se define hold-out cross-validation, se aclara que dev y cross-validation set son casi lo mismo y que el test set no debe usarse para tomar decisiones. |
| [1:02:02](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=3722s) | **Pocos datos: k-fold cross-validation y leave-one-out** | Cuando hay pocos ejemplos se usa k-fold CV, típicamente con k igual a 10, para aprovechar mejor los datos, y leave-one-out cuando el dataset es muy chico. |
| [1:11:50](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=4310s) | **Preguntas: varianza de estimaciones, deep learning y distribuciones distintas** | Se responde si se puede medir la varianza entre los k resultados, si k-fold sirve para deep learning, cómo promediar errores y cómo conviene muestrear cuando train y test vienen de distribuciones distintas. |
| [1:17:15](https://www.youtube.com/watch?v=rjbkWSTjHzM&t=4635s) | **Feature selection con forward search** | Se describe la selección de features como caso particular de selección de modelo, empezando desde un conjunto vacío y agregando de a una la feature que más mejora el dev set. |
