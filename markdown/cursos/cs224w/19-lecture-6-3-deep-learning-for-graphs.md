# Lecture 6.3 - Deep Learning for Graphs

**CS224W — Machine Learning with Graphs** · Clase 19 de 60 · 35 min · [Ver en YouTube](https://www.youtube.com/watch?v=MH4yvtgAR-4)

## Resumen

La clase introduce las redes neuronales para grafos (GNNs) como una generalización de las redes profundas. Explica por qué las matrices de adyacencia no sirven directamente como entrada, cómo el vecindario de cada nodo define su computation graph y cómo se agregan mensajes entre capas. Cierra con el entrenamiento supervisado y no supervisado, y con la capacidad inductiva de estos modelos para trabajar con nodos y grafos nuevos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Graph neural networks (GNN), Matriz de adyacencia, Node features y one-hot encodings, Computation graph por nodo, Neighborhood aggregation, Invarianza a permutación, Embeddings por capa (hops), Parámetros compartidos W y B, Multiplicación matricial D^-1 A H, Pérdida de entropía cruzada, Entrenamiento no supervisado con random walks, Capacidad inductiva

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MH4yvtgAR-4) | **Introducción a deep learning para grafos** | Se presenta el objetivo de generalizar redes neuronales a grafos y el temario de la clase. |
| [01:12](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=72s) | **Planteo del problema: grafo, features y vecinos** | Se define el grafo con matriz de adyacencia, los node features (con ejemplos) y la notación N(v) de vecinos. |
| [02:51](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=171s) | **Enfoque ingenuo y sus problemas** | Se explica por qué meter la matriz de adyacencia en una red densa falla por cantidad de parámetros, tamaño variable y dependencia del orden de los nodos. |
| [04:57](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=297s) | **Inspiración en convoluciones de CNNs** | Se compara la ventana deslizante de las CNNs con la idea de agregar información de los vecinos en un grafo. |
| [08:44](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=524s) | **El vecindario define la arquitectura de la red** | Se introduce la idea de que la estructura alrededor de un nodo determina su computation graph, en dos pasos: construirlo y propagar información. |
| [10:22](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=622s) | **Ejemplo de computation graphs por nodo** | Con un grafo de seis nodos se muestra cómo el nodo A y otros nodos generan redes de distinta forma según sus vecinos. |
| [14:35](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=875s) | **Profundidad del modelo y embeddings por capa** | Se explica que el embedding de capa 0 son los features, que cada capa corresponde a un hop y que no hace falta correr hasta convergencia. |
| [16:39](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=999s) | **Agregación vecinal e invarianza a permutación** | Se explica que el operador de agregación debe ser invariante al orden de los vecinos, y que la diferencia entre arquitecturas está en cómo se agrega. |
| [19:12](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=1152s) | **Agregación por promedio con transformación no lineal** | Se presenta la ecuación de la capa: promedio de embeddings vecinos, transformación con matrices y no linealidad, sumada al propio embedding. |
| [23:01](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=1381s) | **Parámetros compartidos y forma matricial** | Se aclara que las matrices W y B se comparten entre nodos y se muestra cómo escribir la agregación como producto de matrices, con multiplicación dispersa eficiente. |
| [27:50](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=1670s) | **Entrenamiento no supervisado con random walks** | Se define la pérdida no supervisada usando similitud por random walks y producto punto entre embeddings. |
| [29:54](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=1794s) | **Entrenamiento supervisado y entropía cruzada** | Se muestra cómo predecir etiquetas de nodos (por ejemplo, tóxico o seguro) y se explica la pérdida de entropía cruzada binaria. |
| [32:37](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=1957s) | **Procedimiento de entrenamiento por batches** | Se resume el pipeline: definir agregación, elegir la función de pérdida y entrenar sobre batches de nodos con sus computation graphs. |
| [33:42](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=2022s) | **Capacidad inductiva y transferencia entre grafos** | Se explica que el modelo genera embeddings para nodos no vistos y que puede entrenarse en un grafo y aplicarse a otro sin reentrenar. |
| [34:43](https://www.youtube.com/watch?v=MH4yvtgAR-4&t=2083s) | **Resumen de la clase y adelanto de GraphSAGE** | Se resumen los embeddings por agregación de vecinos y se anticipa que la próxima clase verá GraphSAGE con distintos tipos de agregación. |
