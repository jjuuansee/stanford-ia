# Lecture 9.1 - How Expressive are Graph Neural Networks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 21 de 47 · 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=5vMEgYbka0A)

## Resumen

La clase estudia la expresividad de las Graph Neural Networks: qué pueden distinguir y qué no, sobre todo entre nodos con el mismo vecindario local. El profesor muestra que los computation graphs son subárboles enraizados y que una GNN solo puede distinguirlos si cada agregación es inyectiva, lo que lleva a diseñar la GNN más expresiva posible.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** expresividad de GNNs, agregación de vecinos, mean pooling vs max pooling, features de nodos vs estructura del grafo, grado del nodo, isomorfismo de nodos, computation graph, subárbol enraizado, función inyectiva, agregación inyectiva

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5vMEgYbka0A) | **Motivación: expresividad de las GNNs** | Se plantea la pregunta de qué pueden y qué no pueden aprender las GNNs, y por qué importa con tantos modelos distintos. |
| [02:45](https://www.youtube.com/watch?v=5vMEgYbka0A&t=165s) | **Comparación entre GCN y GraphSAGE** | Se comparan los diseños de agregación de GCN (mean pooling) y GraphSAGE (max pooling) y se pregunta cuál es teóricamente mejor. |
| [03:46](https://www.youtube.com/watch?v=5vMEgYbka0A&t=226s) | **Features de nodos vs estructura del grafo** | Se aclara la convención de colores: nodos del mismo color comparten el mismo vector de features. |
| [05:26](https://www.youtube.com/watch?v=5vMEgYbka0A&t=326s) | **Distinguir nodos por su vecindario local** | Se muestra que los nodos 1 y 5 se distinguen por su grado y que los nodos 1 y 4 se distinguen al mirar sus vecinos de segundo nivel. |
| [07:33](https://www.youtube.com/watch?v=5vMEgYbka0A&t=453s) | **Nodos simétricos indistinguibles sin features** | Los nodos 1 y 2 son isomorfos en el grafo, así que no pueden distinguirse sin información de features. |
| [09:10](https://www.youtube.com/watch?v=5vMEgYbka0A&t=550s) | **El computation graph como árbol de cómputo** | Se define el computation graph de una GNN para un nodo como el árbol de agregaciones capa por capa sobre su vecindario. |
| [11:17](https://www.youtube.com/watch?v=5vMEgYbka0A&t=677s) | **Computation graphs idénticos implican embeddings iguales** | Con features iguales, los nodos 1 y 2 tienen el mismo computation graph y el mismo embedding, así que la GNN no puede separarlos. |
| [14:58](https://www.youtube.com/watch?v=5vMEgYbka0A&t=898s) | **Pregunta por nodos con computation graphs distintos** | Se pregunta si las GNNs pueden distinguir a los nodos 3, 4 y 5, que sí tienen computation graphs diferentes. |
| [17:04](https://www.youtube.com/watch?v=5vMEgYbka0A&t=1024s) | **Definición de función inyectiva** | Se define qué es una función inyectiva y por qué la GNN más expresiva debería asignar embeddings distintos a subárboles distintos. |
| [19:44](https://www.youtube.com/watch?v=5vMEgYbka0A&t=1184s) | **Árboles descomponibles nivel por nivel** | Un árbol puede caracterizarse nivel por nivel, por ejemplo contando hijos, y así diferenciarse de forma recursiva. |
| [21:48](https://www.youtube.com/watch?v=5vMEgYbka0A&t=1308s) | **Agregación inyectiva en cada capa** | Para no perder información al subir hacia la raíz, cada paso de agregación debe ser inyectivo sobre los vecinos. |
| [23:54](https://www.youtube.com/watch?v=5vMEgYbka0A&t=1434s) | **Resumen: cuándo una GNN distingue subárboles** | Se resume que los computation graphs son subárboles enraizados y que una GNN los distingue si todas sus agregaciones son inyectivas. |
