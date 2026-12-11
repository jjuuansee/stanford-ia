# Lecture 9

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 9 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=_ND7muYS9qY)

## Resumen

La clase repasa los algoritmos de aprendizaje por refuerzo basados en value functions y Q-functions, desde policy iteration hasta Q-learning y fitted Q-iteration, con ejemplos como QT-Opt para grasping. Después pasa a aprendizaje multitarea (imitation learning, Q-learning multitarea, PCGrad) y cierra con goal-conditioned RL y hindsight relabeling, que es el tema del Homework 3.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Policy iteration, Value iteration, Advantage function, Bellman optimality equation, Q-learning, Fitted Q-iteration, Target network, CEM (cross entropy method), QT-Opt, Multi-task imitation learning, PCGrad (gradientes en conflicto), Hindsight experience replay (HER), Goal-conditioned RL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_ND7muYS9qY) | **Anuncios: tareas, encuesta y office hours** | Se recuerdan la entrega del Homework 2, la publicación del Homework 3, la encuesta de mitad de cuatrimestre y cómo chequear si las office hours son presenciales o virtuales. |
| [01:39](https://www.youtube.com/watch?v=_ND7muYS9qY&t=99s) | **Plan de la clase y repaso de predicción** | Se presenta el temario del día y se repasa la anatomía de un algoritmo de RL, con la estimación del retorno por Monte Carlo, Q-functions, advantage y bootstrapping. |
| [07:28](https://www.youtube.com/watch?v=_ND7muYS9qY&t=448s) | **Ejercicio del baterista y policy iteration** | Con el ejemplo del baterista se calculan V, Q y advantage de una policy y se deduce que elegir el arg max del advantage mejora la policy, lo que lleva a policy iteration. |
| [16:26](https://www.youtube.com/watch?v=_ND7muYS9qY&t=986s) | **De advantage a Q y value iteration** | Se simplifica el arg max usando Q en lugar de advantage, se reemplaza la policy por el max de Q y se llega a value iteration. |
| [21:09](https://www.youtube.com/watch?v=_ND7muYS9qY&t=1269s) | **Por qué fitear la value function no alcanza** | Se muestra que, para calcular el max sobre acciones con una value function, hace falta conocer la dinámica de transición, lo que no siempre está disponible. |
| [25:20](https://www.youtube.com/watch?v=_ND7muYS9qY&t=1520s) | **Q-learning, Bellman equation y fitted Q-iteration** | Se reemplaza la value function por una Q-function que recibe estado y acción, se usan tuplas (s, a, s', r) del replay buffer y se explica el algoritmo de fitted Q-iteration con su target network. |
| [36:29](https://www.youtube.com/watch?v=_ND7muYS9qY&t=2189s) | **Q-learning en continuo: CEM y QT-Opt** | Para acciones continuas se usa CEM como optimizador del max, y se presenta QT-Opt, el sistema de grasping de Google Brain que logra 96% de éxito con objetos no vistos. |
| [44:52](https://www.youtube.com/watch?v=_ND7muYS9qY&t=2692s) | **Multi-task imitation learning y BC-Z** | Se plantea el imitation learning multitarea como supervised learning con una señal que especifica la tarea, y se muestra BC-Z, que condiciona la policy en video o lenguaje natural para generalizar a tareas nuevas. |
| [51:18](https://www.youtube.com/watch?v=_ND7muYS9qY&t=3078s) | **Tareas dentro del estado y metadata en CARE** | Se modela el multi-task RL como un MDP que incluye el identificador de tarea en el estado, y se muestra cómo CARE usa descripciones en lenguaje natural en Meta-World para mejorar el aprendizaje. |
| [58:44](https://www.youtube.com/watch?v=_ND7muYS9qY&t=3524s) | **Dificultades del multi-task RL y PCGrad** | Se muestra que entrenar tareas juntas rinde peor que hacerlo por separado, se analiza el conflicto entre gradientes de distintas tareas y se presenta PCGrad, que proyecta gradientes en conflicto. |
| [1:03:28](https://www.youtube.com/watch?v=_ND7muYS9qY&t=3808s) | **Data sharing y hindsight relabeling** | Con el ejemplo del hockey se explica cómo reetiquetar una experiencia con otra tarea para duplicar los datos, y se discuten opciones para elegir a qué tarea reetiquetar. |
| [1:07:45](https://www.youtube.com/watch?v=_ND7muYS9qY&t=4065s) | **Requisitos del relabeling y Q-learning vs policy gradient** | Se enumeran las condiciones para reetiquetar (reward conocida, dinámica compartida, algoritmo off-policy) y, con el ejemplo del cajón, se muestra que Q-learning puede aprovechar episodios negativos de otras tareas mientras policy gradient no. |
| [1:12:24](https://www.youtube.com/watch?v=_ND7muYS9qY&t=4344s) | **QT-Opt multitarea y transfer a tareas nuevas** | Se extiende QT-Opt a múltiples tareas de manipulación con relabeling, con mejoras de 80% sobre baselines y 4x sobre single-task, además de fine-tuning rápido para tareas nuevas. |
| [1:15:34](https://www.youtube.com/watch?v=_ND7muYS9qY&t=4534s) | **Goal-conditioned RL con hindsight relabeling** | Se define el goal-conditioned RL, donde la tarea es un estado objetivo y la recompensa es la distancia, y se muestra cómo el relabeling con estados alcanzados ayuda a explorar; esto es el tema del Homework 3. |
| [1:18:13](https://www.youtube.com/watch?v=_ND7muYS9qY&t=4693s) | **Goal-conditioned imitation learning sin RL** | Se explica que, con relabeling en hindsight, cualquier trayectoria sirve para hacer behavioral cloning condicionado a metas, y se muestra Learning Latent Plans for Play con datos de juego no estructurados. |
| [1:20:20](https://www.youtube.com/watch?v=_ND7muYS9qY&t=4820s) | **Cierre y temas de las próximas clases** | Se resumen los cuatro enfoques vistos (Q-learning, imitation multitarea, policy gradient multitarea y Q-learning multitarea, goal-conditioned RL) y se anticipan modelos, meta-RL, exploración, datos offline y jerarquías. |
