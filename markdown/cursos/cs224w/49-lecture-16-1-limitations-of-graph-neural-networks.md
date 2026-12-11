# Lecture 16.1 - Limitations of Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 49 de 60 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=yT5PziOXxQg)

## Resumen

La clase introduce las limitaciones de las Graph Neural Networks (GNNs) de message passing, usando un experimento mental de un GNN perfecto que embebe cada nodo según su vecindario de k saltos. Muestra que, incluso así, las GNNs fallan en tareas que dependen de la posición del nodo en el grafo y están acotadas por el test de Weisfeiler-Lehman. Por último, evalúa como solución ingenua el one-hot encoding de IDs y explica por qué no escala ni generaliza.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** message passing, vecindario de k saltos, computation graph, GNN inyectivo / perfecto, test de Weisfeiler-Lehman, expresividad de GNNs, tareas position-aware, puntos de referencia (anchors), Identity-aware GNN, position-aware GNN, one-hot encoding de IDs, inductividad, ataques adversariales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yT5PziOXxQg) | **Introducción y temas de la clase** | Se presentan los ejes de la clase: limitaciones de las GNNs, mejora de su expresividad y robustez frente a ataques adversariales. |
| [00:37](https://www.youtube.com/watch?v=yT5PziOXxQg&t=37s) | **Experimento mental: qué haría un GNN perfecto** | Se define que un GNN de k capas embebe un nodo según su vecindario de k saltos, y que el GNN ideal sería una función inyectiva de ese vecindario al embedding. |
| [01:42](https://www.youtube.com/watch?v=yT5PziOXxQg&t=102s) | **Observaciones sobre embeddings de nodos con igual vecindario** | Se discute que nodos con vecindarios idénticos deberían tener el mismo embedding y nodos con vecindarios distintos, embeddings distintos, aclarando que estas premisas no siempre se cumplen. |
| [02:44](https://www.youtube.com/watch?v=yT5PziOXxQg&t=164s) | **Limitación en tareas que dependen de la posición** | Se muestra que, en una grilla, nodos en extremos opuestos tienen el mismo vecindario y un GNN los embebe igual, aunque una tarea position-aware requiera distinguirlos. |
| [04:18](https://www.youtube.com/watch?v=yT5PziOXxQg&t=258s) | **Límite de expresividad: cota del test de Weisfeiler-Lehman** | Se explica que el message passing con features no discriminativos no puede superar el test WL, y se ejemplifica con nodos en un ciclo de 3 y otro de 4 que tienen computation graphs idénticos. |
| [05:23](https://www.youtube.com/watch?v=yT5PziOXxQg&t=323s) | **Plan: position-aware GNNs e Identity-aware GNNs** | Se anticipa que se resolverán ambos problemas con position-aware GNNs usando puntos de referencia y con Identity-aware GNNs más expresivas que WL, y que al final se verán ataques adversariales. |
| [06:27](https://www.youtube.com/watch?v=yT5PziOXxQg&t=387s) | **Criterio de fallo y ejemplo de nodos con etiquetas distintas** | Se propone considerar fallido a un modelo que asigna el mismo embedding a objetos con etiquetas distintas, y se muestra que v1 y v2 no pueden distinguirse aunque tengan labels A y B. |
| [08:32](https://www.youtube.com/watch?v=yT5PziOXxQg&t=512s) | **One-hot encoding de IDs: idea y problemas** | Se propone asignar un one-hot a cada nodo para diferenciar los computation graphs, pero se señala que no escala con el número de nodos y que no es inductivo, por lo que no generaliza a nodos ni grafos nuevos. |
