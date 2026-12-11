# Lecture 4.4 - Matrix Factorization and Node Embeddings

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 13 de 47 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=r12qJZZVtqc)

## Resumen

La clase repasa los node embeddings basados en random walks y muestra que, si se define la similitud como conexión directa por aristas, el problema equivale a factorizar la matriz de adyacencia; DeepWalk también puede verse como una factorización matricial de una matriz transformada. Cierra con las limitaciones de estos embeddings (nodos nuevos, similitud estructural y falta de features) y con el resumen de PageRank, que motiva las GNNs de la semana siguiente.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** node embeddings, encoder-decoder, matriz de adyacencia, factorización matricial, producto punto, norma de Frobenius, DeepWalk, node2vec, random walks, similitud estructural, PageRank, personalized PageRank

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=r12qJZZVtqc) | **Repaso de embeddings en el marco encoder-decoder** | Se recuerda la matriz de embeddings Z, donde cada columna es el embedding de un nodo, y el objetivo de maximizar el producto punto entre nodos similares. |
| [00:34](https://www.youtube.com/watch?v=r12qJZZVtqc&t=34s) | **Factorización de la matriz de adyacencia** | Si la similitud se define por aristas, se busca que Z^T Z aproxime A usando la norma de Frobenius como medida de error, lo que equivale a factorizar la adyacencia. |
| [04:44](https://www.youtube.com/watch?v=r12qJZZVtqc&t=284s) | **Random walks como factorización matricial** | Se muestra que la similitud basada en random walks (DeepWalk, y de forma análoga node2vec) también equivale a factorizar una matriz de adyacencia transformada que depende de la longitud de los walks y de los negative samples. |
| [07:53](https://www.youtube.com/watch?v=r12qJZZVtqc&t=473s) | **Limitaciones: nodos nuevos y similitud estructural** | Los embeddings no sirven para nodos que no estaban en el entrenamiento, obligando a recalcular todo, y no capturan similitud estructural entre nodos alejados con vecindarios parecidos. |
| [10:28](https://www.youtube.com/watch?v=r12qJZZVtqc&t=628s) | **Limitación: no integran features de nodos y aristas** | Los embeddings se calculan por separado de los atributos de nodos, aristas o grafos, cuando en redes reales esas features son información importante. |
| [10:58](https://www.youtube.com/watch?v=r12qJZZVtqc&t=658s) | **Motivación: deep representation learning y GNNs** | Se anuncia que la solución a estas limitaciones son el deep representation learning y las graph neural networks, que combinan features con información estructural. |
| [11:29](https://www.youtube.com/watch?v=r12qJZZVtqc&t=689s) | **Resumen: PageRank y embeddings como álgebra lineal** | Se repasan PageRank (flujo, random walk, eigenvector), random walk with restarts y personalized PageRank, y se concluye que representar grafos como matrices es la idea central de todos estos algoritmos. |
