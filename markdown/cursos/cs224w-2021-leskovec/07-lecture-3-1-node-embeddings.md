# Lecture 3.1 - Node Embeddings

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 7 de 47 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=rMq21iY61SE)

## Resumen

La clase introduce el aprendizaje de representaciones en grafos (node embeddings): en lugar de diseñar features a mano como en el machine learning tradicional, se aprende automáticamente un vector de d dimensiones por nodo que capture la estructura de la red. Se formula como un problema encoder-decoder con similitud por producto punto, se explica el encoder de tipo lookup (shallow encoder) y se anticipa que los métodos se diferencian en cómo definen la similitud entre nodos, con DeepWalk y node2vec basados en random walks como ejemplos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** node embeddings, representation learning, feature engineering, encoder-decoder, shallow encoder, embedding lookup, producto punto como similitud, matriz de adyacencia, DeepWalk, node2vec, random walks, aprendizaje no supervisado / self-supervised

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rMq21iY61SE) | **Repaso del machine learning tradicional en grafos** | Se recuerda que antes se extraían features estructurales a mano (nodo, enlace o grafo) para entrenar modelos clásicos como SVM o regresión logística. |
| [01:06](https://www.youtube.com/watch?v=rMq21iY61SE&t=66s) | **Motivación de la representation learning** | El feature engineering manual consume el esfuerzo y la idea es aprender automáticamente features task-independent con embeddings de d dimensiones. |
| [02:47](https://www.youtube.com/watch?v=rMq21iY61SE&t=167s) | **Qué son los embeddings y ejemplo de DeepWalk** | Se explica que la similitud entre embeddings debe reflejar la similitud en la red, útil para clasificación de nodos, link prediction y clustering, y se muestra la visualización 2D de DeepWalk. |
| [04:55](https://www.youtube.com/watch?v=rMq21iY61SE&t=295s) | **Formulación del problema: grafo y matriz de adyacencia** | Se define el grafo no dirigido sin features en los nodos, representado por su matriz de adyacencia, y el objetivo de que la similitud en el espacio de embeddings aproxime la similitud en el grafo. |
| [06:27](https://www.youtube.com/watch?v=rMq21iY61SE&t=387s) | **Producto punto como medida de similitud** | Se explica que el producto punto mide el ángulo entre vectores: alto si apuntan en la misma dirección y cero si son ortogonales. |
| [07:30](https://www.youtube.com/watch?v=rMq21iY61SE&t=450s) | **Esquema encoder-decoder y dimensión de embeddings** | El encoder mapea nodos a vectores, el decoder calcula la similitud y se optimizan parámetros para que coincidan con la similitud de la red; d suele estar entre 64 y 1000. |
| [08:36](https://www.youtube.com/watch?v=rMq21iY61SE&t=516s) | **Encoder shallow como lookup de embeddings** | El encoder más simple es una búsqueda en una matriz Z de d por número de nodos, con una columna por nodo que se aprende. |
| [10:09](https://www.youtube.com/watch?v=rMq21iY61SE&t=609s) | **Limitaciones de escalabilidad del lookup** | La cantidad de parámetros crece con el número de nodos, lo que vuelve lento el método para grafos de millones de nodos. |
| [11:10](https://www.youtube.com/watch?v=rMq21iY61SE&t=670s) | **Encoder shallow vs. deep y objetivo de optimización** | Se presenta el encoder shallow, se anticipa que las GNNs serán encoders profundos, y se define el objetivo de maximizar el producto punto de pares similares. |
| [12:14](https://www.youtube.com/watch?v=rMq21iY61SE&t=734s) | **Similitud basada en random walks** | Se plantea la pregunta de cómo definir la similitud entre nodos y se introduce la idea de usar random walks, que es lo que diferencia a los métodos como DeepWalk y node2vec. |
| [13:17](https://www.youtube.com/watch?v=rMq21iY61SE&t=797s) | **Aprendizaje no supervisado y sin atributos** | Se aclara que los embeddings se aprenden sin etiquetas ni features de los nodos, usando solo la estructura de la red, por lo que son task-independent. |
