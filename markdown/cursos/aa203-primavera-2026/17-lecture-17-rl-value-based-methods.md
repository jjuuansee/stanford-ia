# Lecture 17: RL Value-Based Methods

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 17 de 19 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=zanXSI7zSws)

## Resumen

Clase de Stanford AA203 sobre métodos de aprendizaje por refuerzo basados en valor (model-free). Se pasa de Monte Carlo control a Sarsa y Q-learning, se discute la diferencia entre on-policy y off-policy con ejemplos de gridworld, y se introduce value function approximation hasta llegar a DQN con experience replay y target networks.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Monte Carlo vs TD learning, Generalized policy iteration, Sarsa, Q-learning, On-policy vs off-policy, Epsilon-greedy, Behavior policy y target policy, Value function approximation, Fitted Q iteration, Deep Q-Networks (DQN), Experience replay, Target network y Polyak averaging

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zanXSI7zSws) | **Repaso: prediction, control y aprendizaje por interacción** | Se recuerdan dynamic programming, Monte Carlo y TD learning como formas de estimar valores sin conocer la dinámica, y se presenta el plan de la clase. |
| [06:26](https://www.youtube.com/watch?v=zanXSI7zSws&t=386s) | **Generalized policy iteration y Monte Carlo control** | Se retoma el esquema que alterna policy evaluation y policy improvement, instanciado como Monte Carlo control con política epsilon-greedy. |
| [09:01](https://www.youtube.com/watch?v=zanXSI7zSws&t=541s) | **Ventajas de TD sobre Monte Carlo** | TD tiene menor varianza, permite updates online de un paso y funciona con secuencias incompletas, lo que motiva reemplazar Monte Carlo por TD en el control. |
| [11:45](https://www.youtube.com/watch?v=zanXSI7zSws&t=705s) | **Algoritmo Sarsa y su pseudocódigo** | Se define el TD backup para Q functions usando la quíntupla (s, a, r, s', a') y se recorre el pseudocódigo con política epsilon-greedy. |
| [16:43](https://www.youtube.com/watch?v=zanXSI7zSws&t=1003s) | **Ejemplo del windy gridworld** | Se analiza la política óptima en un gridworld con viento, las curvas de entrenamiento de Sarsa y por qué Monte Carlo puede fallar sin episodios terminados. |
| [23:34](https://www.youtube.com/watch?v=zanXSI7zSws&t=1414s) | **On-policy vs off-policy y por qué importa** | Se definen behavior y target policy y se justifica el off-policy: aprender de otros agentes, reusar datos viejos y separar exploración de explotación. |
| [29:29](https://www.youtube.com/watch?v=zanXSI7zSws&t=1769s) | **Del Sarsa off-policy a Q-learning** | Se deriva Q-learning usando como target la acción greedy, de modo que el TD target pasa a usar el máximo de Q en el estado siguiente. |
| [34:50](https://www.youtube.com/watch?v=zanXSI7zSws&t=2090s) | **Pseudocódigo de Q-learning y aclaraciones** | Se repasa el algoritmo y se aclara qué acciones genera la behavior policy y cuál se usa de forma ficticia para el target. |
| [37:30](https://www.youtube.com/watch?v=zanXSI7zSws&t=2250s) | **Cliff walking: Sarsa frente a Q-learning** | Se compara en un gridworld con precipicio cómo Sarsa converge a una política epsilon-greedy más segura y Q-learning a la óptima, aunque rinda peor durante el entrenamiento. |
| [46:02](https://www.youtube.com/watch?v=zanXSI7zSws&t=2762s) | **Escalar con value function approximation** | Se explica el problema de memoria y curse of dimensionality de las tablas y se propone aproximar V y Q con funciones paramétricas. |
| [50:59](https://www.youtube.com/watch?v=zanXSI7zSws&t=3059s) | **Arquitecturas para aproximar V y Q** | Se comparan tres formas de representar la función (estado→V, estado-acción→Q, estado→Q de todas las acciones) y sus implicancias computacionales para el argmax. |
| [55:48](https://www.youtube.com/watch?v=zanXSI7zSws&t=3348s) | **Regresión con targets MC y TD** | Se plantea el aprendizaje de parámetros como regresión con gradient descent usando el return o el TD target como etiqueta, y se llega a fitted Q iteration. |
| [1:04:33](https://www.youtube.com/watch?v=zanXSI7zSws&t=3873s) | **Fitted Q-learning en el esquema general de RL** | Se ubica fitted Q-learning dentro del esqueleto de generar muestras, ajustar el Q y mejorar la política. |
| [1:05:38](https://www.youtube.com/watch?v=zanXSI7zSws&t=3938s) | **Deep Q-Networks (DQN) en Atari** | Se presenta DQN, que usa redes convolucionales sobre imágenes para producir un valor Q por cada acción posible. |
| [1:08:22](https://www.youtube.com/watch?v=zanXSI7zSws&t=4102s) | **Experience replay y target network fija** | Se explican los dos trucos que estabilizan DQN: decorrelacionar transiciones con un replay buffer y fijar un target network actualizado con retraso o con Polyak averaging. |
