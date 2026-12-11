# Lecture 1 - Introduction & Overview

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 1 de 14 · 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=0rZtSwNOTQo)

## Resumen

Primera clase del curso CS330 de Stanford, dictada por Chelsea Finn, que cubre la logística del curso (equipo, evaluación, tareas y proyecto final) y presenta la motivación para estudiar multitask learning y meta-learning. Para eso usa ejemplos de robótica, la limitación de los especialistas que aprenden una sola tarea desde cero y el caso de los datos escasos, con una breve historia del campo.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** multi-task learning, meta-learning, few-shot learning, aprendizaje por ensayo y error, especialistas vs. generalistas, distribución de tareas, estructura compartida entre tareas, long tail en los datos, transfer learning, domain adaptation, deep learning vs. features manuales, reinforcement learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0rZtSwNOTQo) | **Bienvenida, staff, requisitos e inscripción** | Se presenta el equipo docente, las vías de consulta (Piazza, office hours), los requisitos previos y el proceso de inscripción. |
| [03:13](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=193s) | **Requisitos de TensorFlow y temario del curso** | Se explica la sesión de repaso de TensorFlow y se listan los temas del curso, desde algoritmos básicos hasta multitask RL y meta-RL. |
| [05:50](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=350s) | **Formato del curso: clases, lecturas y presentaciones** | Se describen los tres tipos de sesiones (clases, reading sessions y charlas invitadas) y la presentación grupal de papers. |
| [06:53](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=413s) | **Tareas, proyecto final y evaluación** | Se detallan las tres tareas prácticas, el proyecto final en grupos de 1 a 3 personas y la ponderación de la nota. |
| [09:28](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=568s) | **Pendientes de la semana y preguntas de logística** | Se repasan las acciones inmediatas (inscribirse en Piazza, elegir papers, armar grupos) y se responden preguntas sobre PyTorch, GPUs y la política de presentación de proyectos. |
| [12:39](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=759s) | **Robots como motivación para aprender habilidades reales** | Se plantea la pregunta de cómo lograr que agentes físicos aprendan habilidades en el mundo real y por qué la robótica enseña sobre inteligencia. |
| [14:45](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=885s) | **Aprendizaje por ensayo y error de robots y sus límites** | Se presentan ejemplos de robots que aprenden por reinforcement learning, pero no generalizan a nuevos objetos, bowls o entornos porque cada algoritmo se diseñó para una sola tarea. |
| [18:25](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=1105s) | **Especialistas vs. generalistas: aprender como los humanos** | Se contrasta la supervisión detallada de los sistemas actuales con la forma en que los humanos aprenden habilidades simples y reutilizables antes de tareas complejas. |
| [22:07](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=1327s) | **Por qué deep learning: de features manuales a redes** | Se compara la visión por computadora de hace diez años (HOG, SIFT, SVM) con las redes neuronales actuales y se muestran los saltos de rendimiento en ImageNet y en traducción automática. |
| [25:48](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=1548s) | **Multitarea cuando faltan datos y hay colas largas** | Se argumenta que el deep learning necesita datasets enormes, que muchos dominios (medicina, robótica, educación) no tienen, y que las distribuciones de cola larga complican casos como la conducción autónoma. |
| [30:08](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=1808s) | **Qué es una tarea en multitarea y meta-learning** | Se define una tarea como un dataset más una función de pérdida, y se discute cómo las tareas pueden variar por objeto, persona, objetivo o idioma, con preguntas de la audiencia. |
| [33:49](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2029s) | **Supuesto clave: las tareas deben compartir estructura** | Se explica que multitarea y meta-learning sólo ayudan si las tareas comparten estructura, y que incluso tareas aparentemente distintas suelen tenerla por las leyes físicas o el lenguaje. |
| [36:28](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2188s) | **Definiciones informales y diferencia con transfer y domain adaptation** | Se describen de forma informal los problemas de multitarea y meta-learning, y se compara el meta-learning con transfer learning y domain adaptation según la distribución de las tareas de test. |
| [41:12](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2472s) | **Multitarea como un único problema: agregar datos** | Se muestra que una forma simple de multitarea es unir los datasets y sumar las pérdidas, aunque explotar la estructura de las tareas puede dar mejores resultados. |
| [42:14](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2534s) | **Antecedentes históricos y por qué ahora** | Se repasan trabajos de los años 90 y principios de los 90 sobre redes compartidas y reglas de aprendizaje, y se explica por qué el auge actual del hardware y del deep learning vuelve el tema central. |
| [43:54](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2634s) | **Aplicaciones recientes y tendencias de investigación** | Se muestran ejemplos de traducción multilingüe, robots que aprenden de un video, simulación a realidad con drones, recomendaciones en YouTube y el aumento de búsquedas y citas sobre el tema. |
| [46:32](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2792s) | **Aprender con pocos datos en salud y robótica** | Se compara el tamaño de los datasets de deep learning con los de medicina, epilepsia y robótica, y se argumenta que estas técnicas son clave para hacer accesible el deep learning en esos dominios. |
| [47:38](https://www.youtube.com/watch?v=0rZtSwNOTQo&t=2858s) | **Cierre y tareas pendientes para la próxima clase** | Se recuerdan las acciones pendientes (Piazza, preferencias de papers, grupos de proyecto) y se anuncia que el miércoles se verán las bases de multitarea y meta-learning. |
