# Lecture 16.2 - Position-Aware Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 50 de 60 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=6ZFvToZUjGA)

## Resumen

La clase presenta las Position-Aware Graph Neural Networks, que buscan resolver las limitaciones de las GNN estándar en tareas donde la posición de un nodo dentro del grafo importa más que su estructura local. Para eso introduce un encoding posicional basado en distancias a anchor nodes y anchor sets elegidos al azar, y explica cómo usarlo como feature aumentada manteniendo la invarianza a permutaciones.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** tareas structure-aware vs. position-aware, limitación de GNNs para distinguir nodos simétricos, computation graph, anchor nodes, anchor sets, distancia mínima a un conjunto, encoding posicional, anchor sets de tamaño exponencial, invarianza a permutaciones, PGNN (Position-Aware GNN), expresividad de las GNN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6ZFvToZUjGA) | **Tareas structure-aware y position-aware en grafos** | Se distinguen las tareas donde la etiqueta depende de la estructura local del nodo de las que dependen de su posición global, con el ejemplo de detección de comunidades. |
| [01:42](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=102s) | **Por qué las GNN estándar fallan en posición** | Los nodos simétricos tienen el mismo computation graph y, sin features discriminativas, reciben el mismo embedding y la misma etiqueta. |
| [03:17](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=197s) | **Idea de anchors para triangular la posición** | Se propone usar nodos de referencia, como un sistema de coordenadas, para caracterizar la ubicación de cada nodo por sus distancias a ellos. |
| [04:20](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=260s) | **Anchor nodes y distancias como coordenadas** | Se ejemplifica con dos anchor nodes y dos nodos de interés, mostrando que sus distancias distintas permiten diferenciarlos. |
| [06:26](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=386s) | **Anchor sets y distancia mínima al conjunto** | Se generaliza el anchor a un conjunto de nodos, definiendo la distancia como la mínima a cualquier nodo del conjunto, lo que permite mayor precisión con pocas coordenadas. |
| [08:31](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=511s) | **Resumen del encoding posicional con anchor sets** | Cada dimensión del encoding corresponde a un anchor set aleatorio y guarda la distancia mínima del nodo a ese conjunto. |
| [09:34](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=574s) | **Tamaños de anchor sets y selección aleatoria** | Se propone usar anchor sets de tamaño que se duplica (1, 2, 4, 8...) con la mitad de cantidad en cada nivel, seleccionados uniformemente al azar. |
| [10:39](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=639s) | **Posición como feature aumentada de nodo** | El encoding posicional se concatena a los features del nodo, lo que funciona bien en la práctica. |
| [11:42](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=702s) | **Invarianza a permutaciones y PGNN** | Como las dimensiones dependen de anchors aleatorios, hay que usar operadores invariantes al orden, y se menciona el paper de Position-Aware GNN como solución más rigurosa. |
| [12:15](https://www.youtube.com/watch?v=6ZFvToZUjGA&t=735s) | **Mejora de la expresividad de las GNN** | La conclusión es que los nodos, además de su vecindario local, conocen su posición en el grafo, lo que aumenta la expresividad del modelo. |
