# Lecture 15 - Lifelong Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 13 de 14 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=bHmOYLAtE6I)

## Resumen

La clase presenta el problema del lifelong learning, en el que las tareas llegan en secuencia y no todas juntas desde el principio, y lo contrasta con multi-task learning y meta-learning. Repasa enfoques básicos como follow the leader y SGD, métodos como GEM que evitan el olvido, y cómo reformular el problema como online meta-learning con MAML.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** lifelong learning, multi-task learning, meta-learning, catastrophic forgetting, regret, positive y negative transfer, follow the leader, stochastic gradient descent (SGD), fine-tuning continuo, Gradient Episodic Memory (GEM), online meta-learning, MAML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bHmOYLAtE6I) | **Introducción y plan de la clase** | Se presenta la clase sobre lifelong learning, más abierta e interactiva, y se explica el plan de temas a cubrir. |
| [01:09](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=69s) | **Repaso de multi-task y meta-learning** | Se recuerdan los planteos de multi-task learning, con tareas dadas de antemano, y de meta-learning, con una distribución de tareas i.i.d. para aprender a aprender. |
| [02:11](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=131s) | **Lifelong learning: tareas que llegan en secuencia** | Se plantea que en el mundo real las tareas llegan en orden, con ejemplos como un estudiante, un sistema de clasificación de imágenes, un robot doméstico, un asistente virtual y un asistente médico. |
| [04:51](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=291s) | **Terminología y diferencias con active y sequence learning** | Se aclaran los nombres usados para el aprendizaje secuencial (online, continual, incremental, streaming) y se distingue de datos secuenciales, toma de decisiones secuenciales y active learning. |
| [09:02](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=542s) | **Ejercicio en grupos: diseñar el problema de lifelong learning** | Se arman salas de discusión para pensar cómo diseñar un experimento, qué propiedades debería tener el algoritmo y cómo evaluarlo. |
| [13:07](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=787s) | **Puesta en común: MNIST, navegación y aprendizaje de conceptos** | Los grupos presentan propuestas de clasificación incremental de dígitos MNIST, navegación robótica en departamentos que cambian y aprendizaje de conceptos con un currículo, con métricas sobre las clases vistas y el camino más corto. |
| [24:55](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=1495s) | **Puesta en común: robots, manipulación y memoria** | Los grupos discuten robots que reconocen objetos entre cuartos, manipulación con distintos instrumentos, el riesgo de olvidar o aprender malos hábitos, y evaluaciones por orden de tareas y por velocidad de aprendizaje. |
| [32:29](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=1949s) | **Variantes del problema y consideraciones de evaluación** | Se listan variantes como el orden de tareas, tareas i.i.d. o adversariales, fronteras discretas o cambios continuos, y métricas como eficiencia de datos, cómputo, memoria, privacidad e interpretabilidad. |
| [35:45](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=2145s) | **Formalización del aprendizaje online supervisado** | Se define el problema en el que se observa un dato, se predice su etiqueta y luego se ve el label, distinguiendo entre distribuciones i.i.d., dependientes del tiempo y el escenario de streaming sin almacenamiento. |
| [38:24](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=2304s) | **Regret y transferencia positiva o negativa** | Se define regret como la pérdida acumulada del aprendiz menos la del mejor aprendiz en retrospectiva, se explica por qué un regret lineal es trivial y se introducen forward y backward transfer. |
| [46:00](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=2760s) | **Enfoques básicos: follow the leader, SGD y fine-tuning continuo** | Se presentan como baselines entrenar con todos los datos vistos, hacer fine-tuning desde el modelo anterior y dar un paso de SGD por cada dato, junto con sus costos de memoria, cómputo y olvido catastrófico. |
| [49:14](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=2954s) | **Continual RL en grasping con robots (QT-Opt)** | Se muestra un caso con siete robots que pasan de 86% a 49% de éxito con objetos transparentes, y cómo un fine-tuning simple con datos mezclados mejora el desempeño en varios cambios de condiciones. |
| [55:32](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=3332s) | **Gradient Episodic Memory (GEM) para evitar el olvido** | Se explica el método que guarda una memoria pequeña por tarea y restringe las actualizaciones para que la pérdida en tareas previas no empeore, con una formulación de optimización basada en linealidad local. |
| [1:02:25](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=3745s) | **Replantear el problema como online meta-learning** | Se distingue la evaluación zero-shot del aprendizaje online de la evaluación tras un corto periodo de adaptación, y se define el problema de online meta-learning con regret sublineal. |
| [1:08:43](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=4123s) | **Follow the meta-leader y FTML con MAML** | Se propone meta-entrenar sobre todos los datos vistos para obtener un procedimiento de actualización, se argumenta que los métodos basados en gradiente extrapolan mejor que los black-box, y se muestran resultados de FTML en MNIST, pose 3D y CIFAR-100. |
| [1:15:15](https://www.youtube.com/watch?v=bHmOYLAtE6I&t=4515s) | **Conclusiones y preguntas finales** | Se resume que hay muchas variantes de lifelong learning, que definir bien el problema es la parte más difícil, y se responden preguntas sobre el costo del reentrenamiento, el orden de las tareas de fine-tuning, el regret lineal y el supuesto de linealidad local. |
