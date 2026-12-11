# Lecture 16.3 - Identity-Aware Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 51 de 60 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=SJqWQGh__N8)

## Resumen

La clase presenta las limitaciones de las GNN clásicas en tareas sensibles a la estructura del grafo, como clasificación de nodos, link prediction y clasificación de grafos, donde nodos o grafos no isomorfos reciben el mismo embedding. Para resolverlo, introduce las Identity-Aware GNN (IDGNN), que colorean el nodo de interés y usan message passing heterogéneo, lo que les permite contar ciclos y superar el test de 1-WL. Cierra con un repaso de las anclas usadas en las position-aware GNN.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** GNN clásica, tareas structure-aware, computation graph, test de Weisfeiler-Lehman (1-WL), grafos no isomorfos, coloreo inductivo de nodos, message passing heterogéneo, Identity-Aware GNN (IDGNN), conteo de ciclos, link prediction, anclas (position-aware GNN)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=SJqWQGh__N8&t=4s) | **Introducción: de tareas position-aware a structure-aware** | Se recuerda que las GNN clásicas fallan en tareas de posición y se plantea pasar a tareas que dependen de la estructura. |
| [01:10](https://www.youtube.com/watch?v=SJqWQGh__N8&t=70s) | **Tres niveles de fallo de las GNN** | Se anticipa que las GNN fallan en tareas structure-aware a nivel de nodo, de link y de grafo, en casos de simetría extrema. |
| [01:41](https://www.youtube.com/watch?v=SJqWQGh__N8&t=101s) | **Fallo en clasificación de nodos por simetría** | Dos nodos con el mismo computation graph reciben el mismo embedding, por lo que no pueden tener etiquetas distintas. |
| [02:43](https://www.youtube.com/watch?v=SJqWQGh__N8&t=163s) | **Fallo en link prediction por simetría** | Dos posibles enlaces con computation graphs idénticos reciben la misma probabilidad, aunque en la realidad debería diferir. |
| [03:14](https://www.youtube.com/watch?v=SJqWQGh__N8&t=194s) | **Fallo a nivel de grafo: grafos no isomorfos** | Grafos distintos pero muy simétricos, con todos los nodos del mismo grado, obtienen el mismo embedding, lo que es un caso límite del test 1-WL. |
| [04:17](https://www.youtube.com/watch?v=SJqWQGh__N8&t=257s) | **Idea clave: coloreo del nodo de interés** | Se propone colorear el nodo que se quiere embeber para que el computation graph recuerde cuándo vuelve a ese nodo. |
| [05:22](https://www.youtube.com/watch?v=SJqWQGh__N8&t=322s) | **Por qué el coloreo es inductivo** | El coloreo solo marca el nodo de partida, por lo que el resultado no depende de la numeración o identidad de los nodos. |
| [07:03](https://www.youtube.com/watch?v=SJqWQGh__N8&t=423s) | **Coloreo aplicado a clasificación de nodos** | Se compara un nodo en un triángulo con uno en un cuadrado y se ve que, al colorear la raíz, sus computation graphs se vuelven distintos. |
| [08:39](https://www.youtube.com/watch?v=SJqWQGh__N8&t=519s) | **Coloreo aplicado a clasificación de grafos** | Los embeddings de nodos coloreados difieren y, al agregarlos, los embeddings de grafo también quedan separados. |
| [09:44](https://www.youtube.com/watch?v=SJqWQGh__N8&t=584s) | **Coloreo de pares de nodos en link prediction** | Al colorear ambos extremos del posible enlace se distinguen los computation graphs y se asignan probabilidades diferentes. |
| [10:48](https://www.youtube.com/watch?v=SJqWQGh__N8&t=648s) | **Cómo construir una IDGNN: planteo general** | Se resume que el coloreo de casos simétricos permite distinguirlos y se plantea cómo diseñar una GNN que use esa información. |
| [11:20](https://www.youtube.com/watch?v=SJqWQGh__N8&t=680s) | **Message passing heterogéneo según el color** | Se usan distintas funciones de agregación y transformación para nodos coloreados y no coloreados dentro de cada capa. |
| [12:57](https://www.youtube.com/watch?v=SJqWQGh__N8&t=777s) | **Por qué el message passing heterogéneo distingue nodos** | Con parámetros distintos por color, dos nodos con igual estructura pero distinto coloreo generan embeddings diferentes. |
| [13:59](https://www.youtube.com/watch?v=SJqWQGh__N8&t=839s) | **Comparación entre GNN clásica e IDGNN** | En la GNN clásica la información de color no existe, mientras que la IDGNN la conserva desde las hojas hasta la raíz. |
| [15:05](https://www.youtube.com/watch?v=SJqWQGh__N8&t=905s) | **IDGNN como contador de ciclos** | Se muestra que la IDGNN puede detectar si un nodo pertenece a ciclos de longitud 3 o 4 mediante el message passing. |
| [16:08](https://www.youtube.com/watch?v=SJqWQGh__N8&t=968s) | **Versión simplificada: conteo de ciclos como features** | Se agregan como features de nodo los conteos de ciclos por capa y se usa una GNN homogénea sin colores. |
| [17:43](https://www.youtube.com/watch?v=SJqWQGh__N8&t=1063s) | **Resumen de IDGNN y su expresividad** | Se explica que el coloreo puede aplicarse a cualquier arquitectura (GCN, GraphSAGE, GIN) y supera al test 1-WL. |
| [19:16](https://www.youtube.com/watch?v=SJqWQGh__N8&t=1156s) | **Repaso de anclas en position-aware GNN** | Se recuerda que la posición de un nodo se caracteriza por sus distancias a anclas de distintos tamaños. |
