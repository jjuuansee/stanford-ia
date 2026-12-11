# Lecture 4.2 - PageRank: How to Solve?

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 11 de 47 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=rK2ZBmQHVVs)

## Resumen

El video explica cómo calcular PageRank usando power iteration: se parte de un vector de importancias y se lo actualiza iterativamente hasta que se estabiliza. Después muestra los dos problemas que rompen el método, dead ends y spider traps, y cómo los random teleports con factor beta los resuelven, para llegar a la ecuación final y a un ejemplo numérico.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** PageRank, Power iteration, Matriz de transición estocástica por columnas, Dead ends, Spider traps, Random teleports, Factor beta, Norma L1 y criterio de convergencia, Random walk (intuición), Matriz G de Google, Eigenvector principal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rK2ZBmQHVVs) | **Cómo resolver PageRank con power iteration** | Se presenta la idea de partir de importancias iniciales y actualizarlas iterativamente hasta que el vector se estabilice. |
| [01:35](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=95s) | **Power iteration: fórmula, criterio de parada y norma L1** | Se escribe la regla r = M·r, se define el corte cuando los cambios son menores a epsilon usando la norma L1 y se menciona que alcanzan unas 50 iteraciones. |
| [03:10](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=190s) | **Escalabilidad y ejemplo numérico de tres nodos** | Se explica por qué el método escala a grafos del tamaño de la web y se muestra la convergencia en un grafo chico hasta importancias de 6/15, 6/15 y 3/15. |
| [04:44](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=284s) | **Tres preguntas que plantea el método** | Se plantean las dudas sobre si el método converge, a qué converge y si los resultados son razonables. |
| [05:15](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=315s) | **Problemas: dead ends y spider traps** | Con ejemplos se muestra que los dead ends hacen que la importancia se escape del grafo y que los spider traps absorben toda la importancia. |
| [07:53](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=473s) | **Solución: random teleports con probabilidad beta** | El random walker sigue un link con probabilidad beta (típicamente entre 0.8 y 0.9) y salta a una página al azar con probabilidad 1 - beta, para no quedar atrapado. |
| [09:27](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=567s) | **Teleports para dead ends y por qué resuelven ambos problemas** | En un dead end se teleporta con probabilidad 1 para recuperar la estocasticidad de la matriz, y se aclara que el spider trap es un problema de resultado y no matemático. |
| [12:03](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=723s) | **Ecuación final de PageRank y su forma matricial** | Se presenta la ecuación de Page y Brin con beta y 1/N, se la escribe como G = beta·M + (1 - beta)·1/N y se explica la intuición del random walk sin simularlo. |
| [16:20](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=980s) | **Ejemplo numérico de tres nodos con beta 0.8** | Se arma la matriz G de un grafo chico con un spider trap, se itera r hasta obtener 7/33, 5/33 y 21/33, y se muestra que subir beta baja la importancia del nodo trampa. |
| [17:56](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=1076s) | **Interpretación de PageRank en un grafo más grande** | Con un grafo de ejemplo se analiza por qué importan tanto la cantidad como la calidad de los inlinks, y por qué todos los nodos tienen importancia distinta de cero. |
| [19:58](https://www.youtube.com/watch?v=rK2ZBmQHVVs&t=1198s) | **Resumen: PageRank, power iteration y teleports** | Se resume que PageRank se calcula iterando r = G·r y que los teleports uniformes resuelven dead ends y spider traps a la vez. |
