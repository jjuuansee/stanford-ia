# Value Alignment · Lecture 16

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 16 de 16 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=eenJzay5aLo)

## Resumen

Es la última clase de CS234 (Stanford, 2024), dedicada al repaso de las preguntas del quiz final y a una reflexión sobre qué es el aprendizaje por refuerzo y cuándo conviene usarlo. Se analizan casos reales como AlphaTensor, el control de plasma y el testeo de COVID en fronteras, y se cierra con los desafíos abiertos del campo.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** PPO (Proximal Policy Optimization), On-policy vs off-policy, Importance sampling, Alignment y autonomía del usuario, Monte Carlo tree search y AlphaZero, Aprendizaje PAC y regret, Offline RL y pesimismo, Distribution shift, Bandits por lotes con delay y Thompson sampling, Actor-critic con simulador, Eficiencia de datos vs computación, Modelos, valores y políticas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eenJzay5aLo) | **Introducción y repaso de preguntas del quiz** | Se presenta la clase final y se repasan las primeras preguntas del quiz, con foco en PPO y en cuándo las actualizaciones son on-policy u off-policy. |
| [03:47](https://www.youtube.com/watch?v=eenJzay5aLo&t=227s) | **Alignment, autonomía y paternalismo en el quiz** | Se discute la pregunta sobre preferencias individuales, utilidad social y autonomía, con el ejemplo de decisiones dañinas como fumar y las dudas de los estudiantes. |
| [08:34](https://www.youtube.com/watch?v=eenJzay5aLo&t=514s) | **Monte Carlo tree search y AlphaZero** | Se aclara que MCTS sirve tanto para modelos Markov como no Markov, que el muestreo evita enumerar estados y que UCT es una variante de MCTS usada en AlphaZero. |
| [11:45](https://www.youtube.com/watch?v=eenJzay5aLo&t=705s) | **Preguntas sobre PAC, regret y offline RL** | Se repasan las garantías de los algoritmos PAC, la diferencia entre epsilon-óptimo y óptimo, el regret lineal y por qué offline RL es útil en salud y contextos de alto riesgo. |
| [17:03](https://www.youtube.com/watch?v=eenJzay5aLo&t=1023s) | **Objetivos del curso y evaluación de algoritmos** | Se recuerdan los objetivos de la materia y los criterios para evaluar algoritmos de RL, como regret, sample complexity, complejidad computacional y el trade-off entre exploración y explotación. |
| [19:06](https://www.youtube.com/watch?v=eenJzay5aLo&t=1146s) | **Ejercicio: formular AlphaTensor, plasma y testeo COVID** | Se propone a los estudiantes clasificar tres dominios (bandit o multi-step, online u offline, estados, acciones y recompensas) y discutir qué algoritmos usarían. |
| [34:06](https://www.youtube.com/watch?v=eenJzay5aLo&t=2046s) | **AlphaTensor como problema multi-step de RL** | Se explica que AlphaTensor busca algoritmos de multiplicación de matrices con la mínima cantidad de pasos correctos, usando MCTS con redes de política y valor solo durante el entrenamiento. |
| [40:22](https://www.youtube.com/watch?v=eenJzay5aLo&t=2422s) | **Control de plasma de fusión con actor-critic** | Se analiza el uso de un simulador de alta fidelidad, un actor simple para tiempo real y un critic complejo offline, además de penalizar regiones inseguras dentro de la función de recompensa. |
| [48:12](https://www.youtube.com/watch?v=eenJzay5aLo&t=2892s) | **Testeo COVID en fronteras como bandit por lotes** | Se modela la asignación de tests como un bandit repetido con resultados retrasados de 24 horas, restricciones de capacidad y el problema de usar métricas de largo plazo como recompensa. |
| [52:22](https://www.youtube.com/watch?v=eenJzay5aLo&t=3142s) | **Características del RL y espectro online-offline** | Se destaca que las acciones cambian la distribución de datos, lo que genera distribution shift, y se comparan bandits, MDP generales y Markov, además de los escenarios online y offline. |
| [54:26](https://www.youtube.com/watch?v=eenJzay5aLo&t=3266s) | **Off-policy, extrapolación y pesimismo** | Se repasan las formas de controlar el error por extrapolación, como el clipping de PPO, DAgger, pessimistic Q-learning, CQL y MOPO, y se recuerda que el problema sigue abierto. |
| [58:08](https://www.youtube.com/watch?v=eenJzay5aLo&t=3488s) | **Modelos, valores y políticas: dónde representar incertidumbre** | Se argumenta que la incertidumbre es más fácil de representar en un modelo de dinámica porque es un problema de predicción, mientras que la Q-function y la política son más útiles para decidir. |
| [1:01:19](https://www.youtube.com/watch?v=eenJzay5aLo&t=3679s) | **Computación versus eficiencia de datos** | Se explica que con un simulador datos y cómputo son equivalentes, mientras que con datos limitados hay que invertir más cómputo para exprimirlos, y que en tiempo real el cómputo es una restricción. |
| [1:02:53](https://www.youtube.com/watch?v=eenJzay5aLo&t=3773s) | **Desafíos abiertos: robustez e hiperparámetros** | Se señala que RL no tuvo el mismo impacto que otras áreas por la falta de métodos robustos, la dificultad de elegir hiperparámetros online y la necesidad de tuning automático. |
| [1:04:55](https://www.youtube.com/watch?v=eenJzay5aLo&t=3895s) | **Desafíos abiertos: MDP, multitarea, feedback y multiagente** | Se plantea si el formalismo MDP es el mejor marco, la utilidad de aprender muchas tareas juntas, los feedbacks más ricos como lenguaje o preferencias, y los escenarios multiagente y de system identification. |
| [1:08:31](https://www.youtube.com/watch?v=eenJzay5aLo&t=4111s) | **Cierre: impacto social y cursos avanzados en Stanford** | Se invita a usar el decision making basado en datos para mejorar la sociedad, se recomiendan cursos avanzados de RL y bandits en Stanford y se anuncia la sesión de posters del miércoles. |
