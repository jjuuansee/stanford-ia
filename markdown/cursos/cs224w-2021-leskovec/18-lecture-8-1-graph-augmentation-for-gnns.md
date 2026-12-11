# Lecture 8.1 - Graph Augmentation for GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 18 de 47 · 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=1A6VoEkQnhQ)

## Resumen

La clase retoma las GNN y explica por qué el grafo de entrada no tiene por qué coincidir con el computation graph óptimo. Presenta técnicas de graph augmentation: aumentar las features de los nodos (constantes, one-hot o estructurales como conteo de ciclos y grado) y modificar la estructura del grafo (virtual edges, virtual nodes y muestreo de vecinos).

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** graph augmentation, computation graph, message passing, feature augmentation, constant node features, one-hot encoding de nodos, expresividad vs. inductividad, conteo de ciclos como feature, virtual edges (A + A²), virtual nodes, neighborhood sampling, nodos de alto grado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1A6VoEkQnhQ) | **Bienvenida y contexto de la clase** | El profesor anuncia que seguirá con las decisiones de diseño de las graph neural networks y que al final verá el entrenamiento. |
| [00:34](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=34s) | **Repaso de GNN, computation graph y operadores** | Se recuerda que cada nodo define su propio computation graph a partir de su vecindario, con las funciones de message passing, agregación y combinación. |
| [02:43](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=163s) | **Plan de la clase: augmentation de grafos** | Se presentan los temas del día: augmentation de features y de estructura, y luego objetivos de aprendizaje y entrenamiento. |
| [03:15](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=195s) | **Por qué el grafo de entrada no es el computation graph ideal** | Se explica que la traducción del grafo de entrada al computation graph no tiene por qué ser uno a uno y que puede modificarse. |
| [04:21](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=261s) | **Problemas del grafo y mapa de técnicas** | Se listan los problemas de grafos sin features, muy ralos, muy densos o demasiado grandes, y se anticipan las técnicas de feature y structure augmentation. |
| [05:59](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=359s) | **Feature augmentation: constant features para nodos sin atributos** | Se propone asignar el mismo valor a todos los nodos, de modo que la agregación cuente vecinos a cada nivel y capture algo de la estructura. |
| [08:09](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=489s) | **One-hot IDs: poder expresivo frente a costo e inductividad** | Se asigna un vector one-hot único a cada nodo, lo que da alta expresividad pero exige conocer todo el grafo y escala mal en tamaño. |
| [12:17](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=737s) | **Features estructurales: contar ciclos para distinguir nodos** | Se muestra con un ejemplo que una GNN sin features discriminativas no puede distinguir si un nodo está en un ciclo de largo 3 o de largo 4. |
| [15:59](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=959s) | **Conteo de ciclos, grado, clustering y PageRank como features** | Se propone agregar al vector de cada nodo el número de ciclos de distintos largos, junto con grado, coeficiente de clustering y centralidades vistas antes. |
| [18:09](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1089s) | **Augmentation de estructura: virtual edges con A + A²** | Se conectan vecinos a dos saltos sumando la potencia de la matriz de adyacencia, lo que acorta la distancia de message passing y permite menos capas. |
| [20:49](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1249s) | **Virtual nodes para grafos muy ralos** | Se agrega un nodo virtual conectado a varios nodos para que pares lejanos se comuniquen en pocos pasos. |
| [22:30](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1350s) | **Grafos densos y el problema de los nodos de alto grado** | Se plantea que agregar mensajes de millones de vecinos, como en redes sociales, se vuelve muy costoso. |
| [23:33](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1413s) | **Neighborhood sampling: muestrear vecinos en el message passing** | Se propone elegir un subconjunto de vecinos por capa en lugar de usar todos, con el trade-off entre eficiencia y pérdida de información. |
| [25:10](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1510s) | **Muestreo cambiante por capa y robustez del modelo** | Se explica que re-muestrear entre capas o épocas da robustez ante aristas faltantes y que en esperanza el resultado se aproxima al caso con todos los vecinos. |
| [26:13](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1573s) | **Escalar GNNs a grafos masivos con sampling** | Se muestra que, con nodos de decenas de millones de vecinos, muestrear los más importantes reduce mucho el tamaño del computation graph. |
| [27:17](https://www.youtube.com/watch?v=1A6VoEkQnhQ&t=1637s) | **Aplicaciones industriales y cierre del tema** | Se menciona que estas técnicas son clave en sistemas de recomendación y redes sociales con miles de millones de nodos y aristas. |
