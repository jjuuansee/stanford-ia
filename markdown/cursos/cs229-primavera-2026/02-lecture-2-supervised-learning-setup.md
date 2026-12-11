# Lecture 2: Supervised Learning Setup

**CS229 — Machine Learning (Primavera 2026)** · Clase 2 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=cmNIMjPYdgM)

## Resumen

Primera clase de supervised learning del curso: se define el setup (hipótesis, training set, generalización), se presenta regresión lineal con least squares y se resuelve con batch gradient descent y SGD con minibatches. Cierra derivando las normal equations con notación matricial y comentarios sobre batch size, step size y la mirada práctica de machine learning versus estadística.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** hipótesis, training set, generalización, regresión vs clasificación, regresión lineal, least squares, empirical risk minimization, gradient descent, stochastic gradient descent, minibatch, step size (learning rate), normal equations

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cmNIMjPYdgM) | **Introducción y plan de la clase** | El profesor se presenta, explica el estilo con slides y notas del curso, y adelanta los temas: linear regression, batch y stochastic gradient descent y normal equations. |
| [05:51](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=351s) | **Setup de supervised learning** | Se define la hipótesis como función de X a Y, el training set de pares (x, y), la idea de generalizar y la distinción entre regresión y clasificación. |
| [10:31](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=631s) | **Dataset de viviendas y modelo lineal** | Con el Ames Housing Dataset se plantea la hipótesis lineal (afín) sobre el tamaño del lote y cómo ajustar una recta minimizando el error. |
| [17:47](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=1067s) | **Más features y notación vectorial** | Se agregan features como los dormitorios, se introduce la convención x0 = 1, el vector de parámetros theta y la notación n y d. |
| [23:36](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=1416s) | **Least squares y preguntas sobre la loss** | Se define la función de costo J(theta) como suma de errores al cuadrado y se discute por qué el cuadrado, el factor 1/2 y la optimización continua. |
| [30:21](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=1821s) | **Resumen y mirada del entrenamiento a escala** | Se recapitula la hipótesis lineal y el supuesto de que el training set refleja el mundo real, y se conecta la optimización de la loss con backprop y los modelos grandes. |
| [33:59](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=2039s) | **Gradient descent y step size** | Se deriva la regla de actualización con el gradiente, se explica el learning rate y qué pasa si es muy chico o muy grande. |
| [42:16](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=2536s) | **Stochastic gradient descent y minibatches** | Se presenta SGD como algoritmo simple que escala a datasets enormes, usando una muestra aleatoria (minibatch) en cada iteración. |
| [46:59](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=2819s) | **Muestreo con o sin reemplazo y batch size** | Se debaten el shuffle versus muestreo con reemplazo, cómo elegir el batch size, la sorpresa de que batches grandes generalicen mejor y el rol de la memoria de la GPU. |
| [56:24](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=3384s) | **Step size adaptativo y schedules** | Se discuten el step size por batch, los optimizadores adaptativos como Adam, los schedules tipo cosine y la utilización de GPU en producción. |
| [1:05:39](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=3939s) | **Comparación visual GD vs SGD y cierre** | Un gráfico de curvas de nivel muestra cómo SGD rebota alrededor del óptimo, y se resumen las ideas sobre cuándo parar el entrenamiento y las diferencias con la estadística. |
| [1:10:49](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=4249s) | **Normal equations y álgebra lineal** | Se deriva la solución cerrada de least squares con la matriz de diseño, se discute la invertibilidad de X^T X, el null space y la positividad semidefinida, y se adelanta la clasificación de la próxima clase. |
