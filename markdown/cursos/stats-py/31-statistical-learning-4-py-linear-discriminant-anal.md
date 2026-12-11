# Statistical Learning: 4.Py Linear Discriminant Analysis (LDA)

**STATS-PY — Statistical Learning with Python** · Clase 31 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=9pfRgzM1oCQ)

## Resumen

El video introduce la forma de trabajar de scikit-learn con clasificadores: se crea el objeto, se ajusta con fit y se predice con predict. Después compara LDA, QDA y Naive Bayes sobre datos financieros, revisando sus parámetros, la matriz de confusión y el efecto de cambiar el umbral de probabilidad. Cierra anunciando el próximo clasificador, k-nearest neighbors.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** LinearDiscriminantAnalysis (LDA), QuadraticDiscriminantAnalysis (QDA), Naive Bayes, API de scikit-learn: fit y predict, Matriz de covarianza común, Matriz de covarianza por clase, Función discriminante, Matriz de confusión, Umbral de probabilidad de clase, Covarianza diagonal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9pfRgzM1oCQ) | **Patrón de scikit-learn y ajuste de LDA** | Se explica cómo se crea un estimador en scikit-learn, se ajusta con fit sobre los datos de entrenamiento sin intercepto y se advierte sobre la covarianza no invertible. |
| [01:06](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=66s) | **Parámetros estimados del modelo LDA** | Se revisan la covarianza común, las medias por clase, las etiquetas y la matriz de scalings que define la función discriminante. |
| [02:39](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=159s) | **Predicción y matriz de confusión con LDA** | Se usa el método predict sobre el conjunto de test y se arma la matriz de confusión con las mismas etiquetas de prueba. |
| [03:43](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=223s) | **Cambiar el umbral de probabilidad de clase** | Se muestra que el umbral de 50% puede modificarse sobre el vector de probabilidades, lo que afecta los errores fuera de la diagonal y la precisión final. |
| [05:20](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=320s) | **QDA con covarianza específica por clase** | Se ajusta QDA de forma casi idéntica a LDA, se explica que su función discriminante es cuadrática y se evalúa con la matriz de confusión, logrando cerca de 60% de precisión. |
| [07:28](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=448s) | **Naive Bayes como versión restringida de QDA** | Se presenta Naive Bayes como un QDA con covarianzas diagonales, con menos parámetros, y se examinan sus atributos de varianza por clase. |
| [09:39](https://www.youtube.com/watch?v=9pfRgzM1oCQ&t=579s) | **Cierre del análisis discriminante y transición a KNN** | Se comparan los resultados de los métodos discriminantes, con Naive Bayes cerca de 59% de precisión, y se anuncia que lo próximo es k-nearest neighbors. |
