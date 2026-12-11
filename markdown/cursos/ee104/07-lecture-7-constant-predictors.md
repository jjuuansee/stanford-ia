# Lecture 7 - constant predictors

**EE104 — Introduction to Machine Learning** · Clase 7 de 19 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=opjG0pQi_yo)

## Resumen

La clase estudia el predictor constante, el caso más simple de regresión lineal con una única feature igual a uno, y muestra cómo la elección de la función de pérdida determina el resultado de minimizar el riesgo empírico. Introduce la convexidad y sus condiciones de optimalidad, y deriva que la pérdida cuadrática da la media, la absoluta la mediana y la absoluta inclinada los cuantiles, además de analizar la pérdida fraccional.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** predictor constante, riesgo empírico (ERM), función de pérdida, pérdida cuadrática y media, pérdida absoluta y mediana, pérdida absoluta inclinada (tilted), cuantiles, funciones convexas, condición de optimalidad (gradiente igual a cero), derivadas laterales, pérdida fraccional, outliers: media vs. mediana

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=opjG0pQi_yo) | **Predictor constante como caso más simple** | Se define el predictor constante, que ignora x y devuelve siempre el mismo valor Theta, interpretado como regresión lineal con feature igual a uno. |
| [02:16](https://www.youtube.com/watch?v=opjG0pQi_yo&t=136s) | **Funciones de pérdida y riesgo empírico** | Se repasan las pérdidas cuadrática, absoluta y fraccional, y se plantea elegir Theta minimizando el promedio de la pérdida sobre los datos. |
| [04:24](https://www.youtube.com/watch?v=opjG0pQi_yo&t=264s) | **Definición de función convexa** | Se explica la desigualdad de convexidad mediante combinaciones convexas y se interpreta geométricamente con segmentos sobre la gráfica. |
| [08:50](https://www.youtube.com/watch?v=opjG0pQi_yo&t=530s) | **Convexidad: curvatura y funciones no diferenciables** | Se relaciona la convexidad con la segunda derivada y la monotonía de la primera, y se muestra que una función puede ser convexa aunque tenga quiebres. |
| [11:14](https://www.youtube.com/watch?v=opjG0pQi_yo&t=674s) | **Condición de optimalidad y derivadas laterales** | Para funciones convexas, el gradiente igual a cero da el mínimo global, y en puntos de no diferenciabilidad se usan las derivadas laterales izquierda y derecha. |
| [16:07](https://www.youtube.com/watch?v=opjG0pQi_yo&t=967s) | **Convexidad del riesgo empírico** | Se justifica que el riesgo empírico es convexo en Theta porque la suma y el escalado positivo preservan la convexidad, lo que permite caracterizar el mínimo. |
| [17:41](https://www.youtube.com/watch?v=opjG0pQi_yo&t=1061s) | **Pérdida cuadrática: el óptimo es la media** | Derivando el error cuadrático medio se obtiene que el mejor predictor constante es el promedio de los datos y que el error resultante es la varianza. |
| [19:57](https://www.youtube.com/watch?v=opjG0pQi_yo&t=1197s) | **Pérdida absoluta: el óptimo es la mediana** | Se introduce la pérdida absoluta, cuyo riesgo es lineal por tramos, y se define la mediana para casos con cantidad par e impar de datos. |
| [26:01](https://www.youtube.com/watch?v=opjG0pQi_yo&t=1561s) | **Demostración de que la mediana minimiza el riesgo** | Se caracteriza la mediana con los conteos n1 y n2 de datos menores y mayores a Theta, y se muestra la equivalencia con el minimizador del riesgo absoluto. |
| [32:04](https://www.youtube.com/watch?v=opjG0pQi_yo&t=1924s) | **Pérdida absoluta inclinada y su asimetría** | Se define la función tilted absolute con parámetro tau, que penaliza distinto la sobreestimación y la subestimación según tau sea menor o mayor que un medio. |
| [37:04](https://www.youtube.com/watch?v=opjG0pQi_yo&t=2224s) | **Definición de cuantiles y ejemplos numéricos** | Se define el cuantil tau con conteos de datos menores e iguales a Theta, se nombran cuartiles, deciles y percentiles, y se ilustra con un conjunto de cinco datos. |
| [40:23](https://www.youtube.com/watch?v=opjG0pQi_yo&t=2423s) | **El cuantil minimiza el riesgo inclinado** | Se muestra que Theta minimiza el riesgo con pérdida inclinada si y solo si es un cuantil tau, usando derivadas laterales como en el caso de la mediana. |
| [43:47](https://www.youtube.com/watch?v=opjG0pQi_yo&t=2627s) | **Pérdida fraccional y la media fraccional** | Se presenta la pérdida fraccional como error porcentual simétrico en escala logarítmica, que es convexa, y se define el minimizador como media fraccional. |
| [48:03](https://www.youtube.com/watch?v=opjG0pQi_yo&t=2883s) | **Cálculo del óptimo para la pérdida fraccional** | Como el riesgo es convexo, se busca el intervalo entre datos donde la derivada cruza cero y se despeja Theta con la fórmula correspondiente. |
| [49:09](https://www.youtube.com/watch?v=opjG0pQi_yo&t=2949s) | **Resumen de predictores según la pérdida** | Se resume que la pérdida cuadrática da la media, la absoluta la mediana y la inclinada los cuantiles, enfatizando la interpretación por sobre la álgebra. |
| [50:13](https://www.youtube.com/watch?v=opjG0pQi_yo&t=3013s) | **Sensibilidad a outliers: mediana frente a media** | Se destaca que la mediana es poco sensible a valores atípicos, a diferencia de la media, y que la pérdida inclinada sirve cuando interesa sobreestimar o subestimar. |
