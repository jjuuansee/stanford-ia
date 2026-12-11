# Lecture 14 - Boolean classification

**EE104 — Introduction to Machine Learning** · Clase 14 de 19 · 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=MT91YDjIQcg)

## Resumen

La clase introduce la clasificación booleana, donde las etiquetas se codifican como ±1 y se usa regularized empirical risk minimization con distintas funciones de pérdida. Se comparan la pérdida ideal de Neyman-Pearson, sus sustitutas convexas (logística, hinge, sigmoid) y los clasificadores que resultan, y se cierra con un caso práctico de predicción de lluvia en Australia.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** clasificación booleana, embedding de etiquetas en ±1, regularized empirical risk minimization, métrica Neyman-Pearson con kappa, pérdida de Neyman-Pearson, pérdida logística, hinge loss, regularización L2, support vector machine, regresión logística, curva ROC, predicción de lluvia con regresión logística

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MT91YDjIQcg) | **Repaso: embedding ±1 y métrica Neyman-Pearson** | Se recuerda que las etiquetas booleanas se embeben como ±1, que se usa ERM regularizado y que la métrica Neyman-Pearson con kappa pondera falsos negativos y falsos positivos. |
| [01:08](https://www.youtube.com/watch?v=MT91YDjIQcg&t=68s) | **Forma de las funciones de pérdida booleanas** | Como y solo toma dos valores, la pérdida se reduce a dos funciones de y hat, una para cada clase, que se construyen a partir de una penalidad p y un factor kappa. |
| [06:48](https://www.youtube.com/watch?v=MT91YDjIQcg&t=408s) | **Square loss y sus limitaciones** | Se analiza la pérdida cuadrática, que es fácil de optimizar por mínimos cuadrados, pero penaliza predicciones correctas con valores de y hat muy grandes en la dirección equivocada. |
| [09:35](https://www.youtube.com/watch?v=MT91YDjIQcg&t=575s) | **Pérdida ideal de Neyman-Pearson y su dificultad** | La pérdida de Neyman-Pearson iguala la métrica deseada, pero tiene discontinuidades y derivada cero en casi todo punto, lo que impide optimizarla con métodos basados en gradiente. |
| [13:31](https://www.youtube.com/watch?v=MT91YDjIQcg&t=811s) | **Por qué usar pérdidas convexas y suaves** | Se explica que conviene reemplazar la pérdida de Neyman-Pearson por funciones convexas y diferenciables, porque los problemas convexos se resuelven de forma eficiente. |
| [14:01](https://www.youtube.com/watch?v=MT91YDjIQcg&t=841s) | **Sigmoid, logística, hinge y Huber-logística** | Se presentan la pérdida sigmoid como aproximación suave de Neyman-Pearson, la logística (convexa y diferenciable), la hinge loss y una pérdida propia que combina Huber con logística. |
| [18:28](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1108s) | **Nombres de los clasificadores según pérdida y regularizador** | Se definen least squares classifier, regresión logística y support vector machine según la combinación de pérdida y regularizador usada. |
| [19:01](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1141s) | **Comparación empírica de pérdidas en un ejemplo de juguete** | En un dataset sintético, la pérdida logística y la cuadrática dan tasas de error casi iguales (16% y 15%), y la diferencia solo se decide por validación. |
| [21:13](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1273s) | **SVM con datos perfectamente separables y margen** | Con clases linealmente separables, el SVM elige el theta de menor norma que mantiene pérdida cero, lo que define un margen cuyo ancho es 1/\|\|theta\|\|; es un caso poco frecuente en la práctica. |
| [26:35](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1595s) | **Dataset de lluvia en Australia y limpieza** | Se presenta el dataset diario de 44 estaciones meteorológicas de 2007 a 2017, con unos 142.000 registros, y se eliminan los registros con campos faltantes, quedando unos 112.000. |
| [29:13](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1753s) | **Campos del dataset y tipos de variables** | Se describen las variables numéricas de temperatura, viento, humedad y presión medidas a las 9:00 y 15:00, y las categóricas como ubicación, dirección del viento y lluvia del día. |
| [30:49](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1849s) | **Exploración visual de una muestra de datos** | Se grafica una muestra aleatoria del 2% comparando temperaturas mínima y máxima, y presión y temperatura de la tarde, coloreando los días con lluvia al día siguiente. |
| [31:51](https://www.youtube.com/watch?v=MT91YDjIQcg&t=1911s) | **Embedding de features y dimensión final de x** | Las variables numéricas se usan tal cual, la dirección del viento se codifica en one-hot y la lluvia del día como ±1; ubicación y fecha se descartan porque no mejoraban la validación, dando x de 62 dimensiones. |
| [33:25](https://www.youtube.com/watch?v=MT91YDjIQcg&t=2005s) | **Entrenamiento logístico con regularización fija** | Se entrena un predictor lineal con pérdida logística y regularización L2 con lambda muy chico (10^-5) sobre un split 80/20, porque el error de train y test son casi idénticos. |
| [34:31](https://www.youtube.com/watch?v=MT91YDjIQcg&t=2071s) | **Curva ROC y comparación con predictor trivial** | El punto de mínima probabilidad de error da alrededor de 16%, mejor que el 22% de un predictor que siempre dice que no llueve, aunque el modelo lineal parece el máximo alcanzable. |
| [36:44](https://www.youtube.com/watch?v=MT91YDjIQcg&t=2204s) | **Parámetros theta y features relevantes** | Se interpretan los coeficientes: la diferencia de presión entre las 9:00 y las 15:00 es el predictor más fuerte, en línea con el conocimiento meteorológico de que la caída de presión anticipa tormentas. |
| [39:26](https://www.youtube.com/watch?v=MT91YDjIQcg&t=2366s) | **Reentrenamiento con seis features y cierre** | Usando solo seis variables el error de test queda en unos 16.5%, casi igual que con todas, y se plantea que modelos más complejos como redes neuronales o feature engineering podrían mejorar el resultado. |
| [40:33](https://www.youtube.com/watch?v=MT91YDjIQcg&t=2433s) | **Adelanto: clasificación multiclase y sus pérdidas** | Se anuncia que la siguiente sección tratará clasificación con más de dos clases y las pérdidas apropiadas para ese caso. |
