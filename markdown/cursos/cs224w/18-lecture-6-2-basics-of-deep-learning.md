# Lecture 6.2 - Basics of Deep Learning

**CS224W — Machine Learning with Graphs** · Clase 18 de 60 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=tutlI9YzJ2g)

## Resumen

La clase presenta una introducción rápida al deep learning: el aprendizaje supervisado planteado como un problema de optimización, con funciones de pérdida como L2 y cross entropy, y el entrenamiento mediante gradient descent y SGD. Explica cómo se calculan los gradientes con backpropagation y la regla de la cadena, y por qué hacen falta las no linealidades para construir un perceptrón multicapa, como base para estudiar graph neural networks en las próximas clases.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** aprendizaje supervisado como optimización, función de pérdida (loss), L2 loss, cross entropy, one-hot encoding, softmax, gradient descent, learning rate, stochastic gradient descent (SGD), minibatch, iteración y epoch, backpropagation y regla de la cadena, perceptrón multicapa y no linealidades

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tutlI9YzJ2g) | **Plan de la clase: deep learning y GNNs** | Se anuncian los tres temas de la clase: bases de redes neuronales, deep learning para grafos y las arquitecturas GCN y GraphSAGE. |
| [01:04](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=64s) | **Aprendizaje supervisado como problema de optimización** | Se define el aprendizaje supervisado como encontrar una función f que mapee entradas x (vectores, secuencias, imágenes, grafos o nodos) a etiquetas y. |
| [02:06](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=126s) | **Parámetros del modelo y pérdida L2 para regresión** | Se explica que f está parametrizada por Theta, que la pérdida mide la discrepancia entre predicción y valor real, y se ejemplifica con la L2 loss en regresión. |
| [04:41](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=281s) | **Cross entropy, one-hot encoding y pérdida total** | Se muestra la clasificación multiclase con one-hot encoding, softmax y cross entropy, y cómo la pérdida total suma las pérdidas de todos los ejemplos de entrenamiento. |
| [08:20](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=500s) | **Gradient descent: gradiente y dirección de descenso** | Se explica que el gradiente indica la dirección de mayor crecimiento de la pérdida, por lo que se actualizan los parámetros en sentido opuesto, controlados por el learning rate. |
| [12:36](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=756s) | **Criterio de parada y costo del gradiente completo** | Se discute parar el entrenamiento cuando deja de mejorar el validation set y por qué calcular el gradiente exacto exige recorrer todo el dataset, algo costoso con datos masivos. |
| [14:41](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=881s) | **SGD, minibatch, iteración y epoch** | Se introduce SGD con minibatches como estimador insesgado del gradiente completo y se definen batch size, iteración y epoch con un ejemplo numérico. |
| [16:52](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=1012s) | **Del cálculo manual de gradientes a backpropagation** | Se contrasta el cálculo de gradientes a mano con los frameworks de deep learning, que los calculan automáticamente usando backpropagation. |
| [18:58](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=1138s) | **Gradientes de modelos lineales: vectores y matrices** | Se derivan los gradientes de f = Wx con W como vector (salida escalar) o como matriz de pesos (salida vectorial), trabajando las derivadas componente por componente. |
| [21:05](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=1265s) | **Regla de la cadena y backpropagation en dos capas** | Se aplica la regla de la cadena a una red lineal de dos capas, haciendo forward pass y luego backward pass para obtener los gradientes respecto de W1 y W2. |
| [25:43](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=1543s) | **No linealidades y perceptrón multicapa (MLP)** | Se muestra que componer capas lineales no gana expresividad, y que al agregar ReLU o sigmoid se obtiene un MLP capaz de modelar funciones más complejas, optimizado con SGD. |
| [28:20](https://www.youtube.com/watch?v=tutlI9YzJ2g&t=1700s) | **Resumen del pipeline de entrenamiento y transición a GNNs** | Se resume el ciclo: minibatch, forward pass, cálculo de la pérdida, backward pass y actualización con SGD, y se anuncia que la siguiente parte trata sobre graph neural networks. |
