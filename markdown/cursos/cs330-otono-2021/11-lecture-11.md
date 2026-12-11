# Lecture 11

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 11 de 18 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=gUutjhnc2Q4)

## Resumen

La clase introduce meta-reinforcement learning: aprender a resolver rápido una tarea nueva de RL a partir de pocos episodios de experiencia en tareas previas. Después compara dos familias de métodos: black box, con una policy recurrente que infiere la tarea desde su historial, y optimization-based, como MAML, que usa gradientes en el loop interno. Los ejemplos incluyen laberintos, locomoción de un cuadrúpedo y control por modelo en un robot real.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Meta-RL, MDP como tarea, Exploración vs adaptación, Support y query set, Black box meta-RL, RNN con hidden state entre episodios, RL², MAML, Policy gradients en el inner loop, Model-based RL adaptativo, Off-policy vs on-policy, Rewards dispersos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gUutjhnc2Q4) | **Logística: entregas y preguntas por Zoom** | Recordatorios sobre homework 3 y la opcional homework 4, y cómo hacer preguntas verbales por Zoom levantando la mano. |
| [00:37](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=37s) | **Repaso de RL y de multitarea** | Se recuerda el ciclo de RL (recolectar datos, estimar el return y mejorar el comportamiento) y cómo se relaciona con el meta-learning. |
| [03:14](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=194s) | **Definición del problema de meta-RL** | Se plantea aprender una tarea nueva con k episodios usando MDPs como tareas, la necesidad de explorar y adaptarse, y el ejemplo del laberinto con la variante online por time steps. |
| [11:43](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=703s) | **Por qué no usar métodos no paramétricos** | Los métodos no paramétricos están pensados para clasificación, así que con acciones continuas o sin una noción de clase no se aplican directamente a meta-RL. |
| [13:48](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=828s) | **Black box meta-RL: RNN sobre el historial** | Una policy recurrente recibe estados y rewards, mantiene el hidden state entre episodios y solo lo resetea al cambiar de tarea, lo que la diferencia del RL estándar. |
| [22:28](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=1348s) | **Entrenamiento black box con mini-batch de tareas** | Se recolectan rollouts por tarea, se guardan en un replay buffer y se optimiza con policy gradients o Q-learning, cuidando que las magnitudes de reward sean similares entre tareas. |
| [25:43](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=1543s) | **Arquitecturas: RL², attention y embeddings promediados** | Se comparan una RNN tipo RL² con TRPO y A3C, una arquitectura con attention y 1D convolutions, y una feedforward que promedia transiciones y usa SAC. |
| [31:01](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=1861s) | **Experimentos en laberintos: meta-test y generalización** | Se muestran videos del agente explorando y luego yendo directo a la meta en laberintos no vistos, con comparación frente a LSTM y una política aleatoria. |
| [37:49](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=2269s) | **Support y query set, y políticas de exploración distintas** | Se aclara que support y query se construyen sobre time steps y que la exploración puede requerir una política distinta, por ejemplo mirar un mapa antes de resolver la tarea. |
| [39:42](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=2382s) | **Off-policy vs on-policy en meta-training** | Se explica por qué los métodos value-based como SAC son mucho más eficientes en muestras que los policy gradients durante el meta-training, con resultados en control continuo. |
| [42:50](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=2570s) | **Multitarea, goals y diseño de rewards en black box** | Se relaciona black box meta-RL con multitask policies y goal-conditioned RL, y se discute cómo usar rewards densos en meta-training para aprender a resolver tareas con rewards dispersos, cerrando el bloque black box. |
| [48:10](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=2890s) | **Optimization-based meta-RL: elegir la inner loop** | Se introduce MAML en RL y se analizan las opciones para el loop interno: policy gradients, Q-learning o model-based RL. |
| [50:37](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=3037s) | **Trade-offs de policy gradients, Q-learning y model-based** | Policy gradients son ineficientes y fallan con rewards dispersos, Q-learning propaga poca información por paso, y model-based RL es un problema supervisado y eficiente cuando cambian las dinámicas. |
| [56:25](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=3385s) | **MAML con policy gradients: algoritmo y cuadrúpedo** | Se describe el algoritmo de recolección en dos pasos, la discusión sobre cómo aprender a explorar en el outer loop (ProMP) y el ejemplo de correr en distintas direcciones. |
| [1:05:08](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=3908s) | **MAML con model-based RL en adaptación online** | El modelo se adapta con las últimas k time steps y se replanifica en cada paso, con resultados en terrenos distintos y en un robot real con una pata deshabilitada. |
| [1:14:15](https://www.youtube.com/watch?v=gUutjhnc2Q4&t=4455s) | **Recap final y adelanto de la clase de exploración** | Se comparan black box y optimization-based, y se adelanta la clase del miércoles sobre aprender a explorar, junto con recordatorios de homework 3 y 4. |
