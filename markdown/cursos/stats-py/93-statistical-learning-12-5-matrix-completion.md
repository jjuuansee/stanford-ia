# Statistical Learning: 12.5 Matrix Completion

**STATS-PY — Statistical Learning with Python** · Clase 93 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=MYKb5KcI55s)

## Resumen

Explica el problema de los valores faltantes en matrices de datos y cómo rellenarlos (imputar) con matrix completion usando componentes principales. Lo ilustra con sistemas de recomendación, el Netflix Prize y un ejemplo con el dataset USArrests, y muestra cómo elegir el número de componentes con un esquema tipo validación.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** matrix completion, valores faltantes (NA), imputación por la media, missing at random (MAR), sistemas de recomendación, componentes principales (PCA), aproximación matricial de rango M, algoritmo iterativo de imputación, selección de M con valores ocultos, softImpute

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MYKb5KcI55s) | **Valores faltantes y limitaciones de la imputación por media** | Se presenta el problema de las matrices con NA, por qué molestan a muchos métodos y por qué la imputación por media ignora las correlaciones entre variables y exige supuestos de missingness. |
| [01:36](https://www.youtube.com/watch?v=MYKb5KcI55s&t=96s) | **Sistemas de recomendación y el Netflix Prize** | Se muestra una matriz de ratings de clientes y películas, muy dispersa, y la historia del concurso de Netflix de 2005, cuyo primer paso es el método que se va a explicar. |
| [04:48](https://www.youtube.com/watch?v=MYKb5KcI55s&t=288s) | **PCA como aproximación matricial de bajo rango** | Se interpreta PCA como la mejor aproximación de la matriz X por el producto de dos matrices A y B de rango M, con su ambigüedad de escala. |
| [06:57](https://www.youtube.com/watch?v=MYKb5KcI55s&t=417s) | **Extender la aproximación a datos con faltantes** | El criterio de suma de cuadrados se restringe a los pares observados, y las matrices A y B completas permiten estimar los valores faltantes y recuperar los componentes. |
| [08:31](https://www.youtube.com/watch?v=MYKb5KcI55s&t=511s) | **Por qué funciona: correlaciones entre clientes y películas** | Se explica que la imputación aprovecha correlaciones como una regresión entre columnas, y que se explotan a la vez similitudes entre clientes y entre películas. |
| [10:37](https://www.youtube.com/watch?v=MYKb5KcI55s&t=637s) | **Algoritmo iterativo de componentes principales** | Se describe el procedimiento: partir de una matriz completada con medias, calcular PCA, reemplazar los faltantes por las nuevas estimaciones y repetir hasta que el objetivo se estabilice. |
| [12:21](https://www.youtube.com/watch?v=MYKb5KcI55s&t=741s) | **Ejemplo con USArrests: faltantes simulados** | Se oculta al azar un valor por estado en el dataset USArrests, se imputa con M igual a 1 y se compara el valor imputado con el original, logrando una correlación de 0.63. |
| [14:28](https://www.youtube.com/watch?v=MYKb5KcI55s&t=868s) | **Elegir M con valores conocidos ocultos** | Se explica que M se elige ocultando elementos observados adicionales y midiendo qué tan bien se recuperan, en un esquema similar al de validación y a una curva de cross-validation. |
| [15:33](https://www.youtube.com/watch?v=MYKb5KcI55s&t=933s) | **softImpute y cierre del tema** | Se menciona el paquete softImpute de R, que maneja problemas de escala tipo Netflix, y se cierra el tema de matrix completion. |
