# Lecture 10 - Model-Based Reinforcement Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 9 de 14 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=LGhVQ3NB9h4)

## Resumen

La clase repasa el aprendizaje por refuerzo sin modelo y el relabeling retrospectivo (HER), y luego introduce el model-based RL para multitarea, cuando solo cambia la función de recompensa. Después analiza cómo planificar con un modelo aprendido (gradientes, muestreo, MPC) y cómo tratarlo con observaciones de alta dimensión como imágenes, mediante espacios latentes, predicción de video o predicción de cantidades de interés.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** model-based RL, hindsight experience replay (HER), goal-conditioned RL, planning con backpropagation, optimización sin gradientes (random shooting, cross entropy method), model-predictive control (MPC), compounding errors, espacio latente (embedding), spatial softmax, colapso de la representación, predicción de video condicionada por acciones, trade-offs model-based vs model-free

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=5s) | **Objetivos y repaso de RL model-free** | Se presentan los objetivos de la clase y se repasan policy gradients y Q-learning como métodos sin modelo del entorno. |
| [03:19](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=199s) | **Multi-task RL y goal-conditioned RL** | Se define la tarea como un MDP, se integra el identificador de tarea al estado y se describe el caso de condicionar por meta. |
| [05:25](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=325s) | **Hindsight relabeling (HER) y preguntas** | Se explica cómo reetiquetar experiencias con metas alcanzadas y se responden dudas sobre estados malos, selección del buffer y costo de entrenamiento. |
| [14:43](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=883s) | **Resultados experimentales de HER** | Se muestran resultados en manipulación robótica simulada, donde el relabeling mejora la exploración frente a count-based y a la versión base. |
| [15:16](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=916s) | **Model-based RL: idea y modelo de dinámica** | Se introduce aprender un modelo de la dinámica del entorno por aprendizaje supervisado, lo que mejora la eficiencia de datos y permite reutilizarlo. |
| [17:22](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=1042s) | **Dinámica compartida en problemas multitarea** | Se argumenta que, si solo cambia la recompensa entre tareas, estimar el modelo es un problema de una sola tarea, con ejemplos de robótica, diálogo y conducción. |
| [20:33](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=1233s) | **Optimizar acciones con backpropagation** | Se describe planificar optimizando una secuencia de acciones por gradiente a través del modelo aprendido, y se aclara que no hace falta interactuar con el entorno en ese paso. |
| [24:49](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=1489s) | **Optimización sin gradientes con muestreo** | Se presentan random shooting, cross entropy method y métodos evolutivos para elegir secuencias de acciones, con sus ventajas en acciones discretas o de horizonte corto. |
| [27:26](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=1646s) | **Fallas del planning y reentrenamiento con datos nuevos** | Se discute cómo la optimización explota los errores del modelo y los errores compuestos, y cómo reentrenar con datos recolectados en esas regiones. |
| [31:05](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=1865s) | **Model-predictive control (MPC)** | Se explica replanificar en cada paso ejecutando solo la primera acción, lo que corrige errores a costa de más cómputo. |
| [33:42](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=2022s) | **Model-based multitarea según la forma de la recompensa** | Se distingue cuando la recompensa es conocida (planificar con ella) de cuando hay que aprenderla con clasificadores o meta-learning, con ejemplos de escritura y manipulación. |
| [43:06](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=2586s) | **Observaciones de imagen: desafíos y tres enfoques** | Se plantea que con imágenes no hay estado accesible ni fórmula de recompensa, y se presentan tres vías: modelo en espacio latente, modelo sobre observaciones y modelo de cantidades alternativas. |
| [45:13](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=2713s) | **Modelos en espacio latente y recompensa por distancia** | Se define aprender un embedding de las observaciones y usar como recompensa la distancia negativa entre el embedding actual y el de la meta. |
| [48:23](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=2903s) | **Embedding entrenado con autoencoder y spatial softmax** | Se describe entrenar embedding y modelo juntos con reconstrucción de imágenes, y cómo el spatial softmax produce puntos 2D que siguen objetos. |
| [56:30](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=3390s) | **Colapso del embedding y limitaciones de la reconstrucción** | Se explica por qué minimizar solo el error del modelo lleva a una representación trivial, y cómo la reconstrucción puede ignorar objetos pequeños relevantes. |
| [1:01:21](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=3681s) | **Modelado directo sobre observaciones con predicción de video** | Se entrena un modelo de predicción de video condicionado a acciones y se planifica en el espacio de observaciones sin representación explícita del estado. |
| [1:05:06](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=3906s) | **Visual MPC y especificación de objetivos** | Se muestra cómo planificar con el modelo de video usando metas como movimientos de píxeles o imágenes objetivo, y cómo sirve para muchas tareas con un solo modelo. |
| [1:08:21](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4101s) | **Predicción de cantidades de interés tipo Q-learning** | Se propone predecir resultados específicos como agarrar o colisionar, lo que se conecta con Q-learning, con la limitación de tener que definirlos y observarlos. |
| [1:10:32](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4232s) | **Trade-offs entre model-based y model-free** | Se comparan ventajas como reutilización y eficiencia de datos con desventajas como el desajuste del objetivo y la dificultad de aprender el modelo, frente a los métodos model-free. |
| [1:13:11](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4391s) | **Cierre y anticipo de meta-RL** | Se resumen los temas de la clase y se anuncia que las próximas clases tratarán meta-reinforcement learning para adaptarse rápido a tareas nuevas. |
| [1:13:43](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4423s) | **Preguntas sobre spatial softmax y coordenadas** | Se explica con detalle la operación de spatial softmax, la esperanza sobre cada feature map y por qué es diferenciable para backpropagation. |
| [1:16:58](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4618s) | **Preguntas sobre funciones objetivo en observaciones** | Se discuten clasificadores de éxito, modelos de video con latentes tipo VAE y pérdidas alternativas como GAN o likelihood. |
| [1:21:46](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=4906s) | **Por qué HER funciona: compartir datos y curriculum** | Se explica que los éxitos accidentales de una tarea sirven para otras y que las tareas más fáciles funcionan como curriculum. |
| [1:23:22](https://www.youtube.com/watch?v=LGhVQ3NB9h4&t=5002s) | **Distribución de metas y exploración con máxima entropía** | Se responde sobre elegir metas con alta entropía para explorar mejor, y se menciona Skew-Fit como referencia. |
