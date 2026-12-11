# Lecture 10

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 10 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=WWgwHyXPtLQ)

## Resumen

Clase de Stanford CS330 sobre model-based RL aplicado a multitarea: se explica cómo aprender un modelo de la dinámica del entorno y usarlo para planificar acciones, con gradientes o muestreo, y cómo se usa en tareas con solo la reward variable. Al final se extiende el enfoque a observaciones de imagen, con espacios latentes, predicción de video y visual MPC, y se comparan sus ventajas y desventajas frente a model-free.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Model-based RL, Modelo de dinámica aprendido con supervised learning, Planning con gradientes a través del modelo, Random shooting, Cross entropy method, Open loop vs closed loop, MPC (model predictive control), Mismatch de distribución de datos, Hindsight relabeling, Espacio latente y autoencoder, Feature points espaciales (spatial softmax), Visual MPC y predicción de video

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WWgwHyXPtLQ) | **Logística y objetivos de la clase** | Se anuncian la mid-quarter survey, la fecha de entrega de homework 4 y los objetivos de la clase sobre model-based RL. |
| [01:40](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=100s) | **Repaso de RL model-free** | Se recuerda el esquema de recolectar datos, ajustar un estimador de retorno (policy gradients o Q-learning) y mejorar la policy. |
| [03:12](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=192s) | **Tareas como task identifier y hindsight relabeling** | Se define una tarea como un MDP con task identifier, se muestra el relabeling de experiencias como data sharing y se conecta con la homework 3. |
| [06:55](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=415s) | **Idea de model-based RL y dinámica compartida** | Se presenta la idea de aprender un modelo del siguiente estado con supervised learning y por qué un único modelo sirve para varias tareas cuando solo cambia la reward. |
| [12:10](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=730s) | **Planning con gradientes a través del modelo** | Se optimizan acciones haciendo gradient descent sobre la secuencia de acciones, propagando la reward a través del modelo, con discusión sobre acciones discretas y el alcance de L2 loss. |
| [21:11](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=1271s) | **Planning por muestreo: random shooting y CEM** | Se explican random shooting y el cross entropy method como optimización sin gradientes, refinando iterativamente la distribución de secuencias de acciones. |
| [29:08](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=1748s) | **Fallas por mismatch de distribución y recolección de datos** | Con el ejemplo de la montaña y el precipicio se muestra que el modelo falla fuera de los datos, y se propone agregar datos de planning al buffer para corregirlo. |
| [36:25](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=2185s) | **Open loop, closed loop y MPC** | Se compara planificar una secuencia completa de acciones contra replanificar en cada paso, y se introduce MPC con su ciclo interno de replanificación y su ciclo externo de recolección de datos. |
| [45:28](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=2728s) | **Multitarea con reward conocida o aprendida** | Se muestra planning con un modelo único para varias rewards conocidas (escritura de dígitos, pelota en la mano, robot real) y cómo aprender la reward con clasificadores o meta-learning. |
| [50:48](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=3048s) | **Model-based RL con observaciones de imagen** | Se plantea el desafío de no tener estados de baja dimensión y se listan tres familias de enfoques: espacio latente, modelo sobre observaciones y predicción de cantidades. |
| [52:57](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=3177s) | **Modelos en espacio latente con autoencoder y dinámica** | Se describe el algoritmo que aprende un encoder latente junto con un modelo de dinámica y planifica en ese espacio, usando la distancia entre embeddings como reward. |
| [57:44](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=3464s) | **Feature points 2D como latente estructurado** | Se usa un spatial softmax para forzar que las dimensiones latentes correspondan a coordenadas 2D que siguen al gripper y a los objetos, con resultados en robot real. |
| [1:01:30](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=3690s) | **Riesgo de colapso y limitaciones de los latentes** | Se discute por qué hace falta reconstruir la imagen para evitar el colapso de la representación y cómo el autoencoder puede ignorar objetos pequeños como la pelota de ping pong. |
| [1:08:23](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=4103s) | **Predicción de video y visual MPC** | Se aplica model-based RL directo sobre píxeles prediciendo video condicionado en acciones, y se planifica con random shooting para tareas como plegar telas. |
| [1:12:42](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=4362s) | **Recompensas en visual MPC** | Se evalúan futuros predichos con un clasificador de éxito, distancia L2 a una imagen objetivo o flujo de píxeles, y se comentan los costos de control síncrono. |
| [1:17:30](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=4650s) | **Predecir cantidades relevantes en vez de estados** | Se propone predecir estadísticas task-relevant, como éxito de un agarre o colisiones, lo que se conecta con Q-learning y requiere etiquetas. |
| [1:19:04](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=4744s) | **Pros y contras de model-based frente a model-free** | Se comparan la eficiencia de datos, la transferibilidad y la necesidad de supervisión de reward de los modelos contra la mayor experiencia y dificultad multitarea de model-free. |
| [1:20:38](https://www.youtube.com/watch?v=WWgwHyXPtLQ&t=4838s) | **Cierre y próximos temas** | Se cierra la clase y se anuncia que la semana siguiente se verá meta reinforcement learning, junto con recordatorios de la encuesta y homework 3. |
