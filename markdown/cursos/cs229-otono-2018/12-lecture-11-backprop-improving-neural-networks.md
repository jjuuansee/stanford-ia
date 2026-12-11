# Lecture 11 - Backprop & Improving Neural Networks

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 12 de 21 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=zUazLXZZA2U)

## Resumen

La clase retoma las redes neuronales a partir de la regresión logística vista como una neurona y del forward propagation. Deriva paso a paso los gradientes de la función de costo con la regla de la cadena y analiza las formas de las matrices. Luego presenta técnicas prácticas para que una red entrene bien: funciones de activación, normalización, inicialización, mini-batch gradient descent y momentum.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Regresión logística como neurona, Forward propagation, Función de costo y pérdida logística (binary cross-entropy), Regla de la cadena para backpropagation, Análisis de shapes de matrices, Caching de activaciones, Funciones de activación: sigmoid, ReLU y tanh, Normalización de entradas, Vanishing y exploding gradients, Inicialización de pesos (Xavier, He), Mini-batch gradient descent, Momentum

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zUazLXZZA2U) | **Anuncio y repaso de la clase anterior** | Se presenta la encuesta de mitad de cuatrimestre y se recuerda la regresión logística como una neurona con sigmoid, junto con el forward propagation en redes apiladas. |
| [02:10](https://www.youtube.com/watch?v=zUazLXZZA2U&t=130s) | **Función de costo sobre batch de ejemplos** | Se explica por qué se procesan m ejemplos a la vez por vectorización y cómo el costo es el promedio de la pérdida logística de cada ejemplo. |
| [05:41](https://www.youtube.com/watch?v=zUazLXZZA2U&t=341s) | **Gradiente de la pérdida respecto a W3** | Se deriva paso a paso la derivada de la pérdida respecto a los pesos de la última capa, llegando a la expresión (y_i − a_3) a_2 transpuesta y verificando la forma con análisis de shapes. |
| [18:47](https://www.youtube.com/watch?v=zUazLXZZA2U&t=1127s) | **Gradiente respecto a W2 con regla de la cadena** | Se descompone la derivada en factores encadenados para propagar el error hacia atrás, y se corrigen las transposiciones y el producto elemento a elemento usando análisis de shapes. |
| [31:41](https://www.youtube.com/watch?v=zUazLXZZA2U&t=1901s) | **Caching de valores del forward propagation** | Se explica que conviene guardar en memoria las activaciones y pesos calculados en el forward para reutilizarlos en el backward, evitando recomputar, a costa de más memoria. |
| [33:49](https://www.youtube.com/watch?v=zUazLXZZA2U&t=2029s) | **Funciones de activación: sigmoid, ReLU y tanh** | Se presentan las fórmulas y derivadas de sigmoid, ReLU y tanh, y se discuten sus ventajas y el problema de saturación de sigmoid y tanh frente al comportamiento de ReLU. |
| [41:03](https://www.youtube.com/watch?v=zUazLXZZA2U&t=2463s) | **Por qué hacen falta activaciones no lineales** | Se demuestra que sin activaciones no lineales una red profunda equivale a una regresión lineal, por lo que la complejidad del modelo depende de la activación. |
| [47:14](https://www.youtube.com/watch?v=zUazLXZZA2U&t=2834s) | **Normalización de las entradas** | Se muestra cómo centrar y estandarizar los datos con la media y el desvío del conjunto de entrenamiento, y por qué esto hace que el gradiente descienda más directo al mínimo. |
| [54:22](https://www.youtube.com/watch?v=zUazLXZZA2U&t=3262s) | **Vanishing y exploding gradients** | Se analiza con una red muy profunda con activaciones identidad cómo los productos de pesos mayores o menores que 1 hacen explotar o desvanecer la salida y el gradiente. |
| [58:24](https://www.youtube.com/watch?v=zUazLXZZA2U&t=3504s) | **Inicialización de pesos: 1/n, Xavier y He** | Se justifica escalar los pesos según la cantidad de entradas de cada capa y se presentan las inicializaciones de Xavier/Glorot para tanh y la variante con factor 2 para ReLU, además del problema de simetría. |
| [1:04:34](https://www.youtube.com/watch?v=zUazLXZZA2U&t=3874s) | **Mini-batch gradient descent** | Se compara batch gradient descent con stochastic gradient descent y se define el algoritmo de mini-batch, con su trade-off entre vectorización y ruido en la función de costo. |
| [1:11:11](https://www.youtube.com/watch?v=zUazLXZZA2U&t=4271s) | **Intuición del algoritmo de momentum** | Se ilustra con curvas de nivel alargadas cómo promediar gradientes pasados reduce oscilaciones en una dirección y acelera en la otra. |
| [1:15:18](https://www.youtube.com/watch?v=zUazLXZZA2U&t=4518s) | **Implementación de momentum y optimizadores Adam y RMSProp** | Se muestra la actualización con variable de velocidad y factor beta, se menciona que agrega poco costo de memoria, y se nombran RMSProp y Adam como optimizadores usados en la práctica. |
