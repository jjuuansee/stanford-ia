# Lecture 7.1 - A general Perspective on GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 15 de 47 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=RU9uTa_-ZOw)

## Resumen

La clase generaliza las graph neural networks (GNNs) y formaliza los deep graph encoders, mostrando el espacio de diseño de estas arquitecturas. Repasa cómo el vecindario de cada nodo define un computation graph y desglosa las cinco decisiones de diseño: capa (mensaje y agregación), conectividad entre capas, augmentation del grafo y objetivos de aprendizaje.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** deep graph encoder, graph neural networks (GNNs), computation graph, message passing, agregación de mensajes, transformación de mensajes, GCN, GraphSAGE y GAT, conectividad entre capas y skip connections, feature augmentation, manipulación de la estructura del grafo, aprendizaje supervisado vs. no supervisado, espacio de diseño de GNNs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RU9uTa_-ZOw) | **Objetivo: formalizar los deep graph encoders** | Se presenta la idea de la clase, que es generalizar y formalizar matemáticamente las GNNs y mostrar la variedad de decisiones de diseño. |
| [00:36](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=36s) | **Del grafo de entrada a las predicciones** | Un encoder de grafos recibe el grafo, aplica transformaciones no lineales en una red profunda y produce predicciones a nivel de nodo, subgrafo o pares de nodos. |
| [01:07](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=67s) | **Recap: computation graph según el vecindario** | El vecindario de red de un nodo define su computation graph, por donde viajan los mensajes de los vecinos hasta el nodo central para que haga la predicción. |
| [02:44](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=164s) | **Cada nodo tiene su propia red neuronal** | Como cada nodo tiene un vecindario distinto, cada uno termina con una arquitectura de red neuronal con forma diferente, con el ejemplo del nodo B que agrega info de A y C. |
| [03:15](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=195s) | **Mensaje y agregación dentro de una capa** | Una capa de GNN se compone de transformar los mensajes de los vecinos y agregarlos, y las arquitecturas como GCN, GraphSAGE o GAT se diferencian en cómo definen esas dos operaciones. |
| [03:46](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=226s) | **Conectividad entre capas: stacking y skip connections** | Se analiza cómo apilar las capas de una GNN de forma secuencial o con skip connections al combinar la capa 1 con la capa 2. |
| [04:16](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=256s) | **Diseño del computation graph: augmentation del grafo** | Se decide si el grafo de entrada es igual al computation graph o si conviene aplicar feature augmentation o manipulación de la estructura del grafo. |
| [04:47](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=287s) | **Objetivos de aprendizaje y tipos de tarea** | Se discute cómo entrenar la GNN con objetivos supervisados o no supervisados, y con tareas de predicción a nivel de nodo, arista o grafo completo. |
| [05:18](https://www.youtube.com/watch?v=RU9uTa_-ZOw&t=318s) | **Resumen de las cinco piezas del diseño** | Se recapitulan las cinco áreas del espacio de diseño (capa, conectividad entre capas, manipulación del grafo, feature augmentation y objetivos de aprendizaje), que se desarrollarán en detalle en las próximas clases. |
