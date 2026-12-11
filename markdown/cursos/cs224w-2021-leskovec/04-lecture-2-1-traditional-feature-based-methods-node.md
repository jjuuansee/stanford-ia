# Lecture 2.1 - Traditional Feature-based Methods: Node

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 4 de 47 · 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=3IS7UhNMQ3U)

## Resumen

La clase presenta los métodos tradicionales de machine learning en grafos, centrados en el diseño manual de features para predecir sobre nodos, aristas o grafos completos. Se enfoca en features de nodo: degree, distintas medidas de centralidad (eigenvector, betweenness y closeness), clustering coefficient y graphlets con el Graphlet Degree Vector. Al final resume qué tipo de predicción conviene con cada familia de features.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Tareas a nivel de nodo, arista y grafo, Features handcrafted en el pipeline clásico, Features de atributos vs. estructurales, Aprendizaje semi-supervisado en grafos, Node degree, Eigenvector centrality, Betweenness centrality, Closeness centrality, Clustering coefficient, Ego-network, Graphlets, Graphlet Degree Vector

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3IS7UhNMQ3U) | **Niveles de tareas en grafos** | Se presentan las tres escalas de predicción: a nivel de nodo, de arista (pares de nodos) y de grafo completo, con ejemplos como moléculas o código. |
| [00:34](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=34s) | **Pipeline clásico y features handcrafted** | Se explica que cada nodo tiene atributos propios y además features estructurales que describen su posición en la red, y que el pipeline tradicional primero vectoriza los datos y después entrena un clasificador clásico; también se anuncia el plan de la clase y el supuesto de grafos no dirigidos. |
| [04:53](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=293s) | **Ejemplo semi-supervisado de coloreo de nodos** | Con un ejemplo de nodos rojos y verdes que hay que extender a los grises, se muestra que el grado de cada nodo permite aprender la regla de coloreo, lo que motiva describir la estructura local. |
| [06:59](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=419s) | **Node degree y sus limitaciones** | Se define el grado como feature estructural simple, pero se señala que trata a todos los vecinos por igual y no distingue nodos con el mismo grado ubicados en partes distintas de la red. |
| [08:03](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=483s) | **Centralidad de autovector (eigenvector)** | Se introduce la idea de que un nodo es importante si está conectado con nodos importantes, se formula como problema de autovalores y se toma el autovector principal como medida de centralidad. |
| [11:09](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=669s) | **Betweenness centrality** | Se define la centralidad por intermediación como la fracción de caminos más cortos entre otros pares de nodos que pasan por un nodo, con un ejemplo numérico sobre los nodos C y D. |
| [13:18](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=798s) | **Closeness centrality** | Se define la cercanía como el inverso de la suma de las distancias más cortas desde un nodo a todos los demás, y se calcula un ejemplo comparando un nodo periférico con uno central. |
| [14:57](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=897s) | **Clustering coefficient y triángulos en el ego-network** | Se define el coeficiente de clustering como la proporción de aristas que existen entre los vecinos de un nodo, se muestran ejemplos de valores 1, 0.5 y 0, y se interpreta como el conteo de triángulos en el ego-network, relevante en redes sociales por el cierre de triángulos. |
| [19:12](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=1152s) | **Graphlets: definición y catálogo** | Se definen los graphlets como subgrafos conexos no isomórficos enraizados en un nodo, se muestra el catálogo de tamaño 2 a 5 nodos y se explica que la posición del nodo dentro del graphlet también importa. |
| [22:23](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=1343s) | **Graphlet Degree Vector** | Se define el Graphlet Degree Vector como el vector que cuenta cuántas veces participa un nodo en cada graphlet, con un ejemplo de cálculo que da el vector 2, 1, 0, 2, y se generaliza a 73 dimensiones para graphlets hasta 5 nodos. |
| [25:34](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=1534s) | **Ventajas del GDV para comparar vecindarios** | Se explica que el GDV describe la topología local hasta distancia cuatro y permite comparar con más detalle la similitud topológica entre dos nodos que con el grado o el clustering. |
| [26:05](https://www.youtube.com/watch?v=3IS7UhNMQ3U&t=1565s) | **Resumen: features de importancia vs. estructura** | Se resumen las features basadas en importancia (grado y centralidades), útiles para detectar nodos influyentes, y las basadas en estructura (grado, clustering y GDV), útiles para predecir el rol de un nodo, por ejemplo en la función de proteínas. |
