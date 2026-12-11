# Lecture 4: Neural Networks and Backpropagation

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 4 de 18 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=25zD5qJHYsk)

## Resumen

Clase de Stanford CS231N que repasa funciones de pérdida y optimización, y luego introduce las redes neuronales fully connected con funciones de activación. Explica en detalle backpropagation mediante grafos computacionales, gradientes locales y upstream, y su extensión a vectores, matrices y Jacobianos.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** backpropagation, grafo computacional, chain rule, gradiente local y upstream, funciones de activación, ReLU, redes fully connected (MLP), regularización, hinge loss, Jacobiano, gradient descent, compuertas add/mul/max

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=25zD5qJHYsk) | **Introducción y por qué importa backpropagation** | Se presenta la clase como la base de todos los algoritmos que se verán durante el curso. |
| [01:06](https://www.youtube.com/watch?v=25zD5qJHYsk&t=66s) | **Repaso: funciones de pérdida y hinge loss** | Se repasa el scoring lineal con softmax y regularización, y se introduce la hinge loss como alternativa que no convierte scores en probabilidades. |
| [05:02](https://www.youtube.com/watch?v=25zD5qJHYsk&t=302s) | **Repaso de optimización y gradient descent** | Se recuerdan el loss landscape, gradientes numéricos y analíticos, mini batches, SGD con Momentum, RMSProp, Adam y learning rate scheduling. |
| [09:47](https://www.youtube.com/watch?v=25zD5qJHYsk&t=587s) | **De clasificadores lineales a redes de dos capas** | Se define la red de dos capas con capa oculta y la no linealidad max entre transformaciones lineales, con ejemplos de separabilidad no lineal y templates. |
| [17:19](https://www.youtube.com/watch?v=25zD5qJHYsk&t=1039s) | **Funciones de activación y sus variantes** | Se explica por qué hace falta la no linealidad y se comparan ReLU, Leaky ReLU, ELU, GeLU, SiLU, sigmoid y Tanh, con sus problemas de dead neurons y vanishing gradients. |
| [22:04](https://www.youtube.com/watch?v=25zD5qJHYsk&t=1324s) | **Preguntas sobre elección de activaciones** | Se discute que la elección de la activación es mayormente empírica y qué propiedades comparten estas funciones. |
| [26:23](https://www.youtube.com/watch?v=25zD5qJHYsk&t=1583s) | **Implementación en Python y capacidad de la red** | Se muestra una red de dos capas en menos de 20 líneas y cómo más neuronas aumentan la capacidad y el riesgo de overfitting. |
| [30:39](https://www.youtube.com/watch?v=25zD5qJHYsk&t=1839s) | **Regularización vs. tamaño de la red** | En preguntas se aclara el efecto de lambda y por qué conviene usar una red más grande y ajustar la regularización en lugar del tamaño. |
| [35:33](https://www.youtube.com/watch?v=25zD5qJHYsk&t=2133s) | **Inspiración biológica de las neuronas** | Se compara de forma laxa la neurona biológica con la neurona artificial y se advierte sobre las analogías con el cerebro. |
| [38:49](https://www.youtube.com/watch?v=25zD5qJHYsk&t=2329s) | **Motivación de los grafos computacionales** | Se arma el esquema completo de scoring, loss y regularizador, y se muestra por qué derivar a mano es tedioso e inviable para funciones complejas. |
| [43:44](https://www.youtube.com/watch?v=25zD5qJHYsk&t=2624s) | **Ejemplo simple de backpropagation con chain rule** | Se resuelve f(x,y,z)=(x+y)z con forward y backward pass, introduciendo gradientes local, upstream y downstream. |
| [52:58](https://www.youtube.com/watch?v=25zD5qJHYsk&t=3178s) | **Intuición del backprop y ejemplo con sigmoid** | Se explica para qué se propagan los gradientes y se calcula un ejemplo más complejo, que luego se agrupa en un nodo sigmoid. |
| [1:00:55](https://www.youtube.com/watch?v=25zD5qJHYsk&t=3655s) | **Patrones de compuertas e implementación modular** | Se resumen los comportamientos de add, multiply, copy y max, y cómo se implementan con APIs forward/backward como en PyTorch. |
| [1:04:40](https://www.youtube.com/watch?v=25zD5qJHYsk&t=3880s) | **Backprop con vectores y Jacobianos** | Se extiende el cálculo a vectores, Jacobianos y el caso de ReLU como matriz diagonal dispersa. |
| [1:11:18](https://www.youtube.com/watch?v=25zD5qJHYsk&t=4278s) | **Matrices, multiplicación y cierre** | Se muestra por qué el Jacobiano completo es inviable en memoria, se derivan los gradientes de la multiplicación de matrices y se anticipan las CNNs. |
