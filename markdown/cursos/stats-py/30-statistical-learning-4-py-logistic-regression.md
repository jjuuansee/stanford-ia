# Statistical Learning: 4.Py Logistic Regression

**STATS-PY — Statistical Learning with Python** · Clase 30 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=wOGBlLLuc4I)

## Resumen

La clase es el lab del capítulo 4 de Statistical Learning con Python y arranca presentando el dataset de mercado de acciones, cuyo objetivo es predecir si el precio sube o baja. Se ajusta una regresión logística con statsmodels, se evalúa con una matriz de confusión y después se compara el error de entrenamiento con el de test usando un split temporal.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** regresión logística, GLM binomial, lag returns, matriz de confusión, accuracy, umbral de probabilidad, split temporal train/test, error de entrenamiento vs. error de test, bias-variance trade-off, LDA, QDA, Naive Bayes y KNN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wOGBlLLuc4I) | **Presentación del lab y del dataset de mercado** | Se introduce el capítulo 4 sobre clasificación y el objetivo de predecir la dirección del precio de una acción. |
| [00:32](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=32s) | **Imports y cambios en los paquetes** | Se repasan los imports de ISLP y scikit-learn y se advierte que estas librerías cambian seguido. |
| [01:06](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=66s) | **Errata y foro para reportar errores** | Se explica dónde reportar errores del código y dónde revisar la errata del libro. |
| [01:36](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=96s) | **Clasificadores de scikit-learn y patrón de fit** | Se mencionan LDA, QDA, Gaussian Naive Bayes y KNN, y se señala que el ajuste sigue el mismo patrón en sklearn. |
| [02:08](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=128s) | **Variables del dataset: dirección y lag returns** | Se describe la variable Direction binaria, los cinco lag returns y el volumen normalizado. |
| [02:40](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=160s) | **Matriz de correlación y tendencia del volumen** | Se analiza la correlación entre variables y se explica que el volumen sube con el tiempo porque se opera más cada año. |
| [04:12](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=252s) | **Regresión logística con GLM binomial** | Se ajusta una regresión logística con el GLM de statsmodels usando la familia binomial, a diferencia del OLS del capítulo 3. |
| [05:14](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=314s) | **Significancia de coeficientes y dificultad de predecir mercados** | Se interpretan los p-values y los coeficientes, y se concluye que ningún predictor es fuerte, lo que refleja lo difícil que es predecir el mercado. |
| [05:45](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=345s) | **Probabilidades predichas y umbral de 50%** | Se obtienen las probabilidades predichas de subida y se convierten en etiquetas usando un umbral de 0.5. |
| [06:46](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=406s) | **Matriz de confusión y accuracy cercano al 52%** | Se arma la matriz de confusión con la función de ISLP, se calcula el accuracy y se discute que un 52% sea una ventaja en finanzas. |
| [08:20](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=500s) | **Error de entrenamiento y split temporal** | Se explica que el error de entrenamiento es optimista y se separa el dataset en train (hasta 2005) y test (período posterior) respetando el orden temporal. |
| [09:56](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=596s) | **Accuracy en test: peor que el azar** | Se evalúan las predicciones sobre el conjunto de test con un design matrix nuevo y el accuracy da cerca del 48%, apenas por debajo del azar. |
| [10:28](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=628s) | **Modelo más simple con dos lags y bias-variance** | Se prueba un modelo con solo dos lags para reducir la varianza, lo que lleva el accuracy de test a cerca del 56%. |
| [11:29](https://www.youtube.com/watch?v=wOGBlLLuc4I&t=689s) | **Predicciones hacia adelante con nuevos lags** | Se muestra cómo calcular probabilidades predichas para días futuros a partir de lags observados. |
