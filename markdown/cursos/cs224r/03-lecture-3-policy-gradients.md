# Lecture 3: Policy Gradients

**CS224R — Deep Reinforcement Learning** · Clase 3 de 19 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=KCAOXd4IO9o)

## Resumen

Clase de Stanford CS224R que presenta policy gradients como primer algoritmo de online RL. Se deriva el gradiente de REINFORCE con el log-derivative trick, se mejora su varianza con reward-to-go y baselines, y se cierra con la versión off-policy usando importance sampling para tomar varios pasos de gradiente por batch.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** policy gradient, REINFORCE, log-derivative trick, online vs offline RL, reward-to-go, baseline, varianza del gradiente, surrogate objective, on-policy vs off-policy, importance sampling, recompensas densas vs sparse, trial and error

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KCAOXd4IO9o) | **Repaso y objetivos de la clase** | Se recapitula el problema de RL, el imitation learning y la diferencia entre algoritmos offline y online, y se anticipa que hoy se ve policy gradients. |
| [03:08](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=188s) | **Esquema de un algoritmo de RL online** | Se inicializa la policy, se recolectan datos, se mejora la policy con ese batch y se repite, estimando el objetivo promediando recompensas de rollouts. |
| [05:51](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=351s) | **Planteo del objetivo y por qué es difícil derivarlo** | Se define J(theta) como esperanza sobre trayectorias y se explica que no se puede derivar a través del sampling ni de la dinámica desconocida. |
| [08:30](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=510s) | **Derivación con el log-derivative trick** | Usando que grad log p = grad p / p se reescribe el gradiente como una esperanza estimable con muestras. |
| [13:09](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=789s) | **Gradiente de log p(tau) y vanilla policy gradient** | Los términos de estado inicial y dinámica desaparecen, quedando la suma de grad log pi por la recompensa: el gradiente de REINFORCE. |
| [18:34](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=1114s) | **Algoritmo REINFORCE y preguntas de implementación** | Se resume el loop de muestrear, estimar el gradiente y actualizar, y se aclara cómo se calcula con backward pass y autodiff. |
| [21:14](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=1274s) | **Intuición: imitation learning ponderado por reward** | El gradiente imita los propios rollouts de la policy, aumentando la probabilidad de acciones con alta recompensa y bajando la de las malas. |
| [27:02](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=1622s) | **Ejemplo del humanoide y alta varianza** | Con un reward de velocidad y una policy mala, el gradiente puede reforzar caerse hacia adelante, mostrando que es ruidoso. |
| [31:14](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=1874s) | **Reward-to-go: usar solo recompensas futuras** | Por causalidad, cada acción solo se pondera con las recompensas desde t en adelante, reduciendo la varianza. |
| [37:36](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=2256s) | **Segundo ejemplo: sensibilidad a la escala del reward** | Si todas las recompensas son positivas se refuerzan incluso trayectorias mediocres, y si son todas negativas no hay gradiente positivo. |
| [41:46](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=2506s) | **Baselines y prueba de que no sesgan** | Restar una constante como el reward promedio no cambia el gradiente en esperanza (es unbiased) pero reduce la varianza. |
| [48:38](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=2918s) | **Ejemplo de doblar la campera y recompensas sparse** | Con reward sparse el gradiente es idéntico para los fracasos, por lo que funciona mejor con batches grandes y recompensas densas. |
| [52:20](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=3140s) | **Surrogate objective e implementación** | Se implementa una loss sustituta tipo cross-entropy o squared error para hacer un solo forward y backward pass, y se resume lo visto. |
| [55:01](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=3301s) | **On-policy vs off-policy** | El gradiente exige datos de la policy actual, lo que obliga a recolectar datos tras cada paso, motivando una versión off-policy. |
| [56:41](https://www.youtube.com/watch?v=KCAOXd4IO9o&t=3401s) | **Importance sampling y policy gradient off-policy** | Se pondera por el cociente new/old policy para tomar varios pasos de gradiente por batch, con el problema de productos de ratios y su aproximación; se cierra anticipando actor-critic y PPO. |
