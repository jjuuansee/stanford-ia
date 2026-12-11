# Markov Decision Processes 2 - Reinforcement Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 20 de 60 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=HpaHTfY52RQ)

## Resumen

La clase introduce el aprendizaje por refuerzo como la forma de estimar un MDP o directamente sus valores cuando no se conocen transiciones ni recompensas. Repasa Monte Carlo, SARSA y Q-learning, el dilema entre exploración y explotación, y la aproximación de funciones para estados grandes. Cierra con deep RL y sus aplicaciones.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** MDP, política (policy), Q_pi y Q_opt, Monte Carlo basado en modelo, Monte Carlo sin modelo, bootstrapping, SARSA, Q-learning, on-policy vs off-policy, exploración vs explotación, epsilon-greedy, function approximation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HpaHTfY52RQ) | **Introducción: RL dentro del marco de modelos e inferencia** | Se ubica el aprendizaje por refuerzo como la parte de aprendizaje que estima el MDP, después de los modelos y los algoritmos de inferencia vistos antes. |
| [02:09](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=129s) | **Repaso de MDP: estados, acciones y utilidad** | Se recuerda la estructura del MDP como grafo con estados, acciones, chance nodes, transiciones, recompensas y factor de descuento, y cómo se define la utilidad de un episodio. |
| [05:47](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=347s) | **Valores V y Q de una política y sus recurrencias** | Se definen V_pi y Q_pi como utilidades esperadas y se muestran las recurrencias que las relacionan. |
| [07:22](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=442s) | **Juego práctico y formalización agente-entorno** | Un voluntario juega un juego de reglas desconocidas para ilustrar RL, y después se formaliza el paradigma agente-entorno y se contrasta con los MDP resueltos offline. |
| [12:44](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=764s) | **Algoritmos de RL y Monte Carlo basado en modelo** | Se presenta la familia de algoritmos y el enfoque basado en modelo, que estima transiciones y recompensas a partir de datos y después aplica value iteration. |
| [19:07](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=1147s) | **El problema de la exploración** | Se muestra por qué una política fija no alcanza para descubrir todos los estados y por qué la exploración es el desafío central de RL. |
| [21:14](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=1274s) | **Monte Carlo sin modelo: estimar Q directamente** | Se explica que, si se conociera Q_opt, no haría falta el modelo, y se introduce Monte Carlo model-free para estimar Q_pi promediando utilidades observadas. |
| [27:43](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=1663s) | **On-policy vs off-policy y promedios incrementales** | Se distingue entre estimar la política que se sigue y una distinta, y se muestra que el promedio se puede escribir como actualización incremental e interpretar como SGD. |
| [37:53](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=2273s) | **Ejemplo de Monte Carlo en el volcano y su varianza** | Se corre el algoritmo sobre el juego del volcano con política aleatoria y se observa que la estimación es insesgada pero con mucha varianza. |
| [41:39](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=2499s) | **Bootstrapping y SARSA** | Se introduce el bootstrapping, que actualiza usando la estimación propia en lugar de la utilidad completa, y se explica SARSA con sus diferencias de sesgo, varianza y momento de actualización. |
| [47:02](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=2822s) | **Quiz sobre Q_opt y Q-learning** | Se hace una pregunta sobre qué algoritmos estiman Q_opt y se presenta Q-learning como versión off-policy que usa el máximo sobre acciones. |
| [55:13](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=3313s) | **Exploración vs explotación y epsilon-greedy** | Se comparan los extremos de solo explotar o solo explorar y se propone epsilon-greedy como balance práctico, con una analogía a la vida cotidiana. |
| [1:01:01](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=3661s) | **Generalización con function approximation** | Se reemplaza la tabla de Q por una función lineal con pesos y features, que conecta las actualizaciones de Q-learning con regresión lineal por SGD. |
| [1:07:24](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=4044s) | **Feedback parcial, estado y resumen del bloque** | Se resume lo visto y se compara RL con supervised learning y multi-armed bandits según si hay feedback parcial o estado. |
| [1:11:09](https://www.youtube.com/watch?v=HpaHTfY52RQ&t=4269s) | **Deep RL, policy gradient y aplicaciones** | Se describen deep RL con redes neuronales para Q, métodos de policy gradient y actor-critic, y ejemplos como Atari, AlphaGo, TD-Gammon y scheduling. |
