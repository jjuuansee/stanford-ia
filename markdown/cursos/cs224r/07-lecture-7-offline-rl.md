# Lecture 7: Offline RL

**CS224R — Deep Reinforcement Learning** · Clase 7 de 19 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=lRDaXnPIzks)

## Resumen

Clase de Stanford CS224R sobre offline RL: cómo aprender una política a partir de un dataset fijo sin recolectar datos nuevos. Se explica el problema del distribution shift y la sobreestimación de Q en acciones out-of-distribution, y se presentan métodos de imitation learning ponderado (AWR, AWAC) e Implicit Q-Learning con expectile regression.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** offline RL, distribution shift, behavior policy, out-of-distribution actions, sobreestimación de Q, filtered imitation learning, advantage-weighted regression, trajectory stitching, AWAC, expectile regression, Implicit Q-Learning, bootstrapping / TD

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lRDaXnPIzks) | **Repaso de RL online y value functions** | Se repasan policy gradients, actor-critic y las tres formas de ajustar value functions: Monte Carlo, TD bootstrapping y Q-functions off-policy. |
| [08:15](https://www.youtube.com/watch?v=lRDaXnPIzks&t=495s) | **Q-learning vs soft actor-critic** | Respuesta a una pregunta sobre la diferencia del target en Q-learning, que usa el max sobre la siguiente acción para aprender el Q de la política óptima. |
| [09:48](https://www.youtube.com/watch?v=lRDaXnPIzks&t=588s) | **Por qué offline RL: motivación y casos** | Se plantea el setup de aprender de un dataset fijo y casos donde conviene: manejo, medicina y reutilización de datos entre experimentos. |
| [13:50](https://www.youtube.com/watch?v=lRDaXnPIzks&t=830s) | **Formalización: behavior policy y distribution shift** | Se define el dataset como generado por una behavior policy pi beta y se señala el distribution shift entre esa política y la aprendida. |
| [19:24](https://www.youtube.com/watch?v=lRDaXnPIzks&t=1164s) | **Por qué falla un algoritmo off-policy offline** | Se muestra cómo un Q-function inicializado al azar sobreestima acciones out-of-distribution y la política las explota. |
| [26:18](https://www.youtube.com/watch?v=lRDaXnPIzks&t=1578s) | **Mitigar la sobreestimación y stitching** | Se discute por qué imitation learning evita acciones fuera de distribución y cómo offline RL puede combinar partes de trayectorias (stitching). |
| [30:04](https://www.youtube.com/watch?v=lRDaXnPIzks&t=1804s) | **Baseline: filtered imitation learning** | Se propone imitar solo las trayectorias con recompensa en el top percentil como baseline simple de offline RL. |
| [32:42](https://www.youtube.com/watch?v=lRDaXnPIzks&t=1962s) | **Imitación ponderada por advantage exponenciado** | Se introduce el objetivo que pondera el log-likelihood por exp(advantage), aproxima una restricción KL y permite stitching. |
| [40:08](https://www.youtube.com/watch?v=lRDaXnPIzks&t=2408s) | **Advantage-weighted regression con Monte Carlo** | Se estima el advantage con value function por Monte Carlo y se analiza el caso de datos determinísticos, donde se recae en imitation learning. |
| [49:30](https://www.youtube.com/watch?v=lRDaXnPIzks&t=2970s) | **Algoritmo AWR completo y sus límites** | Se resume el algoritmo con su hiperparámetro de temperatura, sus ventajas de simplicidad y la limitación de estimar el advantage solo de pi beta. |
| [52:14](https://www.youtube.com/watch?v=lRDaXnPIzks&t=3134s) | **AWAC: bootstrapping con acciones del dataset** | Se usa a' muestreada del dataset en el target TD para evitar consultar Q en acciones fuera de distribución. |
| [53:47](https://www.youtube.com/watch?v=lRDaXnPIzks&t=3227s) | **Expectile regression para superar a pi beta** | Se propone una pérdida asimétrica que ajusta un percentil de la distribución de retornos para estimar el valor de una política mejor que la del dataset. |
| [1:02:28](https://www.youtube.com/watch?v=lRDaXnPIzks&t=3748s) | **Implicit Q-Learning y preguntas** | Se arma IQL ajustando V con expectile loss y Q con MSE, luego se extrae la política con AWR, y se discute el rol de lambda. |
| [1:06:18](https://www.youtube.com/watch?v=lRDaXnPIzks&t=3978s) | **Resumen y recomendaciones prácticas** | Se cierra con los puntos clave de offline RL, la recomendación de IQL u filtered BC como baseline y la variante IDQL con diffusion policies. |
