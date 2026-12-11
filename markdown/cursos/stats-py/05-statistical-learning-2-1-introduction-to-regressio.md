# Statistical Learning: 2.1 Introduction to Regression Models

**STATS-PY — Statistical Learning with Python** · Clase 5 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=ox0cKk7h4o0)

## Resumen

El video introduce los modelos estadísticos de regresión con un ejemplo de ventas según el gasto en TV, radio y diario. Define la notación Y = f(X) + ε, la función de regresión como esperanza condicional y el error irreducible frente al reducible. Cierra mostrando cómo estimar f con promedios locales (vecinos más cercanos) y sus límites en dimensiones altas.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** regresión lineal, función de regresión, esperanza condicional, error irreducible, error reducible, pérdida cuadrática, estimador f̂, nearest neighbor, promedio local, maldición de la dimensionalidad, predictores y respuesta

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ox0cKk7h4o0) | **Ventas según gasto en TV, radio y diario** | Se presentan datos de ventas de una campaña de marketing y la tendencia que muestra cada medio publicitario. |
| [01:03](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=63s) | **Notación: respuesta, predictores y error** | Se define Y como respuesta, X1, X2, X3 como predictores en forma vectorial y el modelo Y = f(X) + ε. |
| [02:34](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=154s) | **Para qué sirve un modelo: predecir y explicar** | Un buen f permite predecir Y en nuevos puntos y entender qué predictores son importantes y cómo afectan a Y. |
| [03:39](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=219s) | **Función ideal f y promedio condicional** | Se muestra que, para cada X, la mejor predicción es el promedio de las Y con ese valor, es decir E[Y \| X = x]. |
| [05:47](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=347s) | **Función de regresión con vectores X** | La función de regresión se extiende a varios predictores y se ilustra con un caso bidimensional de X sobre un plano. |
| [07:20](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=440s) | **Pérdida cuadrática y predictor óptimo** | La función de regresión minimiza el error cuadrático medio, y los errores que quedan forman el error irreducible ε. |
| [08:24](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=504s) | **Descomposición del error esperado** | El error de predicción se separa en la varianza de ε (irreducible) y la diferencia al cuadrado entre f̂ y f (reducible). |
| [08:56](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=536s) | **Puntos faltantes: no hay datos exactos en X=4** | Con datos reales puede no haber observaciones en un valor exacto de X, así que el promedio condicional no se puede calcular directamente. |
| [09:59](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=599s) | **Vecinos más cercanos y promedio local** | Se usa un vecindario alrededor de x para promediar las Y, y al deslizarlo se traza una curva que estima f. |
| [11:03](https://www.youtube.com/watch?v=ox0cKk7h4o0&t=663s) | **Límites del promedio local en dimensiones altas** | La estimación es razonable pero imperfecta por el ancho de la ventana, y el método pierde eficacia cuando crece la cantidad de dimensiones. |
