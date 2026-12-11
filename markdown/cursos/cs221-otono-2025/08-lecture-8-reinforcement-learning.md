# Lecture 8: Reinforcement Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 8 de 20 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=34Hk2v2kwg4)

## Resumen

Clase de Stanford CS221 sobre reinforcement learning. Repasa los MDPs (policy evaluation, value iteration) y presenta el setting agente-entorno donde no se conoce el MDP. Recorre cuatro algoritmos: model-based value iteration, model-free Monte Carlo, SARSA y Q-learning, con la distinción on-policy vs off-policy.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** MDP, policy evaluation, value iteration, Q value, agente y entorno, exploración vs explotación, epsilon-greedy, model-based vs model-free, model-free Monte Carlo, bootstrapping, SARSA, Q-learning, on-policy vs off-policy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=34Hk2v2kwg4) | **Repaso de MDPs y el ejemplo del tranvía** | Se repasa la definición de un MDP (estados, sucesores, recompensas, discount), políticas, rollouts, utilidad y el flaky tram MDP. |
| [05:21](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=321s) | **Recurrencias de policy evaluation y value iteration** | Se derivan las recurrencias de V y Q para una política y para la política óptima, y cómo extraer pi star con argmax. |
| [10:51](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=651s) | **Setting de reinforcement learning: agente y entorno** | Se plantea RL como MDPs donde no se conocen transiciones ni recompensas, con el ciclo acción-recompensa-observación y la idea de reforzar buenas acciones. |
| [15:03](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=903s) | **Interfaz del agente y simulación** | Se define el agente con get action e incorporate feedback, un agente estático y la función simulate; se diferencia policy (estática) de agente (dinámico). |
| [21:38](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=1298s) | **Preguntas sobre agentes y recompensas** | Se aclara el rol de las recompensas, el reward sparse y la idea del agente como política que cambia en el tiempo. |
| [24:46](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=1486s) | **Model-based value iteration: estimar el MDP** | Se explora con una política aleatoria, se estiman transiciones y recompensas por conteos, y se corre value iteration sobre el MDP estimado. |
| [39:15](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=2355s) | **Explotación y resumen del enfoque model-based** | Se calcula la política óptima del MDP estimado, se compara con el MDP real y se discuten estados nuevos y la mejora de utilidad al explotar. |
| [45:39](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=2739s) | **Model-free Monte Carlo: estimar Q directamente** | Se estiman los Q values promediando utilidades de rollouts, con política epsilon-greedy y la recurrencia entre utilidades por paso. |
| [1:00:15](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=3615s) | **Model-free vs model-based y Q pi** | Se discute por qué model-free puede ser preferible, el debate con world models y que Monte Carlo estima Q pi y no el óptimo. |
| [1:06:14](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=3974s) | **SARSA y bootstrapping** | Se actualiza Q durante el rollout combinando la recompensa inmediata con la estimación actual del futuro mediante una actualización tipo gradiente. |
| [1:12:17](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=4337s) | **Q-learning: on-policy vs off-policy** | Q-learning estima Q de la política óptima usando el max sobre acciones siguientes, siendo off-policy, con un cambio mínimo respecto de SARSA. |
| [1:16:46](https://www.youtube.com/watch?v=34Hk2v2kwg4&t=4606s) | **Resumen y adelanto de la próxima clase** | Se resumen los cuatro algoritmos y se anticipa el caso de espacios de estados enormes. |
