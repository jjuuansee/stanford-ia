# Lecture 13.2 - Network Communities

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 33 de 47 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=mJQrtXZT5pw)

## Resumen

La clase introduce la detección de comunidades en redes: primero muestra ejemplos reales (el club de karate de Zachary, la publicidad online y los equipos de la NCAA) donde aparecen grupos densamente conectados. Después define la métrica modularity Q, que compara las aristas internas de cada grupo con las esperadas en un modelo nulo de configuración, y anticipa que el próximo paso es buscar particiones que maximicen esa métrica.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** comunidades en redes, Granovetter: lazos fuertes y débiles, Zachary's Karate Club, modularity (Q), modelo nulo, configuration model, grafo rewired (multigrafo), número esperado de aristas k_i·k_j/2m, rango de modularity entre -1 y 1, maximización de modularity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mJQrtXZT5pw) | **Repaso de Granovetter y definición de comunidad** | Se recuerda que las redes se forman con clusters de conexiones fuertes internas y débiles entre grupos, y se define comunidad como un conjunto de nodos con muchas aristas internas y pocas externas. |
| [01:39](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=99s) | **Club de karate de Zachary y el corte mínimo** | Se presenta el caso del club de karate que se dividió en dos grupos y cómo la red original ya mostraba esa partición, que se puede encontrar minimizando las aristas que cruzan entre dos conjuntos. |
| [03:14](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=194s) | **Publicidad online: grupos en grafo bipartito** | Se modela la relación anunciantes-keywords como un grafo bipartito, donde aparecen microcluster de anunciantes que pujan por los mismos intereses, como el de apuestas. |
| [04:46](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=286s) | **Equipos de la NCAA y conferencias como comunidades** | Un grafo de equipos de fútbol americano que juegan entre sí revela, tras aplicar un método de detección, grupos que coinciden con las conferencias. |
| [05:50](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=350s) | **Transición del ejemplo a la formalización con modularity** | Se anuncia que para identificar conjuntos de nodos muy conectados hace falta una métrica que mida qué tan bien una red está particionada en comunidades. |
| [06:56](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=416s) | **Idea de modularity: aristas internas frente al azar** | Dada una partición, modularity suma por grupo la cantidad de aristas internas menos las que se esperarían en un modelo nulo aleatorio, de modo que un grupo significativo tiene más aristas de las esperadas. |
| [07:57](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=477s) | **Configuration model como modelo nulo** | Se retoma el configuration model, que reconecta aleatoriamente los extremos de las aristas manteniendo el grado de cada nodo, y se lo propone como modelo nulo para modularity. |
| [09:32](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=572s) | **Derivación de las aristas esperadas k_i·k_j/2m** | Se calcula la probabilidad de que dos nodos se conecten en el modelo aleatorio: cada extremo de i elige a j con probabilidad k_j/2m, de donde sale el valor esperado k_i·k_j/2m. |
| [11:36](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=696s) | **Verificación de que el modelo conserva m y los grados** | Se suma el valor esperado sobre todos los pares de nodos y se comprueba que da m, lo que confirma que el modelo preserva la distribución de grados y el número total de aristas. |
| [13:13](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=793s) | **Fórmula de modularity con el modelo nulo** | Se escribe modularity como la suma sobre los grupos de la diferencia entre aristas reales y esperadas entre pares de nodos, normalizada por 1/2m. |
| [14:47](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=887s) | **Rango de modularity y cómo interpretarlo** | Se explica que Q va de -1 a 1, que valores altos indican grupos internos muy densos y que, en la práctica, Q mayor a 0.3 o 0.7 sugiere una estructura de comunidades significativa. |
| [15:50](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=950s) | **Recap de la definición de modularity** | Se resume la métrica: suma de aristas reales menos esperadas dentro de cada grupo, usando el configuration model como modelo nulo y normalizando por el número de aristas. |
| [17:22](https://www.youtube.com/watch?v=mJQrtXZT5pw&t=1042s) | **Maximizar modularity para hallar comunidades** | Se plantea que, con modularity como función objetivo, la pregunta siguiente es cómo buscar entre todas las particiones la que tenga el puntaje más alto. |
