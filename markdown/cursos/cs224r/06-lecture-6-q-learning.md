# Lecture 6: Q-Learning

**CS224R — Deep Reinforcement Learning** · Clase 6 de 19 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=-7kv6jf0isQ)

## Resumen

Clase de Stanford CS224R que presenta Q-learning como método de RL basado en valor, sin aprender una política explícita. Se explica la policy iteration, la ecuación de Bellman de optimalidad, la exploración (epsilon-greedy, Boltzmann) y el algoritmo completo con replay buffer. Luego se ven los trucos prácticos de DQN (target networks, double DQN, n-step returns), aplicaciones y una guía para elegir entre PPO, DQN y SAC.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Q-function, value function, policy iteration, Bellman optimality equation, epsilon-greedy, replay buffer, target network, DQN, double DQN, overestimation, n-step returns, off-policy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-7kv6jf0isQ) | **Repaso de value functions y actor-critic** | Se recapitulan value functions, Q-functions, policy gradients y el actor-critic off-policy de la clase anterior, y se presentan los objetivos de hoy. |
| [04:13](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=253s) | **Ejercicio: política greedy sobre la Q-function** | Se plantea un ejemplo de navegación 2D para ver si tomar el arg max de Q^π produce una política mejor, peor u óptima. |
| [10:05](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=605s) | **Por qué el arg max siempre mejora la política** | Se discute que la nueva política es al menos tan buena como la anterior, el rol del discount factor, los backups con rewards sparse y las acciones continuas. |
| [16:30](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=990s) | **Policy iteration: evaluación y mejora** | Se formula el algoritmo iterativo de policy evaluation más policy improvement sin red de política explícita. |
| [19:46](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=1186s) | **De policy iteration a Q-learning** | Se reemplaza la muestra de a' por un max sobre acciones en el target y se deriva la Bellman optimality equation, explicando por qué conviene Q sobre V. |
| [26:17](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=1577s) | **Terminología y convergencia** | Se distingue la Bellman equation de la de optimalidad y se explica que la convergencia solo está garantizada en el caso tabular con buena exploración. |
| [29:00](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=1740s) | **Exploración: epsilon-greedy y Boltzmann** | Se explica por qué se necesita cobertura de acciones y se presentan las políticas de exploración epsilon-greedy y Boltzmann. |
| [33:49](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=2029s) | **Algoritmo completo con replay buffer** | Se arma el loop de Q-learning con replay buffer, gradientes sobre el L2 loss, off-policy y manejo del tamaño del buffer. |
| [40:42](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=2442s) | **Target networks y DQN** | Se estabiliza el entrenamiento congelando los parámetros del target y se presenta DQN jugando Atari desde píxeles, con consejos sobre la loss. |
| [44:38](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=2678s) | **Overestimation y double DQN** | Se muestra que DQN sobreestima los Q-values y cómo double DQN decorrelaciona el ruido usando redes distintas para elegir y evaluar la acción. |
| [53:06](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=3186s) | **N-step returns en Q-learning** | Se adaptan los n-step returns a Q-learning, con menor bias pero el problema de que los rewards vienen de otra política, y se ven soluciones posibles. |
| [57:55](https://www.youtube.com/watch?v=-7kv6jf0isQ&t=3475s) | **Aplicaciones y cuándo usar PPO, DQN o SAC** | Se muestran Atari y robot grasping como casos exitosos y se da una guía para elegir entre PPO, DQN y soft actor-critic, cerrando con un resumen. |
