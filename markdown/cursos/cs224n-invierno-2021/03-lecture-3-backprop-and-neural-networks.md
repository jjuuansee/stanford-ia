# Lecture 3 - Backprop and Neural Networks

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 3 de 23 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=X0Jw4kgaFlg)

## Resumen

Clase de CS224N sobre la matemática detrás del entrenamiento de redes neuronales. Se trabaja con un ejemplo de named entity recognition, se derivan gradientes a mano con cálculo matricial y se explica el algoritmo de backpropagation sobre grafos computacionales, con un chequeo numérico de gradientes al final.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** backpropagation, regla de la cadena, Jacobiano, convención de forma (shape convention), gradiente local y upstream gradient, grafo computacional, forward propagation, named entity recognition, ventana de word vectors, stochastic gradient descent, diferenciación automática, diferencias finitas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=X0Jw4kgaFlg) | **Logística: entregas, assignment 2 y próximas clases** | Se recuerda la entrega del assignment 1, se anuncia el assignment 2 y se mencionan los materiales de apoyo, la clase de dependency parsing y el tutorial de PyTorch. |
| [05:15](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=315s) | **Named entity recognition con una ventana de word vectors** | Se presenta NER como tarea de ejemplo y se describe un clasificador simple que concatena word vectors de una ventana, aplica una capa oculta y una logística. |
| [10:30](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=630s) | **Objetivo del entrenamiento: SGD sobre parámetros y embeddings** | Se define la pérdida del clasificador y la actualización por gradiente descendente estocástico, que modifica tanto los pesos como los word vectors. |
| [13:15](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=795s) | **Cálculo matricial: derivadas, gradientes y Jacobianos** | Se repasan derivadas de una variable, gradientes y Jacobianos para funciones de vectores y matrices, y cómo se combinan con la regla de la cadena. |
| [26:42](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=1602s) | **Gradiente de la score respecto de b** | Se descompone la red en funciones simples, se aplica la regla de la cadena con Jacobianos y se introduce el error local delta para calcular ds/db. |
| [35:39](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=2139s) | **Gradiente respecto de W y convención de forma** | Se reutiliza delta para calcular ds/dW y se explica por qué los gradientes se expresan con la misma forma que los parámetros para poder aplicar SGD. |
| [46:45](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=2805s) | **Backpropagation y grafos computacionales** | Se introduce backpropagation como aplicación eficiente de la regla de la cadena sobre grafos, con forward propagation para calcular valores y backward para enviar gradientes. |
| [54:17](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=3257s) | **Ejemplo numérico de backprop con suma, max y producto** | Se evalúa f(x,y,z) = (x+y)·max(y,z) paso a paso y se interpreta cómo la suma distribuye, el max enruta y el producto intercambia gradientes. |
| [1:04:41](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=3881s) | **Reutilizar derivadas y orden topológico del grafo** | Se explica por qué hay que evitar cálculos repetidos al obtener varios gradientes y cómo el algoritmo recorre el grafo en orden topológico y en orden inverso. |
| [1:12:22](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=4342s) | **Diferenciación automática y frameworks como PyTorch** | Se compara la diferenciación simbólica con la automática, se menciona la historia de Theano y se describe cómo los frameworks automatizan el backward con derivadas locales escritas a mano. |
| [1:17:10](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=4630s) | **Chequeo de gradientes con diferencias finitas** | Se muestra cómo verificar gradientes con una aproximación numérica de dos lados, con sus ventajas para depurar y sus límites por el costo computacional. |
| [1:19:50](https://www.youtube.com/watch?v=X0Jw4kgaFlg&t=4790s) | **Cierre: backprop, frameworks y redes recurrentes** | Se resume que backpropagation aplica la regla de la cadena en el grafo, se sugiere aprender los detalles aunque los frameworks lo hagan solos y se anticipan los problemas de gradiente en modelos recurrentes. |
