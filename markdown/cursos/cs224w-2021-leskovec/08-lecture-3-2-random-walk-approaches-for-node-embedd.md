# Lecture 3.2-Random Walk Approaches for Node Embeddings

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 8 de 47 · 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=Xv0wRy66Big)

## Resumen

La clase explica cómo aprender embeddings de nodos usando random walks: se busca que nodos que co-ocurren en caminatas aleatorias queden cerca en el espacio vectorial. Se detalla el objetivo de máxima verosimilitud, el costo del softmax y su aproximación con negative sampling, y el optimizador SGD. Por último presenta node2vec, con random walks sesgados por los parámetros p y q para balancear exploración local y global.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** node embeddings, random walk, softmax, sigmoid, producto punto como similitud, máxima verosimilitud, negative sampling, gradient descent, stochastic gradient descent, DeepWalk, node2vec, parámetros p y q

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Xv0wRy66Big) | **Embeddings de nodos y similitud por random walks** | Se presenta la idea de aprender un vector por nodo y una probabilidad predicha de que un nodo v aparezca en un random walk que parte de u. |
| [00:34](https://www.youtube.com/watch?v=Xv0wRy66Big&t=34s) | **Funciones softmax y sigmoid** | Softmax normaliza exponenciales para obtener una distribución de probabilidad, funcionando como un máximo suave; sigmoid lleva reales al rango (0,1). |
| [02:08](https://www.youtube.com/watch?v=Xv0wRy66Big&t=128s) | **Definición de random walk en el grafo** | Un random walk avanza eligiendo al azar un vecino en cada paso, generando una secuencia de nodos visitados que puede repetir aristas. |
| [03:14](https://www.youtube.com/watch?v=Xv0wRy66Big&t=194s) | **Similitud como co-ocurrencia en random walks** | El objetivo es que el producto punto entre embeddings se aproxime a la probabilidad de que dos nodos co-ocurran en un mismo random walk. |
| [04:22](https://www.youtube.com/watch?v=Xv0wRy66Big&t=262s) | **Por qué usar random walks** | Los random walks son expresivos y flexibles: capturan vecindad local y de orden superior, y evitan considerar todos los pares de nodos. |
| [05:25](https://www.youtube.com/watch?v=Xv0wRy66Big&t=325s) | **Vecindario de un nodo y objetivo de verosimilitud** | Se define el vecindario N_R(u) como los nodos visitados desde u y se plantea maximizar la suma de log-probabilidades de esos vecinos. |
| [06:59](https://www.youtube.com/watch?v=Xv0wRy66Big&t=419s) | **Vecindario como multiconjunto y pasos del método** | Se simulan random walks cortos desde cada nodo, se arma un multiconjunto de nodos visitados y se optimizan los embeddings para predecir ese vecindario. |
| [08:37](https://www.youtube.com/watch?v=Xv0wRy66Big&t=517s) | **Softmax sobre productos punto** | La probabilidad de que v esté en el vecindario de u se modela con softmax sobre el producto punto entre sus embeddings, normalizado sobre todos los nodos. |
| [10:14](https://www.youtube.com/watch?v=Xv0wRy66Big&t=614s) | **Costo cuadrático del softmax** | La doble sumatoria sobre todos los nodos hace que el cálculo sea O(\|V\|²), lo que lo vuelve prohibitivo en redes grandes. |
| [11:17](https://www.youtube.com/watch?v=Xv0wRy66Big&t=677s) | **Negative sampling como aproximación** | En lugar de normalizar sobre todos los nodos, se usa una función log-sigmoid con k ejemplos negativos muestreados. |
| [12:52](https://www.youtube.com/watch?v=Xv0wRy66Big&t=772s) | **Muestreo de negativos por grado y valor de k** | Los negativos se eligen con probabilidad proporcional al grado del nodo, y en la práctica se usan entre 5 y 20 muestras. |
| [13:56](https://www.youtube.com/watch?v=Xv0wRy66Big&t=836s) | **Gradient descent: idea general** | Se inicializan los embeddings al azar y se da un paso en dirección opuesta al gradiente de la función, controlado por el learning rate. |
| [15:00](https://www.youtube.com/watch?v=Xv0wRy66Big&t=900s) | **Stochastic gradient descent** | SGD estima el gradiente con un solo nodo o un pequeño lote en lugar de todo el conjunto, logrando actualizaciones mucho más rápidas. |
| [16:03](https://www.youtube.com/watch?v=Xv0wRy66Big&t=963s) | **Resumen del método DeepWalk** | Se recapitulan los pasos: random walks desde cada nodo, armado de vecindarios y optimización con SGD y negative sampling. |
| [17:04](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1024s) | **Limitaciones del random walk uniforme y motivación de node2vec** | El random walk uniforme puede ser restrictivo, por lo que se propone un random walk más expresivo que define vecindarios con más flexibilidad. |
| [18:07](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1087s) | **Exploración BFS vs DFS en la red** | Se compara explorar en profundidad, que da una vista global, con explorar en anchura, que da una vista local, y cómo node2vec permite combinarlas. |
| [20:16](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1216s) | **Parámetros p y q del random walk sesgado** | El parámetro p controla la probabilidad de volver al nodo previo y q controla si el recorrido se aleja o se queda cerca; es un random walk de segundo orden. |
| [21:51](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1311s) | **Probabilidades no normalizadas de transición** | Desde el nodo actual se asignan pesos 1/p para volver, 1 para la misma distancia y 1/q para alejarse, que luego se normalizan para elegir el siguiente paso. |
| [23:26](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1406s) | **Algoritmo de node2vec y complejidad** | Se generan random walks sesgados de largo fijo y se optimiza el mismo objetivo con negative sampling; la complejidad es lineal y los pasos son paralelizables. |
| [24:57](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1497s) | **Limitaciones y trabajos posteriores** | El método necesita un embedding separado por nodo, lo que escala mal con redes grandes; se mencionan variantes de random walks y de optimización. |
| [25:27](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1527s) | **Resumen de nociones de similitud en grafos** | Se contrasta la similitud directa por aristas o vecindad con la similitud dada por nodos visitados en random walks desde un nodo inicial. |
| [26:30](https://www.youtube.com/watch?v=Xv0wRy66Big&t=1590s) | **Qué método elegir y escalabilidad** | Ningún método gana en todos los casos: node2vec va mejor en clasificación de nodos y otros en link prediction, y los random walks escalan a redes medianas. |
