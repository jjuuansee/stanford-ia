# Lecture 4.3 - Random Walk with Restarts

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 12 de 47 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=HbzQzUaJ_9I)

## Resumen

La clase presenta extensiones de PageRank para medir proximidad entre nodos en un grafo, usando como ejemplo recomendaciones de productos o películas con un grafo bipartito de usuarios e ítems. Explica personalized PageRank y random walk with restarts, que se diferencian en el conjunto de teleport, y cómo calcularlos por simulación o por power iteration.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** PageRank, Personalized PageRank, Random walk with restarts, Teleport set, Grafo bipartito usuarios-ítems, Proximidad en grafos, Common neighbors, Matriz de adyacencia estocástica, Power iteration, Distribución límite, Eigenvector principal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HbzQzUaJ_9I) | **Introducción a PageRank extendido** | Se presentan random walk with restarts y personalized PageRank como extensiones de la idea de PageRank vista antes. |
| [00:37](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=37s) | **Recomendaciones con grafo bipartito usuarios-ítems** | Se modela la relación entre usuarios y productos o películas como un grafo bipartito, para recomendar ítems similares al que mira el usuario. |
| [01:42](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=102s) | **Limitaciones de shortest path y common neighbors** | Se muestra que la distancia más corta y el conteo de vecinos comunes no capturan bien la relación entre ítems en todos los casos. |
| [03:17](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=197s) | **PageRank y teleport como medida de importancia** | Se recuerda que PageRank rankea nodos por importancia y que el random surfer teletransporta uniformemente a cualquier nodo. |
| [03:52](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=232s) | **Personalized PageRank y teleport a un conjunto S** | El teleport vuelve a un subconjunto de nodos de interés S en lugar de a todo el grafo, y se lleva al caso extremo de un solo nodo. |
| [05:29](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=329s) | **Random walk with restarts y conteo de visitas** | Se explica cómo simular la caminata aleatoria, contar visitas a cada nodo y reiniciar con cierta probabilidad alpha hacia los nodos de consulta. |
| [06:33](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=393s) | **Ejemplo gráfico de la caminata en bipartito** | Se recorre paso a paso una caminata desde el nodo query Q, alternando entre usuarios e ítems y decidiendo si reiniciar. |
| [07:34](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=454s) | **Pseudocódigo del random walk with restarts** | Se presenta el algoritmo: elegir vecinos al azar, incrementar el contador de visitas, lanzar una moneda sesgada y reiniciar en los nodos query, uniformemente o por peso. |
| [08:08](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=488s) | **Por qué las visitas miden proximidad** | Los nodos más cercanos reciben más visitas porque hay más caminos cortos, más vecinos comunes y menos reinicios. |
| [08:41](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=521s) | **Cálculo equivalente con power iteration** | Se muestra que la misma proximidad se puede calcular con la matriz de transición con teleport y power iteration, en lugar de simular la caminata. |
| [09:12](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=552s) | **Ventajas del enfoque: simple y escalable** | Se destaca que el método considera muchos factores de conexión, como caminos, fuerza, directitud y grado de los nodos, y es simple y escalable. |
| [10:15](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=615s) | **Resumen de PageRank, personalized y RWR** | Se comparan las tres variantes según el vector de teleport: todos los nodos, un subconjunto o un único nodo, siendo la misma power iteration. |
| [11:51](https://www.youtube.com/watch?v=HbzQzUaJ_9I&t=711s) | **Resumen matemático: eigenvector, distribución límite y votos** | Se resume que la distribución límite del surfer es el eigenvector principal de la matriz M, y que la visión de álgebra lineal, random walk y links como votos llevan al mismo problema y a power iteration. |
