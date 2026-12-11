# Statistical Learning: 2.4 Classification

**STATS-PY — Statistical Learning with Python** · Clase 8 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=BMJQ3LQ_QKU)

## Resumen

El video introduce la clasificación como un problema de respuesta cualitativa, en el que se busca un clasificador C(X) que asigne una clase a nuevas observaciones. Define el clasificador óptimo de Bayes, muestra cómo estimar las probabilidades condicionales con vecinos más cercanos (KNN) en una y dos dimensiones, y analiza el efecto del parámetro K en la frontera de decisión y el error. Cierra anticipando otros métodos del curso, como support vector machines, regresión logística y análisis discriminante lineal.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Respuesta cualitativa, Clasificador C(X), Probabilidad condicional P(Y=k|X=x), Clasificador óptimo de Bayes, Frontera de decisión de Bayes, Vecinos más cercanos (KNN), Parámetro K, Tasa de error de clasificación, Maldición de la dimensionalidad, Sesgo y complejidad del modelo, Conjunto de validación, Regresión logística, Support vector machines, Análisis discriminante lineal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BMJQ3LQ_QKU) | **Respuesta cualitativa y objetivos de la clasificación** | Se presenta la diferencia entre respuesta cuantitativa y cualitativa, con ejemplos como spam/ham y dígitos, y se fijan los objetivos: construir C(X), medir la incertidumbre y entender el rol de los predictores. |
| [01:03](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=63s) | **Simulación de datos con respuesta binaria 0 y 1** | Se arma un ejemplo simulado con una sola X e Y binaria, donde la curva negra muestra la probabilidad real de un 1 en el modelo que generó los datos. |
| [02:53](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=173s) | **Probabilidades condicionales y clasificador de Bayes** | Se definen las probabilidades condicionales P_k(x) y se explica que el clasificador óptimo elige la clase con mayor probabilidad condicional en cada punto. |
| [04:33](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=273s) | **Estimación de probabilidades con vecinos cercanos en una dimensión** | Como no se pueden calcular las probabilidades exactas, se estiman con las proporciones de clases dentro de una vecindad de datos cercanos. |
| [05:39](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=339s) | **KNN en múltiples dimensiones y maldición de la dimensionalidad** | El método de vecindades se generaliza a varias dimensiones, pero en dimensiones altas las vecindades dejan de ser locales y el enfoque se degrada. |
| [06:40](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=400s) | **Tasa de error de clasificación y clasificador óptimo** | Se define el error de clasificación como la proporción de errores sobre un conjunto de test, y se explica que el clasificador de Bayes comete el menor error posible. |
| [08:19](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=499s) | **Modelos estructurados para clasificador y probabilidades** | Se introduce que más adelante el curso verá modelos estructurados como SVM, regresión logística y modelos aditivos, y que modelar probabilidades es más difícil que construir el clasificador. |
| [09:22](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=562s) | **Frontera de decisión de Bayes en dos dimensiones** | Con el caso simulado en dos dimensiones se muestra la frontera de decisión verdadera, la línea donde las probabilidades de ambas clases son iguales. |
| [10:23](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=623s) | **KNN con K=10 en dos dimensiones** | Se estima la frontera con las 10 observaciones más cercanas a cada punto, y se obtiene una curva algo irregular pero bastante cercana a la frontera real. |
| [10:56](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=656s) | **Caso K=1: frontera irregular y pequeñas islas** | Con K=1 la frontera es lineal por tramos y muy irregular, con islas alrededor de puntos aislados, porque cada punto se clasifica según su vecino más cercano. |
| [12:29](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=749s) | **Caso K=100: frontera suave y el rol de K** | Con K grande la frontera se suaviza y pierde los detalles de la frontera real, por lo que K es un parámetro de ajuste que hay que elegir. |
| [13:35](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=815s) | **Error de entrenamiento y test según el valor de K** | Se muestra que el error de entrenamiento baja hasta llegar a cero con K=1, mientras que el error de test tiene forma de U y se elige K con un conjunto de validación. |
| [14:38](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=878s) | **KNN como herramienta poderosa para clasificar** | Se destaca que KNN suele dar muy buenos resultados en problemas de clasificación, como en el reconocimiento de dígitos manuscritos, donde compite con los demás métodos. |
| [15:12](https://www.youtube.com/watch?v=BMJQ3LQ_QKU&t=912s) | **Próximos métodos: SVM, regresión logística y LDA** | Se anuncia que el resto del curso cubrirá support vector machines, distintas formas de regresión logística y análisis discriminante lineal. |
