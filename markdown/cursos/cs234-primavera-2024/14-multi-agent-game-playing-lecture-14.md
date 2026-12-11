# Multi-Agent Game Playing · Lecture 14

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 14 de 16 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=UgANzoWc0nc)

## Resumen

La clase repasa cómo usar upper confidence bounds en bandits frente a RL y después explica Monte Carlo Tree Search (MCTS), UCT y su uso en AlphaGo y AlphaZero. Muestra cómo la búsqueda por simulación se combina con una red neuronal que predice política y valor, y cómo el self-play genera datos de entrenamiento.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Upper Confidence Bound (UCB), Monte Carlo Tree Search (MCTS), Expectimax, Rollouts Monte Carlo, UCT, PUCT, Self-play, Densidad de recompensa, Red con cabezas de política y valor, Temperatura (tau) en la raíz, AlphaGo y AlphaZero

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UgANzoWc0nc) | **Repaso de UCB en bandits frente a RL** | Se revisan las respuestas de un quiz sobre upper confidence bounds y se explica por qué, aunque el modelo de recompensa sea conocido, en RL no conviene siempre actuar de forma greedy. |
| [05:48](https://www.youtube.com/watch?v=UgANzoWc0nc&t=348s) | **Logística del curso: quiz y office hours** | Se anuncian el quiz de multiple choice que cubre todo el curso, los office hours y la fecha de la evaluación. |
| [06:53](https://www.youtube.com/watch?v=UgANzoWc0nc&t=413s) | **Historia de AlphaGo y motivación del problema** | Se presenta el logro de DeepMind al vencer a expertos en Go antes de lo esperado y por qué este tipo de RL es distinto al que se vio antes, centrado en computación. |
| [08:27](https://www.youtube.com/watch?v=UgANzoWc0nc&t=507s) | **Búsqueda por simulación y rollouts Monte Carlo** | Se plantea decidir solo para el estado actual usando rollouts desde cada acción con una política por defecto, lo que implica tener un modelo de dinámica y recompensa y hacer un paso de mejora de política. |
| [13:57](https://www.youtube.com/watch?v=UgANzoWc0nc&t=837s) | **Expectimax y backups sobre el árbol** | Se construye un árbol de acciones y estados, con promedios en los nodos de estado y máximos en los de acción, para aproximar los backups de Bellman con horizonte H. |
| [17:40](https://www.youtube.com/watch?v=UgANzoWc0nc&t=1060s) | **Costo exponencial y estimación por muestreo** | Se muestra que expandir todo el árbol escala como S por A a la H, por lo que conviene muestrear estados siguientes para estimar esperanzas con promedios. |
| [19:16](https://www.youtube.com/watch?v=UgANzoWc0nc&t=1156s) | **Monte Carlo Tree Search: idea general** | Se describe MCTS como búsqueda que muestrea partes del árbol desde el estado raíz y elige la acción de mayor valor estimado en la raíz. |
| [20:21](https://www.youtube.com/watch?v=UgANzoWc0nc&t=1221s) | **Cuándo conviene MCTS: horizonte y espacio de acciones** | Se discute un quiz sobre cuándo MCTS no es buena opción, por ejemplo con horizontes cortos y espacios pequeños donde conviene dynamic programming, y por qué el espacio de acciones grande sigue siendo un problema. |
| [24:34](https://www.youtube.com/watch?v=UgANzoWc0nc&t=1474s) | **UCT: un bandit por nodo del árbol** | Cada nodo de estado se trata como un multi-armed bandit con una cota superior de confianza por acción, combinando retornos Monte Carlo con un término de exploración. |
| [32:27](https://www.youtube.com/watch?v=UgANzoWc0nc&t=1947s) | **Árboles desbalanceados, acciones grandes y paralelización** | Se explica cómo UCT expande selectivamente las ramas prometedoras, sus limitaciones cuando hay muchísimas acciones y por qué las simulaciones se pueden paralelizar. |
| [35:20](https://www.youtube.com/watch?v=UgANzoWc0nc&t=2120s) | **AlphaGo: documental y contexto histórico** | Se muestra un fragmento del documental sobre el match contra Lee Sedol y se comenta que las estrategias descubiertas difieren de las humanas. |
| [38:00](https://www.youtube.com/watch?v=UgANzoWc0nc&t=2280s) | **Reglas de Go y juego adversarial de suma cero** | Se explican las reglas básicas de Go, la recompensa binaria al final de la partida y por qué el problema es minimax y no expectimax. |
| [41:14](https://www.youtube.com/watch?v=UgANzoWc0nc&t=2474s) | **Self-play y densidad de recompensa** | Se presentan los componentes de AlphaZero, como self-play y búsqueda, y se analiza por qué jugar contra un rival de igual nivel da una señal de recompensa más útil, con preguntas sobre juegos estocásticos y generalización. |
| [50:14](https://www.youtube.com/watch?v=UgANzoWc0nc&t=3014s) | **PUCT: prior de la red y fórmula de selección** | Se describe la red que produce política y valor, el término U con prior P y decaimiento, y el Q promedio de los valores de los estados alcanzados, incluyendo la diferencia entre nodos y estados. |
| [57:03](https://www.youtube.com/watch?v=UgANzoWc0nc&t=3423s) | **Evaluación con la red y backups del árbol** | Al llegar a una hoja se usa V(s) de la red en lugar de rollouts completos, y ese valor se propaga hacia la raíz actualizando los Q y los conteos. |
| [1:00:10](https://www.youtube.com/watch?v=UgANzoWc0nc&t=3610s) | **Política en la raíz y juego automático** | Se define la política de la raíz a partir de los conteos de visitas con temperatura tau, se muestrea una acción y el juego avanza hasta el final, con truncamiento automático de partidas. |
| [1:04:19](https://www.youtube.com/watch?v=UgANzoWc0nc&t=3859s) | **Entrenamiento de la red con resultados de partidas** | Los targets de política provienen de las visitas del árbol y el de valor del resultado final, con una red de dos cabezas entrenada como aprendizaje supervisado sobre estados que incluyen historia reciente. |
| [1:08:00](https://www.youtube.com/watch?v=UgANzoWc0nc&t=4080s) | **Ablaciones: arquitectura y valor de MCTS** | Se comparan arquitecturas con los mismos datos y se muestra que, sin MCTS encima de la red, el rendimiento cae mucho, lo que muestra la importancia del cálculo local. |
| [1:11:41](https://www.youtube.com/watch?v=UgANzoWc0nc&t=4301s) | **Sin datos humanos y cierre de la clase** | Se resalta que AlphaZero aprende sin datos humanos y descubre estrategias distintas, se menciona AlphaTensor y se anuncia que la próxima clase trata sobre recompensas en RL. |
