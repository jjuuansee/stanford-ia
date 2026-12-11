# Lecture 12

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 12 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=_KoLFz5BTWw)

## Resumen

Clase de Stanford CS330 sobre cómo aprender a explorar en meta-RL. Compara la optimización end-to-end de la exploración con alternativas como posterior sampling y modelos de dinámica, y cierra con DREAM, que desacopla exploración y ejecución usando identificadores de tarea y una representación latente.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Meta-RL, Exploración vs. explotación, Black-box meta-RL, Optimización end-to-end de la exploración, Posterior sampling (Thompson sampling), Divergencia KL como bottleneck de información, Modelo de dinámica y recompensa, Identificadores de tarea one-hot, DREAM, Information gain por paso, Epsilon-greedy, Consistencia asintótica con end-to-end

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_KoLFz5BTWw) | **Logística del curso y agenda de la clase** | Recordatorios de homework 3, homework 4 opcional y del milestone del proyecto, junto con el plan de la clase sobre exploración en meta-RL. |
| [01:41](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=101s) | **Recap de meta-RL y el problema de explorar** | Repaso de la clase anterior: aprender a resolver tareas nuevas a partir de un conjunto de tareas de meta-entrenamiento, y el rol de la exploración como parte del problema. |
| [05:23](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=323s) | **Por qué la exploración debería ser específica de cada tarea** | Se critican estrategias genéricas como epsilon-greedy o la maximización de entropía, y se argumenta que cada dominio necesita exploración dirigida. |
| [08:06](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=486s) | **Ejemplo de los pasillos con instrucciones en el suelo** | Se presenta el escenario del agente que debe llegar al final del pasillo correcto, con instrucciones que indican cuál es, y se discuten estrategias posibles para explorarlo. |
| [10:18](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=618s) | **Optimización end-to-end de la exploración y sus problemas** | Se muestra que optimizar exploración y ejecución juntas con policy gradients produce un problema de acoplamiento (chicken-and-egg), con óptimos locales y mala sample efficiency, ilustrado con el ejemplo de cocinar. |
| [18:44](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=1124s) | **Posterior sampling (Thompson sampling) para meta-RL** | Se aprende una representación z de cada tarea y una política condicionada a z, junto con un prior gaussiano y un término KL que mantiene una distribución posterior sobre la tarea. |
| [33:14](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=1994s) | **Ejemplo visual de posterior sampling y sus limitaciones** | Se muestra cómo el agente muestrea tareas, actualiza su creencia con las trayectorias y converge al objetivo, y se discute por qué no aprende a leer las instrucciones ni explora de forma óptima. |
| [43:50](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=2630s) | **Exploración por error de predicción de dinámica y recompensa** | Se entrena un modelo de dinámica y recompensa condicionado a los datos, y una política de exploración que recibe como recompensa el negativo del error de predicción, con preguntas sobre tareas con distractores irrelevantes. |
| [57:25](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=3445s) | **Identificadores de tarea para desacoplar exploración y ejecución** | Cada tarea de entrenamiento recibe un identificador, la política de exploración se entrena para predecirlo y la política de ejecución se entrena aparte, condicionada al identificador. |
| [1:02:49](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=3769s) | **Limitaciones de los one-hot y cómo obtener identificadores informativos** | Se discuten los problemas de generalizar a tareas nuevas con one-hot, la necesidad de conocer las tareas de antemano y el uso de features del entorno como identificadores. |
| [1:06:54](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=4014s) | **DREAM: representación latente z y recompensa de information gain** | Se aprende un encoder desde el one-hot a una representación z comprimida con KL, y la exploración recibe recompensa por reducir el error de predicción de z en cada paso, evitando doble conteo. |
| [1:14:51](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=4491s) | **Análisis teórico y resultados empíricos de DREAM** | Se argumenta que DREAM es consistente con end-to-end en el límite de muchos datos, que tiene mejor sample efficiency en problemas de exploración difícil, y se muestran resultados en un escenario de píxeles con recompensas esparsas. |
| [1:19:42](https://www.youtube.com/watch?v=_KoLFz5BTWw&t=4782s) | **Próximas clases y cierre del curso** | Roadmap de las clases restantes: offline multitask RL, hierarchical RL, charlas invitadas, multitask NLP, learned optimizers y lifelong learning, y despedida del profesor. |
