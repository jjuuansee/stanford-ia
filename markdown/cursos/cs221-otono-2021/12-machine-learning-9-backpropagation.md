# Machine Learning 9 - Backpropagation

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 12 de 60 · 30 min · [Ver en YouTube](https://www.youtube.com/watch?v=OcAF-l2xB9Y)

## Resumen

La clase explica el algoritmo de backpropagation como una forma general de calcular gradientes automáticamente, usando computation graphs para descomponer funciones como la loss de una red neuronal en bloques simples. Muestra la fase forward y la backward con un ejemplo numérico y cierra con consejos prácticos para entrenar redes no convexas.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** backpropagation, computation graph, regla de la cadena, gradiente, hinge loss, square loss, forward y backward pass, función no convexa, inicialización de pesos, overparameterization, vanishing y exploding gradients, adaptive step sizes (AdaGrad, Adam)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OcAF-l2xB9Y) | **Motivación: gradientes de una red de cuatro capas** | Se plantea que entrenar con SGD exige el gradiente de la loss respecto de cada peso, y que derivar a mano es tedioso. |
| [02:13](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=133s) | **Computation graphs: definición y objetivos** | Se define el computation graph como un DAG cuya raíz es la expresión final, y se explica que sirve para calcular gradientes automáticamente y entender la estructura modular. |
| [03:47](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=227s) | **Bloques básicos: suma, producto, potencia, max y sigmoide** | Se derivan los gradientes locales de cada operación elemental (suma, producto, cuadrado, max, logística) usando perturbaciones con epsilon. |
| [08:35](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=515s) | **Composición de gradientes con la regla de la cadena** | Se muestra que, combinando los gradientes de los bloques, el gradiente total es el producto de los valores a lo largo de las aristas, verificado con a^4. |
| [10:07](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=607s) | **Ejemplo: hinge loss en clasificación lineal** | Se construye el computation graph de la hinge loss, se aplica la chuleta de gradientes arista por arista y se obtiene el gradiente respecto de w. |
| [13:45](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=825s) | **Red de dos capas: gradientes respecto de w y v** | Se arma el grafo de una red de dos capas con square loss y se calculan los gradientes respecto de w (usando h) y de v (con la derivada de sigma y elementwise product). |
| [19:39](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=1179s) | **Algoritmo de backpropagation: pasadas forward y backward** | Se presenta el algoritmo general con valores numéricos concretos: forward guarda valores de los nodos y backward propaga gradientes desde la raíz, dando (6,12) como resultado. |
| [24:23](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=1463s) | **Convexidad y mínimos locales en redes neuronales** | Se contrasta que la loss de un predictor lineal convexo tiene un único mínimo global, mientras que en redes neuronales no hay garantías de convergencia al óptimo global. |
| [25:59](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=1559s) | **Consejos prácticos para entrenar redes neuronales** | Se explican la inicialización (no usar 0), la overparameterization, los step sizes adaptativos (AdaGrad, Adam) y evitar que los gradientes se anulen o exploten. |
| [29:36](https://www.youtube.com/watch?v=OcAF-l2xB9Y&t=1776s) | **Resumen: computation graphs y differential programming** | Se resume que los computation graphs y backpropagation son generales y habilitan iterar rápido sobre nuevos modelos, anticipando el paradigma de differential programming. |
