# Lecture 6.1 - Introduction to Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 17 de 60 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=F3PgltDzllc)

## Resumen

La clase introduce el tema de deep learning para grafos, con foco en las graph neural networks (GNNs). Repasa los node embeddings con el esquema encoder-decoder y sus limitaciones (shallow encoding: costo de parámetros, transductividad y falta de node features). Luego plantea los deep graph encoders y por qué los grafos son más difíciles que las grillas y las secuencias.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** node embeddings, encoder-decoder, shallow encoding, dot product como decoder, transductive learning, node features, deep graph encoders, graph neural networks (GNN), entrenamiento end-to-end, parameter sharing, grillas y secuencias como datos simples, ausencia de localidad espacial y de orden en grafos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=F3PgltDzllc&t=4s) | **Introducción al tema de GNNs y deep learning para grafos** | Se anuncia el nuevo tema, que ocupará las próximas dos semanas y es central en el curso. |
| [00:34](https://www.youtube.com/watch?v=F3PgltDzllc&t=34s) | **Repaso de node embeddings y framework encoder-decoder** | Se recuerda la idea de mapear nodos a vectores de d dimensiones donde nodos similares queden cerca, medido con dot product. |
| [02:09](https://www.youtube.com/watch?v=F3PgltDzllc&t=129s) | **Shallow encoding como lookup de embeddings** | Se explica que el encoder shallow es una tabla de embeddings aprendida, con una columna por nodo. |
| [03:45](https://www.youtube.com/watch?v=F3PgltDzllc&t=225s) | **Limitaciones del shallow encoding: parámetros y transductividad** | Se señala que el número de parámetros crece con los nodos, no hay parameter sharing, no se generaliza a nodos no vistos y no usa node features. |
| [05:18](https://www.youtube.com/watch?v=F3PgltDzllc&t=318s) | **Deep graph encoders como transformaciones no lineales** | Se presentan las GNNs como encoders profundos que generan embeddings mediante capas no lineales basadas en la estructura del grafo. |
| [06:21](https://www.youtube.com/watch?v=F3PgltDzllc&t=381s) | **Entrenamiento end-to-end y tareas posibles con GNNs** | Se muestra que la red puede entrenarse desde las etiquetas hasta la estructura del grafo y aplicarse a node classification, link prediction y clustering. |
| [07:57](https://www.youtube.com/watch?v=F3PgltDzllc&t=477s) | **Límites del deep learning clásico frente a datos complejos** | Se explica que las herramientas actuales manejan bien matrices de tamaño fijo y secuencias lineales, pero no datos más complejos como grafos. |
| [09:35](https://www.youtube.com/watch?v=F3PgltDzllc&t=575s) | **Por qué los grafos son difíciles de representar** | Se describe que los grafos tienen tamaño arbitrario, topología compleja, sin localidad espacial ni orden fijo, y pueden ser dinámicos y multimodales. |
