# Lecture 1

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 1 de 18 · 55 min · [Ver en YouTube](https://www.youtube.com/watch?v=dYmJd_fJLW0)

## Resumen

Primera clase de CS330 (Stanford, 2021), con la presentación del equipo y la logística del curso: formato, tareas, calificación y proyecto final. Después explica por qué importan el multi-task learning y el meta-learning, con ejemplos de robótica, la receta del deep learning y los casos con pocos datos. Cierra definiendo informalmente qué es una tarea y cómo se diferencian los dos problemas, con preguntas del público.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** multi-task learning, meta-learning, few-shot learning, transfer learning, tarea (dataset + función de pérdida), estructura compartida entre tareas, long tail de datos, generalistas vs. especialistas, aprendizaje end-to-end, reinforcement learning en robótica, AlexNet y el salto del deep learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=5s) | **Presentación del equipo y bienvenida** | Los instructores Chelsea y Karol y los TAs se presentan, y se da la bienvenida al curso presencial y transmitido en vivo. |
| [03:10](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=190s) | **Herramientas, temas del curso y formato de clases** | Se explican Ed, la lista del staff y las office hours, los temas y novedades del curso, y el formato de clases grabadas y con invitados. |
| [07:54](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=474s) | **Prerrequisitos, PyTorch y tutoriales opcionales** | Se listan los conocimientos previos de ML y reinforcement learning, se anuncia que las tareas usan PyTorch y se mencionan los tutoriales de variational inference y RL. |
| [09:29](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=569s) | **Tareas, calificación y políticas de entrega** | Se detallan la tarea 0 opcional, las tres tareas obligatorias y la cuarta opcional, el peso en la nota (45% tareas, 55% proyecto) y los late days. |
| [11:35](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=695s) | **Proyecto final, colaboración y reglas de código** | Se explica el proyecto de investigación en grupos de hasta tres, las reglas de colaboración, la entrega sin late days y la política de código. |
| [14:13](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=853s) | **Motivación: robots que aprenden por prueba y error** | Chelsea muestra sus proyectos de robots que aprenden a manipular objetos por prueba y error, con percepción y control entrenados de punta a punta. |
| [18:54](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1134s) | **Límites: habilidades estrechas y reinicios manuales** | Se muestra que el robot aprende una sola tarea en un entorno específico y que reiniciar los entornos a mano para cada intento no escala. |
| [21:01](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1261s) | **Especialistas frente a generalistas** | Chelsea argumenta que los sistemas especializados en una tarea son limitados y que se necesitan generalistas que aprendan muchas tareas en mundos más ricos. |
| [22:01](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1321s) | **Receta de deep learning aplicada a robótica** | Karol plantea que hace falta llevar a la robótica la receta de datos masivos y modelos expresivos, y sostiene que los datos deben ser diversos, multitarea y de muchos entornos. |
| [27:18](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1638s) | **Anécdota del puck y automatizar el reinicio** | Karol cuenta que pasó noches reiniciando el disco durante sus experimentos y pide trabajar en multi-task RL para automatizar ese proceso. |
| [28:20](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1700s) | **Del feature engineering manual al deep learning** | Se repasa cómo los pipelines con features diseñados a mano (HOG, SVM) fueron reemplazados por redes entrenadas de punta a punta, con el salto de AlexNet y la traducción automática, y se distinguen datos estructurados y no estructurados. |
| [32:08](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=1928s) | **Motivaciones: pocos datos, long tail y aprendizaje rápido** | Se explica por qué hacen falta estos métodos cuando no hay datasets grandes, cuando la distribución tiene cola larga o cuando hay que aprender algo nuevo con muy pocos ejemplos. |
| [34:41](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2081s) | **Ejemplo de few-shot: pinturas de Braque y Cézanne** | Chelsea hace una prueba con seis cuadros de entrenamiento para clasificar un tercer cuadro, y muestra que el conocimiento previo permite aprender con muy pocos ejemplos. |
| [36:48](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2208s) | **Qué es una tarea y cómo se define** | Se resume la motivación y se define informalmente una tarea como un dataset más una función de pérdida, mostrando que las variaciones pueden ser de datos, objetivos o dominios. |
| [38:22](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2302s) | **Estructura compartida entre tareas** | Se explica que el supuesto básico es que las tareas compartan alguna estructura, y se responde a preguntas sobre cuándo no la hay, si puede cambiar con el tiempo, multimodalidad y definición de tarea. |
| [45:58](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2758s) | **Definiciones: multi-task learning y meta-learning** | Se define multi-task learning como aprender un conjunto de tareas mejor que por separado, y meta-learning como usar tareas previas para aprender una nueva más rápido o mejor. |
| [47:31](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2851s) | **Transfer learning y su relación con meta-learning** | Se compara transfer learning con meta-learning: el problema es parecido, pero el meta-learning optimiza explícitamente la capacidad de aprender tareas nuevas. |
| [48:33](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2913s) | **Multi-task frente a single-task y su reducción** | Se aclara que multi-task no siempre supera a single-task por problemas de optimización, y se muestra que el problema puede reducirse a una sola tarea, aunque a veces conviene explotar la estructura. |
| [49:35](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=2975s) | **Por qué estudiar estos temas ahora** | Se comparan trabajos de los 90 con aplicaciones actuales como traducción a 100 idiomas, T5, robótica y recomendación en YouTube, y se muestra el crecimiento de interés en búsquedas y citas. |
| [53:14](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=3194s) | **Datos pequeños en salud, educación y robótica** | Se comparan datasets masivos como ImageNet con casos reales de pocos datos, como retinopatía diabética, epilepsia o robótica, y se propone aprovechar datasets grandes para transferir a esos casos. |
| [54:17](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=3257s) | **Multi-task y meta en una misma red y preguntas abiertas** | Se responde que se pueden combinar ambos enfoques en una misma red y se destaca que el campo tiene muchos problemas abiertos que pueden servir de proyecto. |
| [54:49](https://www.youtube.com/watch?v=dYmJd_fJLW0&t=3289s) | **Cierre y recordatorios de la clase** | Se cierra la clase, se recuerda que la tarea 0 ya está publicada y se invita a formar grupos de proyecto y hacer preguntas al final. |
