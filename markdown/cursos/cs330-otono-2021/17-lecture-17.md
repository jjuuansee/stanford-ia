# Lecture 17

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 17 de 18 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=VCK0BkfH35c)

## Resumen

La clase presenta el problema de lifelong learning, donde las tareas llegan de a poco y no están todas disponibles desde el principio, y muestra por qué no hay una definición única del problema. Después revisa enfoques básicos como follow the leader y SGD, un caso de estudio de fine-tuning en robots (Never Stop Learning), el método GEM contra el olvido catastrófico y, por último, la extensión online meta-learning con FTML y MAML.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Lifelong learning / aprendizaje secuencial, Regret, Forward y backward transfer, Olvido catastrófico, Follow the leader, Stochastic gradient descent (SGD), Replay buffer, Gradient Episodic Memory (GEM), Online meta-learning, Follow the Meta-Leader (FTML), MAML, QT-Opt y fine-tuning con mezcla de datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VCK0BkfH35c) | **Bienvenida, logística y plan de la clase** | Se dan avisos de Zoom, las fechas de la semana (poster session, entrevistas y la clase con investigadores del miércoles) y el plan de la clase. |
| [02:09](https://www.youtube.com/watch?v=VCK0BkfH35c&t=129s) | **Repaso de multitarea vs. tareas reveladas** | Se recuerda que en multitarea y meta-learning las tareas están disponibles desde el principio, y se contrasta con escenarios donde las tareas aparecen de a poco. |
| [04:15](https://www.youtube.com/watch?v=VCK0BkfH35c&t=255s) | **Ejemplos reales y terminología del aprendizaje secuencial** | Se dan ejemplos como un estudiante, un clasificador de imágenes, un robot o un asistente médico, y se distingue este setting de los datos secuenciales y del sequential decision making. |
| [08:28](https://www.youtube.com/watch?v=VCK0BkfH35c&t=508s) | **Ejercicio en breakout rooms sobre diseño de experimentos** | Se pide a los grupos pensar cómo armar un experimento, qué propiedades deseables tiene un algoritmo de lifelong learning y cómo evaluarlo. |
| [11:38](https://www.youtube.com/watch?v=VCK0BkfH35c&t=698s) | **Puesta en común de los grupos: evaluación y propiedades** | Los grupos presentan casos como un bot de League of Legends, clasificación de caras o clasificación con transfer, y discuten velocidad de adaptación, olvido y métricas. |
| [26:29](https://www.youtube.com/watch?v=VCK0BkfH35c&t=1589s) | **Variantes del problema: orden de tareas y límites** | Se resume la diversidad del problema: tareas i.i.d., predecibles, curriculum o adversariales, con límites de tarea discretos o cambios continuos, y consideraciones como memoria, privacidad y cómputo. |
| [30:37](https://www.youtube.com/watch?v=VCK0BkfH35c&t=1837s) | **Formulación del aprendizaje online y setting de streaming** | Se define el protocolo de predicción secuencial (observar x, predecir, recibir y), el caso de distribución cambiante, el streaming sin almacenar datos y los descriptores de tarea cuando los límites son observables. |
| [33:43](https://www.youtube.com/watch?v=VCK0BkfH35c&t=2023s) | **Regret y transfer con apuestas de NBA** | Se define regret como la pérdida acumulada menos la del mejor learner en retrospectiva, se muestra con un ejemplo de apuestas de puntos que crece linealmente con un predictor fijo, y se introduce el follow the leader. |
| [42:46](https://www.youtube.com/watch?v=VCK0BkfH35c&t=2566s) | **Enfoques básicos: follow the leader, fine-tuning y SGD** | Se compara guardar todos los datos y reentrenar (fuerte pero costoso) con dar un paso de SGD por dato (barato y sin memoria, pero sujeto a olvido catastrófico). |
| [46:28](https://www.youtube.com/watch?v=VCK0BkfH35c&t=2788s) | **Never Stop Learning: fine-tuning de QT-Opt en robots** | Se muestra cómo un policy de grasping entrenado con unos 600 mil agarres mejora con menos de 800 datos nuevos en escenas difíciles, mezclando datos viejos y nuevos en proporción 50/50. |
| [51:10](https://www.youtube.com/watch?v=VCK0BkfH35c&t=3070s) | **Fine-tuning repetido y dudas sobre el orden** | Se extiende el procedimiento a varias rondas de fine-tuning sin medir negative transfer, y se aclara que el orden de los escenarios se eligió por performance y no es una tendencia garantizada. |
| [54:54](https://www.youtube.com/watch?v=VCK0BkfH35c&t=3294s) | **Gradient Episodic Memory: evitar olvidar con restricciones** | Se explica GEM, que guarda pocos ejemplos por tarea y restringe el gradiente para no empeorar la pérdida en tareas previas, con resultados en MNIST y CIFAR-100 y una crítica a sus supuestos de memoria. |
| [1:02:16](https://www.youtube.com/watch?v=VCK0BkfH35c&t=3736s) | **Online meta-learning: evaluar tras un periodo de adaptación** | Se propone medir la velocidad y calidad de adaptación en lugar del rendimiento zero-shot, y se formaliza el regret con un procedimiento de actualización aprendido. |
| [1:05:25](https://www.youtube.com/watch?v=VCK0BkfH35c&t=3925s) | **Follow the Meta-Leader: FTML con MAML y resultados** | Se extiende follow the leader metaentrenando sobre todos los datos vistos con MAML, y se muestran mejoras en eficiencia y proficiencia frente a baselines en MNIST, pose 3D y CIFAR-100. |
| [1:10:03](https://www.youtube.com/watch?v=VCK0BkfH35c&t=4203s) | **Conclusiones y recordatorios para el miércoles** | Se resume que lifelong learning tiene muchas variantes, que definir el problema es lo más difícil y que meta-learning es un caso particular, y se recuerda la sesión por Zoom del miércoles. |
