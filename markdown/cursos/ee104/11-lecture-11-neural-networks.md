# Lecture 11 - neural networks

**EE104 — Introduction to Machine Learning** · Clase 11 de 19 · 37 min · [Ver en YouTube](https://www.youtube.com/watch?v=NUUfXaGl5Lg)

## Resumen

La clase introduce las redes neuronales feedforward como predictores no lineales organizados en capas, donde cada capa combina una transformación afín con una función de activación. Explica el significado de pesos, sesgos y profundidad, cómo se entrenan mediante riesgo empírico regularizado y cómo se implementan en Julia con Flux. Cierra con la idea de feature engineering automático y con el uso de redes preentrenadas como extractores de features.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** red neuronal feedforward, composición de capas, activación z_i por capa, pesos y sesgos (bias), función de activación no lineal, ReLU y sigmoide, profundidad (depth) de la red, feature engineering automático, riesgo empírico regularizado, regularización L1 y pruning, entrenamiento iterativo aproximado, redes preentrenadas y fine-tuning de la última capa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NUUfXaGl5Lg) | **Red neuronal como predictor no lineal y feature engineering** | Se presenta la red como predictor no lineal con forma por capas que aprende automáticamente las features, junto con sus costos: muchos parámetros, entrenamiento lento y poca interpretabilidad. |
| [02:50](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=170s) | **Red feedforward como composición de funciones por capas** | Se define la red feedforward como composición de funciones g_1, g_2, g_3 y se introducen las activaciones z_i de cada capa, con su dimensión d_i. |
| [06:06](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=366s) | **Cada capa: función afín seguida de activación** | Se explica que cada capa aplica una función afín con matriz Theta_i y luego una activación escalar h aplicada elemento a elemento, usando la notación de alpha y beta. |
| [11:36](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=696s) | **Neuronas, sesgos y pesos de entrada** | Se describe una neurona individual como función de las entradas, con sesgos (bias) que son los términos constantes y pesos que son los coeficientes de entrada. |
| [13:11](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=791s) | **Necesidad de activaciones no lineales: ReLU y sigmoide** | Se argumenta que sin no linealidad varias capas colapsan en una sola capa afín, y se presentan ReLU y la función sigmoide como las activaciones más usadas. |
| [15:21](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=921s) | **Representación en grafo y ejemplo con pesos aleatorios** | Se dibuja la red como grafo donde las aristas son pesos y los nodos son activaciones, y se muestra cómo se leen las dimensiones de Theta en una red de dos entradas y una salida. |
| [18:42](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=1122s) | **Capas ocultas, capa de salida y profundidad de la red** | Se definen capas ocultas y capa de salida, se justifica usar identidad como activación de salida en regresión y se explica que la profundidad (depth) da lugar al término deep learning. |
| [20:52](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=1252s) | **Riesgo empírico regularizado, pruning y entrenamiento aproximado** | Se plantea el entrenamiento como minimización del riesgo empírico regularizado sin regularizar los sesgos, se menciona el pruning con L1 y se explica que no hay solución exacta, por lo que se usan métodos iterativos que encuentran óptimos locales. |
| [23:39](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=1419s) | **Ejemplo de regresión 2D y validación del ajuste** | Se muestra una red entrenada con unos 100 puntos en dos dimensiones y se aclara que la única forma de evaluar el ajuste es mediante validación. |
| [24:43](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=1483s) | **Implementación de la red y entrenamiento en Julia con Flux** | Se revisa el código en Flux: definición de capas Dense con ReLU, composición con chain, acceso a los parámetros b y w, regularización, función train y cálculo del RMSE sobre predicciones. |
| [31:53](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=1913s) | **Feature engineering manual frente a mapeos aprendidos** | Se comparan los mapeos hechos a mano, con pocos o ningún parámetro e interpretables, con las capas de la red, que tienen muchos parámetros aprendidos por el entrenamiento. |
| [34:07](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=2047s) | **Redes preentrenadas y reentrenamiento de la última capa** | Se explica cómo reutilizar una red entrenada para otra tarea, congelando sus parámetros y entrenando solo la última capa o usando sus salidas ocultas como features. |
| [36:12](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=2172s) | **Ejemplos de preentrenamiento: VGG16 y Word2Vec** | Se mencionan VGG16 para imágenes y Word2Vec para palabras en inglés como redes preentrenadas usadas como mapas de features. |
| [36:47](https://www.youtube.com/watch?v=NUUfXaGl5Lg&t=2207s) | **Resumen: costos, interpretabilidad y feature engineering automático** | Se resume que las redes necesitan muchos datos y tiempo, no son interpretables pero rinden mejor que otros métodos en muchos problemas, y que funcionan como feature engineering automático. |
