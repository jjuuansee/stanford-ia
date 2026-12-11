# Graph Neural Networks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 14 de 47 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZfK4FDk9uy8)

## Resumen

Clase de Jiaxuan (CS224W de Stanford) que presenta las graph neural networks como alternativa al shallow encoder de embeddings de nodos. Explica los requisitos de invariancia y equivariancia por permutación, la Graph Convolutional Network con su forma matricial, el entrenamiento supervisado y no supervisado, y la relación entre GNN y CNN.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** node embeddings, shallow encoder y embedding lookup, limitaciones: escalabilidad, transductividad y atributos, permutation invariance, permutation equivariance, computational graph de un nodo, neighborhood aggregation, Graph Convolutional Network (GCN), over-smoothing y over-squashing, inductive learning, forma matricial y multiplicación de matrices dispersas, GNN como generalización de CNN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZfK4FDk9uy8) | **Repaso de node embeddings y shallow encoder** | Se recuerda la idea de embeddings de nodos, la función de similitud y el encoder por lookup, junto con sus tres limitaciones: escalabilidad, transductividad y falta de atributos. |
| [04:21](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=261s) | **Deep graph encoders y tareas sobre grafos** | Se propone reemplazar el lookup por capas de neural networks y se enumeran tareas a nivel de nodo, enlace, comunidad y grafo completo. |
| [07:27](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=447s) | **Repaso de deep learning: optimización y MLP** | Se formula el machine learning como optimización de una loss function, se repasan L2 y cross-entropy, y se describe la MLP como bloque básico. |
| [11:39](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=699s) | **Setup de datos en grafos y features de nodos** | Se define un grafo con matriz de adyacencia y de features, y se discuten alternativas cuando faltan features (one-hot o constante) y cómo incorporar edge features. |
| [16:23](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=983s) | **Por qué MLP y CNN no sirven directamente en grafos** | Se muestra que concatenar la adyacencia con las features en una MLP no escala, depende del orden de los nodos y no sirve para grafos de distinto tamaño, y que aplicar CNN requiere una grilla que los grafos no tienen. |
| [20:30](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=1230s) | **Permutation invariance y permutation equivariance** | Se definen formalmente ambas propiedades con matrices de permutación, con ejemplos de funciones que las cumplen y por qué son necesarias para representar bien un grafo. |
| [32:38](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=1958s) | **Computational graph y neighborhood aggregation** | Se explica que cada nodo define su propio computational graph desplegando su vecindario por capas, y que la agregación de vecinos es el paso que compone la información. |
| [42:08](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=2528s) | **Ecuación de la GCN, over-smoothing y over-squashing** | Se escribe la actualización de la GCN con promedio de vecinos, transformación lineal y ReLU, y se discuten los problemas de over-smoothing y over-squashing al apilar muchas capas. |
| [47:26](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=2846s) | **Verificación de invariancia y equivariancia en la GCN** | Se demuestra que la GCN es permutation invariant a nivel de nodo y permutation equivariant a nivel de todo el grafo, compensando con la suma y los pesos compartidos. |
| [56:18](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=3378s) | **Forma matricial de la GCN para entrenar en GPU** | Se reescribe la agregación como D^-1 A H y la capa completa con matrices dispersas para aprovechar el paralelismo en GPU, aclarando que no todas las agregaciones admiten esa forma. |
| [59:59](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=3599s) | **Aprendizaje supervisado y no supervisado en grafos** | Se presentan la loss de clasificación binaria sobre embeddings de nodos, como el caso de moléculas tóxicas, y el aprendizaje self-supervised con etiquetas derivadas de la estructura, como co-ocurrencia en random walks. |
| [1:04:44](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=3884s) | **Inductive learning y generalización a nodos nuevos** | Se explica por qué la GNN generaliza a nodos y grafos no vistos al compartir parámetros, con ejemplos de redes de proteínas y de contenido nuevo en plataformas, y se responde sobre validación y predicción de enlaces. |
| [1:11:07](https://www.youtube.com/watch?v=ZfK4FDk9uy8&t=4267s) | **GNN vs CNN y cierre de la clase** | Se muestra que la convolución sobre una grilla de imagen es un caso particular de agregación de vecinos con pesos únicos por posición, y se resume la clase. |
