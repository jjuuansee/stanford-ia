# Lecture 10 - Deep learning - I

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 10 de 23 · 1 h 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=mpJ2bFF6o8s)

## Resumen

La clase repasa los métodos bayesianos paramétricos y los procesos gaussianos de la clase anterior, y después introduce las redes neuronales como forma de aprender features automáticamente. Explica la arquitectura fully connected, la notación matricial y el algoritmo de backpropagation, derivado con la regla de la cadena.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** métodos bayesianos paramétricos, posterior predictive distribution, procesos gaussianos (GP), features aprendidas vs. feature maps diseñados, neurona como regresión logística, funciones de activación (sigmoid, tanh, ReLU), no linealidad y profundidad, fully connected network, hiperparámetros y cross-validation, inicialización aleatoria y ruptura de simetría, backpropagation y regla de la cadena, Jacobianos y producto externo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mpJ2bFF6o8s) | **Repaso de métodos bayesianos paramétricos** | Se recuerda el enfoque bayesiano con prior, likelihood y posterior, y por qué la posterior predictiva promedia modelos. |
| [04:49](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=289s) | **Procesos gaussianos como prior sobre funciones** | Se presenta el GP como extensión infinita de una gaussiana multivariada, con propiedades de normalización, marginalización y condicionamiento. |
| [10:09](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=609s) | **Posterior predictiva de GP y dudas sobre overfitting** | Se deriva la predicción de GP por condicionamiento y se responde una pregunta sobre si los métodos bayesianos hacen overfitting. |
| [11:44](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=704s) | **Motivación: features aprendidas en lugar de diseñadas** | Se contrasta el diseño manual de feature maps con redes que aprenden tanto el modelo como las features. |
| [14:58](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=898s) | **Regresión logística vista como neurona** | Se reinterpreta la regresión logística como un nodo con pesos, sesgo, z = w·x + b y activación g(z). |
| [20:58](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=1258s) | **Capas ocultas y profundidad de la red** | Se apilan neuronas en paralelo y en cascada, definiendo capas de entrada, ocultas y de salida. |
| [27:32](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=1652s) | **Bloques, activaciones y gradiente por capa** | Se describe la red como bloques encadenados y se plantea que el entrenamiento calcula el gradiente de la pérdida respecto de cada peso y sesgo. |
| [31:15](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=1875s) | **Notación de pesos, sesgos y activaciones por capa** | Se fija la notación con superíndices por capa, matrices W, vectores b, z y a, y la forma vectorial con dimensiones. |
| [48:27](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=2907s) | **No linealidad y activaciones comunes** | Se muestra que sin una g no lineal la red colapsa a un modelo lineal, y se presentan sigmoid, tanh y ReLU. |
| [55:59](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=3359s) | **Redes fully connected e hiperparámetros** | Se define la arquitectura fully connected y se explica que profundidad, ancho y activación se eligen como hiperparámetros con cross-validation. |
| [1:05:36](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=3936s) | **Forward pass, pérdida y regla de actualización** | Se escribe el forward pass hasta y hat, la pérdida logística y la regla de gradiente descendente por matriz de pesos y sesgo. |
| [1:13:25](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=4405s) | **Inicialización aleatoria y ruptura de simetría** | Se explica por qué inicializar en cero hace que todas las neuronas aprendan lo mismo y se presentan esquemas como Xavier. |
| [1:21:08](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=4868s) | **Algoritmo de entrenamiento y grafo de computación** | Se resume el loop de entrenamiento con mini-batches y se dibuja el grafo de computación con operaciones y vectores intermedios. |
| [1:31:17](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=5477s) | **Gradiente de la pérdida respecto de W2** | Se aplica la regla de la cadena para obtener la derivada de la pérdida respecto de W2, llegando a a3 − y en la última capa. |
| [1:40:03](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=6003s) | **Cadena de Jacobianos y producto externo** | Se muestra que las derivadas se componen como Jacobianos alternados de W y diagonales de g', y que el gradiente de cada peso es un producto externo de vectores. |
| [1:54:21](https://www.youtube.com/watch?v=mpJ2bFF6o8s&t=6861s) | **Reutilización de cálculos y cierre** | Se explica que backpropagation reutiliza los productos calculados desde la última capa hacia atrás, y se cierra la clase. |
