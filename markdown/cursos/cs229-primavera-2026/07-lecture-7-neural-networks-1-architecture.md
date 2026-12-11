# Lecture 7: Neural Networks 1 (Architecture)

**CS229 — Machine Learning (Primavera 2026)** · Clase 7 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=fRM41w9jzQo)

## Resumen

Primera de dos clases de Stanford CS229 sobre deep learning en el contexto de aprendizaje supervisado. Se plantea el marco general para modelos no lineales (loss, cross entropy, SGD) y luego se definen las redes neuronales: neuronas con ReLU, capas, activaciones, MLP, residual connections, layer norm/RMS norm y una breve mención a las CNNs. La backpropagation queda para la próxima clase.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Modelos no lineales en los parámetros, Cross entropy loss y softmax, Logits, Stochastic gradient descent, Mini-batch, Mínimos locales en alta dimensión, ReLU y funciones de activación, Capas y matrices de pesos, MLP, Residual connections, Layer norm y RMS norm, Convolutional networks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fRM41w9jzQo) | **Introducción y plan de las dos clases** | Se presenta el objetivo de introducir deep learning en supervised learning, el uso del pizarrón y el temario: framework, redes neuronales y backpropagation. |
| [02:11](https://www.youtube.com/watch?v=fRM41w9jzQo&t=131s) | **Qué es un modelo no lineal** | Se repasa la notación del modelo lineal y se explica por qué la no linealidad que importa es la de los parámetros, no la de los datos. |
| [07:56](https://www.youtube.com/watch?v=fRM41w9jzQo&t=476s) | **Framework de supervised learning: regresión** | Se define el dataset, el modelo h theta y la loss de mean squared error promediada sobre los ejemplos. |
| [10:37](https://www.youtube.com/watch?v=fRM41w9jzQo&t=637s) | **Clasificación multiclase, softmax y cross entropy** | Se definen los logits, la probabilidad con softmax y la negative log likelihood como cross entropy loss, con preguntas sobre su nombre y el vínculo con la loss gaussiana. |
| [20:18](https://www.youtube.com/watch?v=fRM41w9jzQo&t=1218s) | **Gradient descent y stochastic gradient descent** | Se comparan gradient descent y SGD, mostrando que el gradiente de un ejemplo es en promedio el gradiente total y por qué conviene por costo computacional. |
| [27:49](https://www.youtube.com/watch?v=fRM41w9jzQo&t=1669s) | **Mínimos locales en funciones no convexas** | Discusión sobre si SGD ayuda a escapar de mínimos locales y por qué en alta dimensión hay pocos mínimos locales malos. |
| [32:36](https://www.youtube.com/watch?v=fRM41w9jzQo&t=1956s) | **Mini-batches y preguntas pendientes** | Se introduce el SGD con batches por la utilización de GPU y se plantean las dos preguntas: cómo definir h theta y cómo calcular gradientes (backpropagation). |
| [36:18](https://www.youtube.com/watch?v=fRM41w9jzQo&t=2178s) | **Motivación: ReLU y modelo 1D** | Con el ejemplo de precios de casas se motiva un modelo no lineal basado en max(wx+b, 0), la ReLU, como primera red neuronal de una dimensión. |
| [42:10](https://www.youtube.com/watch?v=fRM41w9jzQo&t=2530s) | **Neuronas y red de dos capas** | Se generaliza a entradas de alta dimensión, se arman varias neuronas con features intermedias y se define una red de dos capas con pesos y biases. |
| [50:57](https://www.youtube.com/watch?v=fRM41w9jzQo&t=3057s) | **Notación matricial y conteo de parámetros** | Se reescribe la capa como ReLU(Wx+b) con matrices y se cuenta el número de parámetros. |
| [54:53](https://www.youtube.com/watch?v=fRM41w9jzQo&t=3293s) | **Funciones de activación** | Se presentan sigmoid, tanh, leaky ReLU y GELU como alternativas a la ReLU. |
| [58:12](https://www.youtube.com/watch?v=fRM41w9jzQo&t=3492s) | **Composición de capas, dimensiones y MLP** | Se compone la red capa por capa, se explica la compatibilidad de dimensiones y el concepto de MLP. |
| [1:05:08](https://www.youtube.com/watch?v=fRM41w9jzQo&t=3908s) | **Residual connections y ResNet** | Se define el residual block, la intuición de modelar solo la diferencia y las explicaciones desde la optimización. |
| [1:11:59](https://www.youtube.com/watch?v=fRM41w9jzQo&t=4319s) | **Layer norm y RMS norm** | Se explican la normalización con parámetros entrenables beta y gamma, la variante RMS norm y la invariancia a escala que estabiliza el entrenamiento. |
| [1:19:15](https://www.youtube.com/watch?v=fRM41w9jzQo&t=4755s) | **Convolutional networks (breve)** | Se menciona que una convolución equivale a una matriz Toeplitz con parámetros compartidos y que hoy se usa menos que los transformers. |
