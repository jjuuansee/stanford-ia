# Supervised learning setup, LMS · Lecture 2

**CS229 — Machine Learning (Primavera 2022)** · Clase 2 de 19 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=gqKaVgQxEJ0)

## Resumen

Stanford CS229 (primavera 2022), clase 2: el profesor presenta la logística de las tres primeras clases y el plan del bloque. Después arma el marco de aprendizaje supervisado y muestra la regresión lineal con notación vectorial, la función de costo de mínimos cuadrados y el gradient descent con sus variantes batch, stochastic y mini-batch.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Aprendizaje supervisado, Hipótesis h, Training set, Generalización a ejemplos nuevos, Regresión vs clasificación, Regresión lineal, Notación vectorial y matriz de diseño, Función de costo de mínimos cuadrados, Gradient descent, Learning rate, Batch vs stochastic gradient descent, Mini-batch, Overfitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gqKaVgQxEJ0) | **Logística: preguntas en Ed y materiales** | El profesor explica cómo hacer preguntas por el hilo de Ed y qué materiales (notas y template) están disponibles para seguir la clase. |
| [02:12](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=132s) | **Plan del bloque: de regresión a exponential family** | Presenta la hoja de ruta de las tres clases, que va de la regresión lineal a la clasificación y a la familia exponencial, con SGD como algoritmo central. |
| [05:17](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=317s) | **Aprendizaje supervisado: función h y ejemplos** | Define el marco de aprendizaje supervisado como una función h de X a Y, con ejemplos de imágenes, texto y precios de casas. |
| [07:54](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=474s) | **Training set y qué significa un buen h** | Introduce el training set de pares (xi, yi) y discute distintas nociones de error para medir qué es un buen modelo. |
| [11:00](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=660s) | **Generalización: predecir ejemplos nuevos** | Explica que el objetivo es predecir sobre x e y nuevos tomados de una población, no solo interpolar los datos de entrenamiento. |
| [13:35](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=815s) | **Regresión vs clasificación según el tipo de y** | Distingue clasificación (y discreta, con clases enumeradas) de regresión (y continua) y anticipa que la clasificación se verá en la clase siguiente. |
| [14:06](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=846s) | **Exploración del dataset de precios de casas** | Muestra el dataset Ames de precios de casas, graficando precio contra superficie y cantidad de dormitorios, y remarca la importancia de mirar los datos. |
| [17:18](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=1038s) | **Modelo lineal, notación vectorial y matriz de diseño** | Escribe el modelo lineal con x0 = 1 para absorber el término independiente, arma los vectores de features y la matriz X de diseño. |
| [25:13](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=1513s) | **Función de costo de mínimos cuadrados** | Define el costo J(theta) como suma de errores cuadrados con factor 1/2 y explica que lo que importa es el theta que lo minimiza. |
| [32:03](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=1923s) | **Gradient descent: idea, paso y learning rate** | Describe el método de bajar por el gradiente con un learning rate, comenta los riesgos de los pasos grandes o chicos y de los mínimos locales y saddle points. |
| [39:58](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=2398s) | **Derivada del costo y regla de actualización** | Calcula la derivada parcial del costo, obtiene el término de error por xj y escribe la regla de actualización de theta en forma vectorial. |
| [46:51](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=2811s) | **Convergencia, inicialización y sobreajuste en la práctica** | Discute el criterio de parada en machine learning moderno, la inicialización de los parámetros y el overfitting, junto con ejemplos de modelos muy grandes. |
| [54:37](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=3277s) | **Batch vs stochastic vs mini-batch gradient descent** | Compara usar todo el dataset por paso, un solo ejemplo o un mini-batch, con sus tradeoffs de costo computacional y ruido en el gradiente. |
| [58:20](https://www.youtube.com/watch?v=gqKaVgQxEJ0&t=3500s) | **Mini-batch: por qué funciona y cierre** | Explica por qué el mini-batch converge pese al ruido gracias a datos redundantes, y cierra con un resumen del modelo lineal, SGD y las normal equations. |
