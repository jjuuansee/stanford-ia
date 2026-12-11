# Lecture 17.1 - Scaling up Graph Neural Networks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 42 de 47 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=2nPCw3yHlnI)

## Resumen

El video introduce por qué escalar Graph Neural Networks (GNNs) a grafos de millones o miles de millones de nodos es difícil. Muestra ejemplos de recomendación, redes sociales y grafos de conocimiento, y explica por qué el mini-batch ingenuo y el full-batch fallan en memoria y en calidad del gradiente. Cierra con la hoja de ruta de tres técnicas: neighborhood sampling, Cluster-GCN y una GCN simplificada para CPU.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** GNN a gran escala, link prediction, grafo bipartito, grafos heterogéneos, knowledge graphs, mini-batch SGD, full-batch training, message passing, embeddings por capa, límite de memoria de GPU, neighborhood sampling, Cluster-GCN, GCN simplificada para CPU

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2nPCw3yHlnI) | **Introducción: escalar GNNs a grafos grandes** | Se presenta el objetivo de la clase: construir y entrenar GNNs sobre grafos de gran escala y qué técnicas permiten hacerlo. |
| [00:36](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=36s) | **Grafos grandes en recomendación y redes sociales** | Se describen recomendadores como grafos bipartitos de usuarios e ítems, y redes sociales con tareas de link prediction y predicción de propiedades de usuarios. |
| [02:39](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=159s) | **Grafos heterogéneos y knowledge graphs** | Se muestra el Microsoft Academic Graph y los knowledge graphs de Wikipedia o Freebase, con tareas como clasificación de papers y knowledge graph completion. |
| [04:13](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=253s) | **Tareas a nivel de nodo y de pares** | Se resumen las tareas típicas sobre estos grafos: clasificación de nodos como usuarios o papers, y predicción sobre pares de nodos como link prediction. |
| [04:45](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=285s) | **Entrenamiento con mini-batches en deep learning** | Se recuerda el objetivo de minimizar la loss promedio sobre todos los datos y cómo el mini-batch aproxima esa suma con un gradiente estocástico más rápido. |
| [07:19](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=439s) | **Por qué el mini-batch ingenuo falla en GNNs** | Si se muestrean nodos al azar, sus vecinos casi nunca están en el batch, así que no hay message passing y el gradiente no representa al grafo completo. |
| [08:54](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=534s) | **Full-batch training y embeddings capa por capa** | Se explica el full-batch: calcular los embeddings de todos los nodos capa por capa, lo que obliga a guardar en memoria el grafo y los embeddings de la capa anterior. |
| [11:02](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=662s) | **Límites de tiempo y memoria GPU para grafos grandes** | Se muestra que el full-batch es lento y que la memoria de GPU (10-30 GB) no alcanza para grafos de mil millones de nodos, que requieren terabytes en CPU. |
| [13:34](https://www.youtube.com/watch?v=2nPCw3yHlnI&t=814s) | **Hoja de ruta: sampling, Cluster-GCN y GCN simplificada** | Se anuncian tres métodos: neighborhood sampling y Cluster-GCN, que hacen message passing sobre subgrafos pequeños en cada batch, y una GCN simplificada que corre en CPU. |
