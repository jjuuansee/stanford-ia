# Lecture 17.3 - Cluster GCN: Scaling up GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 44 de 47 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=RJkR8Ig6dXI)

## Resumen

La clase presenta Cluster-GCN, un método para escalar GNNs a grafos grandes: en vez de muestrear vecindarios nodo por nodo, parte el grafo en comunidades y aplica full-batch sobre subgrafos que entran en la GPU. Se comparan sus costos con neighborhood sampling, se analizan las aristas perdidas entre grupos y el sesgo de los gradientes, y se ve la variante Advanced Cluster-GCN con super-grupos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Computation graph, Redundancia por vecinos compartidos, Full-batch GNN, Neighborhood sampling (GraphSAGE), Cluster-GCN, Subgrafo inducido, Particionado por comunidades (Louvain, METIS, BigCLAM), Aristas perdidas entre grupos, Sesgo y varianza de gradientes, Advanced Cluster-GCN (super-grupos), Costo exponencial vs lineal en profundidad K, HAGs (agregación jerárquica)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RJkR8Ig6dXI) | **Explosión y redundancia de los computation graphs** | Se explica que los computation graphs crecen exponencialmente con la cantidad de capas y que muchos cálculos se repiten por vecinos compartidos, mencionando HAGs como una solución posible. |
| [01:40](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=100s) | **Full-batch GNN y sus límites de memoria** | Se describe cómo el full-batch calcula embeddings capa por capa reutilizando los de la capa anterior, con costo lineal en aristas, pero el grafo completo no entra en la memoria de la GPU. |
| [03:44](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=224s) | **Idea central: samplear subgrafos y usar full-batch** | Se propone muestrear un subgrafo que quepa en la GPU y aplicar full-batch sobre él, a diferencia de neighborhood sampling, que arma computation graphs por nodo. |
| [05:18](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=318s) | **Qué debe retener un buen subgrafo** | Un buen subgrafo conserva la mayor cantidad posible de aristas del original para que los embeddings se parezcan a los del grafo completo, y se ilustra con un ejemplo de nodos aislados. |
| [06:53](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=413s) | **Comunidades como base para partir el grafo** | Como los grafos reales tienen estructura de comunidades, agrupar nodos por comunidad permite descartar pocas aristas al cortar el grafo en subgrafos. |
| [07:27](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=447s) | **Pipeline de Cluster-GCN paso a paso** | Se detalla el flujo de preprocesamiento: particionar con Louvain, METIS o BigCLAM, tomar subgrafos inducidos que descartan aristas entre grupos, y entrenar con full-batch y actualización de gradiente por cada mini-batch. |
| [09:35](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=575s) | **Mini-batch sobre subgrafo inducido vs GraphSAGE** | Se contrasta la sampleo de vecindarios distribuidos en todo el grafo de GraphSAGE con la limitación de los vecindarios al subgrafo muestreado en Cluster-GCN. |
| [10:39](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=639s) | **Mensajes perdidos y muestras concentradas** | Las aristas entre grupos se pierden durante el message passing, y como cada grupo es una zona concentrada del grafo, el entrenamiento aprende sobre una porción poco diversa. |
| [12:14](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=734s) | **Gradientes inestables y convergencia lenta** | Cada mini-batch con una comunidad homogénea produce gradientes muy distintos entre sí, lo que vuelve el entrenamiento con SGD inestable y lento. |
| [13:17](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=797s) | **Advanced Cluster-GCN: super-grupos más diversos** | Se agregan varios grupos pequeños por mini-batch, se induce el subgrafo sobre su unión incluyendo las aristas entre subgrupos, y así los gradientes quedan menos sesgados y con menor varianza. |
| [15:23](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=923s) | **Costo de neighborhood sampling vs Cluster-GCN** | Se comparan los costos: neighborhood sampling escala como M por H^K, exponencial en la profundidad, mientras que Cluster-GCN escala como K por M por el grado promedio, lineal en K. |
| [16:58](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=1018s) | **Ajuste práctico del fan-out H** | Se explica que, en la práctica, H suele fijarse entre dos y tres veces el grado promedio, y que por eso neighborhood sampling sigue siendo más usado cuando K es pequeño. |
| [17:29](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=1049s) | **Resumen del algoritmo Cluster-GCN** | Se resumen los pasos: partición en grupos pequeños, muestreo de varios grupos por mini-batch, subgrafo inducido sobre su unión y actualización de embeddings capa por capa. |
| [18:33](https://www.youtube.com/watch?v=RJkR8Ig6dXI&t=1113s) | **Sesgo de gradientes y profundidad efectiva limitada** | Se advierte que, al perder aristas entre comunidades, los gradientes quedan sistemáticamente sesgados y la profundidad efectiva se reduce al borde del subgrafo, por lo que neighborhood sampling es más flexible y se usa más en la práctica. |
