# Policy Search 1 · Lecture 5

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 5 de 16 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=L6OVEmV3NcE)

## Resumen

La clase repasa algunas afirmaciones de verdadero/falso sobre convergencia en Q-learning y DQN, y después introduce los métodos de policy search, que optimizan directamente una política parametrizada. Se deriva el policy gradient con el likelihood ratio y el score function, y se presentan REINFORCE, el uso de baselines y la relación con PPO.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** policy search, política estocástica, aliasing / partial observability, CMA-ES (optimización sin gradientes), likelihood ratio, score function, policy gradient theorem, REINFORCE, baseline, varianza del estimador, estructura temporal (reward-to-go), actor-critic

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=L6OVEmV3NcE) | **Repaso de verdadero/falso sobre Q-learning y DQN** | Se revisan tres afirmaciones sobre convergencia de Q-learning tabular, TD en batch equivalente a certainty equivalence, y por qué DQN no garantiza converger al Q óptimo (realizability). |
| [03:50](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=230s) | **Policy search: motivación y aplicaciones** | Se introduce la idea de buscar directamente una política sin representar la función de valor, con ejemplos como visuomotor policies, REINFORCE en NLP y PPO usado en ChatGPT. |
| [08:21](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=501s) | **Políticas parametrizadas y vistas de RL** | Se define una política parametrizada por theta, se comparan los enfoques value-based, policy-based y actor-critic, y se aclara que no se usa aprendizaje basado en modelo. |
| [10:58](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=658s) | **Políticas estocásticas: rock-paper-scissors y aliasing** | Se muestra con rock-paper-scissors que el óptimo puede ser estocástico, y con un robot en un grid con estados indistinguibles que la aleatoriedad ayuda ante la observabilidad parcial. |
| [17:16](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=1036s) | **Optimización sin gradientes: CMA-ES y exoskeletons** | Se plantea el problema como optimización de la función de valor sobre los parámetros, y se ven métodos sin gradiente como CMA-ES con el ejemplo de exoskeletons personalizados. |
| [24:03](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=1443s) | **Policy gradient y robots cuadrúpedos** | Se explica que el objetivo en MDPs episódicos solo garantiza óptimos locales, y se describe el ejemplo histórico de robots cuadrúpedos que aprendieron a caminar más rápido con diferencias finitas. |
| [28:49](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=1729s) | **Ventajas de policy-based y políticas diferenciables** | Se resumen las ventajas (convergencia a óptimos locales, espacios continuos, políticas estocásticas) y las limitaciones (ineficiencia y alta varianza), y se presentan políticas softmax y Gaussianas. |
| [31:31](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=1891s) | **Gradiente de la política mediante likelihood ratio** | Se escribe el valor como esperanza sobre trayectorias y se aplica el truco de log-derivada para obtener un gradiente que se puede estimar con muestras. |
| [40:31](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=2431s) | **Descomposición de trayectorias y score function** | Se descompone la probabilidad de la trayectoria en términos de la política y la dinámica, y se muestra que la dinámica desaparece del gradiente, por lo que no hace falta conocer el modelo. |
| [48:07](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=2887s) | **Score functions de softmax y Gaussianas** | Se calcula en forma cerrada el score function para una política softmax con features lineales y para una Gaussiana, y se menciona que con redes neuronales se usa autodiff. |
| [53:14](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=3194s) | **Pregunta de comprobación y policy gradient theorem** | Se resuelve la pregunta sobre qué requiere el likelihood ratio (ninguna de las opciones: la recompensa no necesita ser diferenciable ni el proceso Markov) y se presenta el policy gradient theorem con Q-functions. |
| [58:39](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=3519s) | **Varianza del estimador y estructura temporal** | Se explica que el estimador es insesgado pero ruidoso, y que usar la estructura temporal (las decisiones futuras no afectan recompensas pasadas) reduce la varianza sin introducir sesgo. |
| [1:03:19](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=3799s) | **Algoritmo REINFORCE** | Se presenta REINFORCE como Monte Carlo policy gradient, que actualiza los parámetros al final de cada episodio con el score function multiplicado por el retorno desde cada paso. |
| [1:04:53](https://www.youtube.com/watch?v=L6OVEmV3NcE&t=3893s) | **Baselines para reducir varianza y cierre hacia PPO** | Se introduce el baseline dependiente solo del estado, que reduce la varianza sin sesgar el gradiente (se prueba la próxima clase), y se anuncia PPO para el Homework 2. |
