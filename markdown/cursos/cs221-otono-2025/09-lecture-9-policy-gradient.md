# Lecture 9: Policy Gradient

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 9 de 20 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=lOMNskWVeD8)

## Resumen

Segunda clase sobre reinforcement learning: se repasan los algoritmos basados en valores (SARSA, Q-learning) y se generalizan con function approximation para espacios de estados grandes. Luego se introducen los métodos de policy gradient (REINFORCE), su derivación matemática y el uso de baselines para reducir la varianza.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Q-learning, SARSA, on-policy vs off-policy, bootstrapping, function approximation, imitation learning, policy gradient, REINFORCE, log-derivative trick, varianza y control variates, baseline, actor-critic

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lOMNskWVeD8) | **Repaso del setting de RL** | Se recuerda el esquema agente-entorno, el MDP del tram, los rollouts y la utilidad como suma de recompensas descontadas. |
| [05:16](https://www.youtube.com/watch?v=lOMNskWVeD8&t=316s) | **Tipos de valores y enfoques de RL** | Se repasan v y q para pi y para la política óptima, y la distinción entre métodos model-based y model-free. |
| [08:32](https://www.youtube.com/watch?v=lOMNskWVeD8&t=512s) | **Targets, on-policy y off-policy** | Se explica la forma general de la actualización hacia un target y la diferencia entre full rollouts y bootstrapping. |
| [11:38](https://www.youtube.com/watch?v=lOMNskWVeD8&t=698s) | **Comparación de los cuatro algoritmos** | Se ubican value iteration, model-free Monte Carlo, SARSA y Q-learning según sus componentes y se discute SARSA versus Q-learning. |
| [16:59](https://www.youtube.com/watch?v=lOMNskWVeD8&t=1019s) | **Function approximation: motivación e ideas** | Se plantea por qué el enfoque tabular no escala a imágenes o texto y se parametriza Q con un modelo lineal o MLP. |
| [21:44](https://www.youtube.com/watch?v=lOMNskWVeD8&t=1304s) | **Implementación de Q-learning parametrizado** | Se implementa Q-learning con features one-hot, loss cuadrática contra el target y actualización por gradiente con PyTorch. |
| [29:19](https://www.youtube.com/watch?v=lOMNskWVeD8&t=1759s) | **Resultados y preguntas sobre convergencia** | Se comparan los valores aprendidos con los óptimos, se resume el enfoque y se discute por qué la loss cuadrática y la falta de garantías de convergencia. |
| [34:06](https://www.youtube.com/watch?v=lOMNskWVeD8&t=2046s) | **Métodos basados en política e imitation learning** | Se introduce la política como clasificador probabilístico y el imitation learning como aprendizaje supervisado con demostraciones. |
| [40:28](https://www.youtube.com/watch?v=lOMNskWVeD8&t=2428s) | **Probabilidad de una trayectoria y objetivo** | Se escribe la probabilidad de un rollout con la regla de la cadena y se plantea maximizar la utilidad esperada directamente. |
| [44:45](https://www.youtube.com/watch?v=lOMNskWVeD8&t=2685s) | **Derivación del policy gradient** | Se deriva el gradiente de la utilidad esperada con el truco del log y se aproxima la esperanza con una muestra. |
| [51:12](https://www.youtube.com/watch?v=lOMNskWVeD8&t=3072s) | **Algoritmo REINFORCE e intuición** | Se presenta REINFORCE como imitation learning ponderado por la utilidad y se resume el algoritmo on-policy. |
| [53:49](https://www.youtube.com/watch?v=lOMNskWVeD8&t=3229s) | **Implementación de REINFORCE** | Se implementa get_action con softmax y incorporate feedback con cross entropy por rollout, y se discute la inicialización. |
| [1:01:22](https://www.youtube.com/watch?v=lOMNskWVeD8&t=3682s) | **Reducción de varianza con control variates** | Se ilustra con un ejemplo numérico cómo restar un offset de media cero baja la varianza sin sesgar el estimador. |
| [1:07:14](https://www.youtube.com/watch?v=lOMNskWVeD8&t=4034s) | **Baselines, actor-critic y cierre** | Se muestra que un baseline dependiente del estado no sesga el gradiente, se mencionan actor-critic y bootstrapping, y se resumen los tres enfoques de RL. |
