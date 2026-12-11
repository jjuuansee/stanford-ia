# Tutorial Session: Review of Q-Learning

**CS224R — Deep Reinforcement Learning** · Clase 18 de 19 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=07MQNMcxhZU)

## Resumen

Sesión de tutoría de CS224R sobre Q-Learning: repasa MDPs, funciones de valor, Q y advantage en un GridWorld tabular con dynamic programming. Luego pasa a Q-learning paramétrico, comparando TD con Monte Carlo y n-step (trade-off bias/varianza), y cierra con detalles prácticos como target networks, gradient clipping, Huber loss, replay buffer y overestimation con ensembles.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** MDP, Value function y Q function, Advantage, Bellman equation, Dynamic programming, TD vs Monte Carlo, n-step returns, Stitching, Target network y Polyak averaging, Huber loss, Replay buffer, Overestimation y double Q-learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=07MQNMcxhZU) | **Introducción y agenda de la sesión** | Se presenta el plan: MDPs, fitted Q iteration tabular, Q-learning paramétrico con bias/varianza y detalles prácticos. |
| [01:09](https://www.youtube.com/watch?v=07MQNMcxhZU&t=69s) | **Repaso de MDPs y GridWorld** | Se define el framework agente-entorno con estados, acciones, transiciones, reward, discount factor y horizonte, usando un GridWorld como ejemplo. |
| [02:41](https://www.youtube.com/watch?v=07MQNMcxhZU&t=161s) | **Value function, Q function y advantage** | Se definen V pi, Q pi y la advantage como la diferencia entre Q y V, y cómo se relacionan. |
| [04:20](https://www.youtube.com/watch?v=07MQNMcxhZU&t=260s) | **Bellman equation y dynamic programming tabular** | Se convierte la Bellman equation en una iteración que propaga valor desde los estados terminales a toda la grilla. |
| [08:01](https://www.youtube.com/watch?v=07MQNMcxhZU&t=481s) | **Preguntas: Bellman, Monte Carlo e inicialización** | Se aclara la diferencia entre la ecuación óptima y la iteración, cómo distinguir DP de Monte Carlo, y que Q0 se inicializa en cero. |
| [11:14](https://www.youtube.com/watch?v=07MQNMcxhZU&t=674s) | **Valores y políticas óptimas en GridWorld** | Se muestran V, Q star y la política óptima como argmax de Q, y se discute cuándo conviene aprender Q frente a solo la política. |
| [14:56](https://www.youtube.com/watch?v=07MQNMcxhZU&t=896s) | **Advantage óptima y política subóptima** | Se explica que la advantage de la política óptima es cero o negativa y se contrasta Q star con Q pi para actor-critic. |
| [18:07](https://www.youtube.com/watch?v=07MQNMcxhZU&t=1087s) | **De tabular a Q functions paramétricas** | Se motiva el uso de redes neuronales por generalización y se comparan las parametrizaciones de V, Q continua y Q discreta. |
| [21:21](https://www.youtube.com/watch?v=07MQNMcxhZU&t=1281s) | **Q-learning como regresión: Monte Carlo vs TD** | Se deriva en la pizarra la estimación Monte Carlo de V y se la convierte en un target TD de un paso, con su sesgo y menor varianza. |
| [27:30](https://www.youtube.com/watch?v=07MQNMcxhZU&t=1650s) | **n-step returns y trade-off bias/varianza** | Se generaliza la expansión a n pasos y se compara visualmente el backup TD con los rollouts Monte Carlo. |
| [32:10](https://www.youtube.com/watch?v=07MQNMcxhZU&t=1930s) | **Stitching con dynamic programming** | Se muestra cómo DP combina trayectorias parciales en un entorno maze para hallar caminos óptimos no vistos. |
| [33:16](https://www.youtube.com/watch?v=07MQNMcxhZU&t=1996s) | **Semi-gradient y target networks** | Se explica el stop gradient en el target y los updates hard o soft (Polyak averaging) para estabilizar la regresión. |
| [38:26](https://www.youtube.com/watch?v=07MQNMcxhZU&t=2306s) | **Gradient clipping y Huber loss** | Se presentan técnicas para estabilizar el entrenamiento: clipping de gradientes y Huber loss como mezcla de L1 y L2. |
| [40:01](https://www.youtube.com/watch?v=07MQNMcxhZU&t=2401s) | **Replay buffer** | Se explica el almacenamiento de transiciones para romper correlaciones temporales, evitar recency bias y mejorar la eficiencia de muestras. |
| [42:37](https://www.youtube.com/watch?v=07MQNMcxhZU&t=2557s) | **Overestimation por el operador max** | Se muestra que ruido de media cero en Q produce sobreestimación positiva tras el max y se propaga con el bootstrapping. |
| [47:52](https://www.youtube.com/watch?v=07MQNMcxhZU&t=2872s) | **Ensembles de críticos y double Q-learning** | Se mitiga la sobreestimación con un mínimo sobre un ensemble de críticos, con aplicaciones en RL offline y reward modeling. |
