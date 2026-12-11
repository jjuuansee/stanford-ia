# Lecture 11: Games II

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 11 de 20 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=9CKRoKFdS5Y)

## Resumen

Clase de CS221 sobre juegos de dos jugadores. Primero se usa TD learning y self-play para aprender la función de evaluación (con ejemplos históricos como Samuel, TD-Gammon y AlphaGo Zero), y después se pasa a juegos simultáneos: estrategias mixtas, el minimax theorem de von Neumann y los Nash equilibria en juegos de suma no cero como el dilema del prisionero.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** minimax, alpha-beta pruning, evaluation function, TD learning, SARSA, self-play, value network, simultaneous games, mixed strategy, minimax theorem, Nash equilibrium, dilema del prisionero

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9CKRoKFdS5Y) | **Repaso de minimax y evaluation functions** | Se repasan minimax, alpha-beta pruning y las evaluation functions manuales, y se plantea la pregunta de si se puede aprender la evaluation function con reinforcement learning. |
| [03:13](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=193s) | **Repaso de valores V y Q, y SARSA** | Se recuerdan V pi y Q pi, el update de SARSA con bootstrapping y cómo se lee una policy a partir de Q-values. |
| [09:11](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=551s) | **Por qué V alcanza en juegos y por qué usar RL** | En juegos las transiciones son conocidas, así que desde V se puede leer la policy; se usa RL por el tamaño exponencial del espacio de estados y la function approximation. |
| [14:34](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=874s) | **TD learning con function approximation** | Se define TD learning como el análogo de SARSA para V pi, con target bootstrapped, squared loss y gradiente sin diferenciar a través del target. |
| [19:50](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=1190s) | **Implementación de TD learning y resumen** | Se muestra el código en el problema del tram, cómo se obtiene la policy desde V y por qué el algoritmo es on-policy y usa bootstrapping. |
| [24:04](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=1444s) | **TD learning para juegos y self-play** | Agente y oponente comparten la misma value function: el agente hace argmax y el oponente argmin sobre los estados sucesores. |
| [26:43](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=1603s) | **Ejemplo: Backgammon y features del estado** | Se explican las reglas de Backgammon, el rol de los dados como policy fija y cómo se convierte el tablero en un feature vector para una value function lineal o un MLP. |
| [33:02](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=1982s) | **Historia: Samuel, TD-Gammon y AlphaGo Zero** | Recorrido por ejemplos históricos de aprendizaje por self-play, con cada vez menos ingeniería de features y más datos y cómputo. |
| [37:51](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=2271s) | **Juegos simultáneos y two-finger Morra** | Se introducen los juegos simultáneos de suma cero, donde el game tree ya no sirve, junto con el payoff matrix y las estrategias puras y mixtas. |
| [44:32](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=2672s) | **Valor del juego y práctica en parejas** | Se define el valor del juego para dos mixed strategies, se calculan ejemplos numéricos y los estudiantes juegan a Morra. |
| [49:21](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=2961s) | **Quién juega primero: estrategias puras y mixtas** | Se analiza el efecto de ir primero o segundo, y se ve que quien va segundo nunca necesita randomizar. |
| [56:22](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=3382s) | **Resolver el minimax con mixed strategies** | Se calcula la estrategia óptima de A (p = 7/12) igualando los payoffs de las dos respuestas puras de B, con valor del juego de -1/12. |
| [1:02:13](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=3733s) | **Minimax theorem de von Neumann** | Con mixed strategies ir primero o segundo da el mismo valor, se calcula con linear programming y revelar la estrategia óptima no perjudica. |
| [1:06:06](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=3966s) | **Juegos de suma no cero y dilema del prisionero** | Se presentan los juegos no zero-sum, el dilema del prisionero y el concepto de Nash equilibrium con el teorema de existencia de Nash. |
| [1:12:18](https://www.youtube.com/watch?v=9CKRoKFdS5Y&t=4338s) | **Resumen y cierre del bloque de juegos** | Se contrastan el minimax theorem y los Nash equilibria, se recomienda un curso de teoría de juegos y se anuncia la próxima unidad de Bayesian networks. |
