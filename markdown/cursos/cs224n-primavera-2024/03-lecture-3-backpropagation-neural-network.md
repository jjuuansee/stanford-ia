# Lecture 3 - Backpropagation, Neural Network

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 3 de 23 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=HnliVHU2g9U)

## Resumen

Clase de CS224N sobre los fundamentos matemáticos de las redes neuronales. Explica por qué hacen falta las funciones de activación no lineales, cómo se calculan los gradientes con cálculo matricial y Jacobianos, y cómo el algoritmo de backpropagation los automatiza con grafos computacionales.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** backpropagation, regla de la cadena, Jacobiano, cálculo matricial, funciones de activación, ReLU, no linealidad, forward pass y backward pass, grafo computacional, gradient checking, convención de forma (shape convention), gradiente descendente estocástico

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HnliVHU2g9U) | **Logística: assignments, PyTorch y lecturas** | Se repasan los objetivos del assignment 2 (dependency parsing y primer uso de PyTorch), el tutorial del viernes y las lecturas sugeridas de matrix calculus. |
| [03:16](https://www.youtube.com/watch?v=HnliVHU2g9U&t=196s) | **De regresión logística a capas de neuronas** | Se conecta la regresión logística con las redes en capas: cada capa calcula Wx + b y luego aplica una no linealidad, y las representaciones intermedias se aprenden solas. |
| [07:27](https://www.youtube.com/watch?v=HnliVHU2g9U&t=447s) | **Funciones de activación: de threshold a ReLU** | Se recorre la historia de las activaciones, desde el threshold de los 1940 hasta sigmoid, tanh, ReLU, leaky ReLU y swish/gelu, y por qué importan los slopes para el aprendizaje basado en gradientes. |
| [14:54](https://www.youtube.com/watch?v=HnliVHU2g9U&t=894s) | **Por qué necesitamos no linealidades** | Se explica que varias multiplicaciones de matrices sin activaciones colapsan en una sola transformación lineal, por lo que las no linealidades son necesarias para aproximar funciones complejas. |
| [17:01](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1021s) | **Gradient-based learning y plan de la clase** | Se presenta el SGD como la regla de actualización basada en gradientes y se anuncia que la clase combina el cálculo a mano con el algoritmo de backpropagation. |
| [18:34](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1114s) | **Cálculo matricial, derivadas y Jacobianos** | Se repasan la derivada de una variable, la idea de que el cálculo multivariable es igual pero con matrices, el Jacobiano y la regla de la cadena aplicada como producto de Jacobianos. |
| [27:28](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1648s) | **Jacobianos de activaciones y de Wx + b** | Se calculan los Jacobianos de una activación elemento a elemento (diagonal), de la capa lineal respecto de x (W) y de b (identidad), y del producto punto uᵀh. |
| [37:31](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2251s) | **Gradientes de la puntuación respecto de b y W** | Se aplica la regla de la cadena a s = uᵀf(Wx + b) para obtener ds/db y ds/dW, y se identifica el término compartido delta que se reutiliza. |
| [44:52](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2692s) | **Convención de forma para los gradientes** | Se explica la diferencia entre la forma Jacobiana y la convención de forma, que mantiene los gradientes con la misma forma que los parámetros para poder restarlos en SGD, y el resultado ds/dW = δᵀxᵀ. |
| [50:18](https://www.youtube.com/watch?v=HnliVHU2g9U&t=3018s) | **Backpropagation como grafo computacional** | Se presenta el forward pass como cálculo sobre un grafo y el backward pass como propagación del gradiente, multiplicando el gradiente upstream por el gradiente local en cada nodo. |
| [58:24](https://www.youtube.com/watch?v=HnliVHU2g9U&t=3504s) | **Ejemplo numérico y reglas de gradientes en nodos** | Se resuelve f(x,y,z) = (x+y)·max(y,z) paso a paso y se muestra cómo suma, max y multiplicación distribuyen o enrutan los gradientes, incluida la suma de gradientes en ramas divergentes. |
| [1:01:36](https://www.youtube.com/watch?v=HnliVHU2g9U&t=3696s) | **Eficiencia, grafos generales y autodiff** | Se muestra que reutilizar cómputo compartido da complejidad similar a la del forward pass, se generaliza a cualquier DAG con orden topológico y se comparan autodiff simbólico (Theano) con los frameworks actuales. |
| [1:08:25](https://www.youtube.com/watch?v=HnliVHU2g9U&t=4105s) | **Gradient checking numérico** | Se explica cómo verificar gradientes con diferencias finitas centradas usando un h pequeño, por qué es útil para depurar y por qué es demasiado lento para entrenar. |
| [1:11:07](https://www.youtube.com/watch?v=HnliVHU2g9U&t=4267s) | **Cierre: backprop y frameworks modernos** | Se resume que backpropagation es la regla de la cadena aplicada eficientemente, que los frameworks automatizan el cálculo de gradientes y que entender el mecanismo ayuda con problemas como exploding y vanishing gradients. |
