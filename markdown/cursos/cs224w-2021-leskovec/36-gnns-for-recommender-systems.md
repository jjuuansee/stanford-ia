# GNNs for Recommender Systems

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 36 de 47 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=OV2VUApLUio)

## Resumen

La clase presenta los sistemas de recomendación como un problema de link prediction sobre un grafo bipartito usuario-ítem, con su pipeline de dos etapas y la métrica Recall@K. Después compara funciones de pérdida (binary loss vs. BPR) y recorre modelos basados en GNN: NGCF, LightGCN y PinSAGE de Pinterest.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Grafo bipartito usuario-ítem, Link prediction, Candidate generation y ranking, Recall@K, Binary cross-entropy loss, BPR loss (ranking personalizado), Negative sampling, Collaborative filtering, NGCF, LightGCN (propagación lineal y promedio de capas), PinSAGE, Hard negatives y distance-based sampling

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OV2VUApLUio) | **Motivación: catálogos infinitos y personalización** | Se explica por qué en el mundo online hace falta recomendar pocos ítems personalizados a partir de inventarios casi ilimitados. |
| [01:43](https://www.youtube.com/watch?v=OV2VUApLUio&t=103s) | **Recomendación como link prediction en grafo bipartito** | Se modela usuarios e ítems como un grafo bipartito con interacciones como aristas y se define la tarea como predecir nuevas aristas. |
| [04:18](https://www.youtube.com/watch?v=OV2VUApLUio&t=258s) | **Arquitectura en dos etapas: candidate generation y ranking** | Se describe cómo un sistema real usa búsqueda por embeddings (k-NN/HNSW) para generar candidatos y luego un ranking que los puntúa. |
| [08:06](https://www.youtube.com/watch?v=OV2VUApLUio&t=486s) | **Recall@K y evaluación temporal** | Se define Recall@K como la fracción de ítems positivos futuros que aparecen en el top K y cómo se simula el futuro con datos históricos. |
| [10:42](https://www.youtube.com/watch?v=OV2VUApLUio&t=642s) | **Embeddings, función de score y objetivo de entrenamiento** | Se presenta la notación del problema, los tres tipos de parámetros de un modelo basado en embeddings y por qué Recall@K no es diferenciable. |
| [14:26](https://www.youtube.com/watch?v=OV2VUApLUio&t=866s) | **Binary loss y sus problemas de personalización** | Se introduce la binary cross-entropy con negativos muestreados y se muestra por qué compara scores entre usuarios distintos, algo que no alinea con Recall@K. |
| [22:25](https://www.youtube.com/watch?v=OV2VUApLUio&t=1345s) | **BPR loss: ranking personalizado por usuario** | Se explica la Bayesian Personalized Ranking loss, que compara positivos y negativos dentro de cada usuario y se entrena con mini-batches. |
| [27:47](https://www.youtube.com/watch?v=OV2VUApLUio&t=1667s) | **Preguntas sobre muestreo de negativos y personalización** | Se responde por qué conviene muchos más negativos que positivos, por qué BPR supera a binary loss y cómo tratar cuentas compartidas por varias personas. |
| [33:33](https://www.youtube.com/watch?v=OV2VUApLUio&t=2013s) | **Collaborative filtering y similitud entre usuarios** | Se explica la intuición de collaborative filtering: usuarios que comparten ítems tienen embeddings similares y se recomiendan los ítems que el otro ya consumió. |
| [37:15](https://www.youtube.com/watch?v=OV2VUApLUio&t=2235s) | **NGCF: GNN sobre embeddings shallow** | Se presenta Neural Graph Collaborative Filtering, que parte de embeddings shallow y los propaga con una GNN para capturar estructura de orden superior. |
| [43:07](https://www.youtube.com/watch?v=OV2VUApLUio&t=2587s) | **LightGCN: motivación y matriz de adyacencia** | Se argumenta que los parámetros de la GNN sobran frente a los embeddings shallow y se plantea la formulación matricial con la matriz de adyacencia bipartita. |
| [49:06](https://www.youtube.com/watch?v=OV2VUApLUio&t=2946s) | **LightGCN: colapso lineal, difusión y promedio de capas** | Se quita la no linealidad, se colapsan las matrices de pesos en una sola, se usa la difusión con la matriz normalizada y se promedian las capas. |
| [59:18](https://www.youtube.com/watch?v=OV2VUApLUio&t=3558s) | **Por qué funciona el suavizado y comparación con GCN** | Se explica que la difusión suaviza y estabiliza embeddings de usuarios e ítems similares, se compara con GCN y Correct & Smooth y se responde sobre el promedio de capas. |
| [1:05:48](https://www.youtube.com/watch?v=OV2VUApLUio&t=3948s) | **PinSAGE: GCN sobre el grafo pin-board a escala** | Se presenta PinSAGE, que genera embeddings de pins en un grafo pin-board de miles de millones de nodos, con mini-batches y negativos compartidos. |
| [1:14:17](https://www.youtube.com/watch?v=OV2VUApLUio&t=4457s) | **Hard negatives y distance-based sampling** | Se muestra por qué los negativos aleatorios son fáciles, cómo el curriculum de hard negatives mejora el modelo y por qué conviene muestrear a lo largo de todo el espectro de distancias. |
| [1:17:28](https://www.youtube.com/watch?v=OV2VUApLUio&t=4648s) | **Cierre y adelanto de escalado de GNNs** | Se resume el aporte de PinSAGE en embeddings ricos en atributos y estructura, y se anuncia que el escalado de GNNs se verá en las próximas clases. |
