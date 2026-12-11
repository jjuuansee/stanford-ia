# Lecture 4: Learning III

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 4 de 20 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=89NND-Ca0yY)

## Resumen

Clase de Stanford CS221 que hace la transición a PyTorch y avanza hacia el aprendizaje no lineal. Se explica por qué los modelos lineales no alcanzan, cómo los feature maps y las activaciones no lineales (ReLU) llevan a los MLPs y redes profundas, y se repasan los trucos para entrenarlas: residual connections, layer norm, initialization y SGD.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** PyTorch tensors, requires_grad y detach, training loop, feature map, ReLU, multilayer perceptron, dead neurons, vanishing/exploding gradients, residual connections, layer norm, Xavier initialization, stochastic gradient descent

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=89NND-Ca0yY) | **Agenda y transición de NumPy a PyTorch** | Se presenta la agenda de la clase y se motiva el pasaje de la librería de computation graph hecha a mano a PyTorch o Jax. |
| [02:11](https://www.youtube.com/watch?v=89NND-Ca0yY&t=131s) | **Tensors de PyTorch como nodos del grafo** | Se compara el grafo propio con torch.tensor, requires_grad y backward, destacando la evaluación eager y que los tensors son nodos y no solo valores. |
| [07:27](https://www.youtube.com/watch?v=89NND-Ca0yY&t=447s) | **detach y torch.no_grad** | Se muestra cómo cortar el grafo con detach y evitar el cómputo de gradientes con torch.no_grad, por ejemplo en inferencia. |
| [13:39](https://www.youtube.com/watch?v=89NND-Ca0yY&t=819s) | **Modelo lineal, loss y optimizer en PyTorch** | Se arma un clasificador lineal con nn.Linear, cross-entropy y SGD, y se distingue loss.backward de optimizer.step. |
| [18:07](https://www.youtube.com/watch?v=89NND-Ca0yY&t=1087s) | **El training loop completo** | Se recorre el loop de entrenamiento (forward, zero_grad, backward, step), se monitorea la loss y se resume el menú de modelo, loss y optimizer. |
| [26:39](https://www.youtube.com/watch?v=89NND-Ca0yY&t=1599s) | **Límites de lo lineal y feature maps** | Se muestra que un clasificador cuadrático es lineal en un espacio de features no lineal, lo que permite resolver problemas no lineales con código lineal. |
| [34:21](https://www.youtube.com/watch?v=89NND-Ca0yY&t=2061s) | **Red de dos capas y el problema de la linealidad** | Se aprende el feature map con una red de dos capas, pero se ve que sin no linealidad colapsa a un clasificador lineal por la asociatividad del producto de matrices. |
| [40:15](https://www.youtube.com/watch?v=89NND-Ca0yY&t=2415s) | **Activaciones no lineales y ReLU** | Se introduce la ReLU para obtener un MLP verdaderamente expresivo y se discuten las dead neurons y los gradientes cercanos a cero. |
| [48:20](https://www.youtube.com/watch?v=89NND-Ca0yY&t=2900s) | **Redes profundas y features abstractas** | Se apilan varios MLPs y se explica la intuición de que cada capa aprende features más abstractas, como en visión por computadora. |
| [52:03](https://www.youtube.com/watch?v=89NND-Ca0yY&t=3123s) | **Vanishing y exploding gradients** | Con un ejemplo escalar se ve cómo multiplicar muchas capas hace que los gradientes tiendan a cero o explotan. |
| [55:18](https://www.youtube.com/watch?v=89NND-Ca0yY&t=3318s) | **Residual connections** | Se explica cómo sumar la entrada a la salida de cada capa crea un camino para que fluya el gradiente y mejora el entrenamiento. |
| [59:00](https://www.youtube.com/watch?v=89NND-Ca0yY&t=3540s) | **Layer normalization** | Se estandarizan las activaciones con media y desvío, con epsilon y parámetros aprendibles, para mantener las magnitudes controladas. |
| [1:02:44](https://www.youtube.com/watch?v=89NND-Ca0yY&t=3764s) | **Initialization de los pesos** | Se muestra que dividir por la raíz de la dimensión de entrada (Xavier initialization) evita activaciones demasiado grandes o chicas. |
| [1:05:55](https://www.youtube.com/watch?v=89NND-Ca0yY&t=3955s) | **SGD, mini-batches y Adam** | Se compara gradient descent con stochastic gradient descent usando mini-batches y permutaciones por epoch, y se menciona Adam como reemplazo directo. |
| [1:10:34](https://www.youtube.com/watch?v=89NND-Ca0yY&t=4234s) | **Resumen de la clase** | Se repasan PyTorch, las capas no lineales y los trucos para entrenar redes profundas de forma estable. |
