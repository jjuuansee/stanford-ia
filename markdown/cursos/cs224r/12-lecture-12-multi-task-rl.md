# Lecture 12: Multi-Task RL

**CS224R — Deep Reinforcement Learning** · Clase 12 de 19 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=qNdsI_4AQJw)

## Resumen

Clase final sobre model-based RL y primera parte de multitask RL. Primero se ve cómo usar un modelo aprendido para generar datos sintéticos con rollouts cortos, y cuándo conviene el enfoque. Luego se presenta el aprendizaje multitarea: condicionar la policy en un identificador de tarea, multitask imitation learning y hindsight relabeling para compartir datos entre tareas.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Model-based RL, Synthetic data generation, Short rollouts, Planning vs. policy learning, Multitask RL, Task identifier, Goal-conditioned RL, Multitask imitation learning, Stratified mini-batch, Hindsight relabeling, Off-policy, Replay buffer

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qNdsI_4AQJw) | **Repaso de model-based RL y planning** | Se recapitula el uso de un modelo aprendido para planning, sus ventajas y su costo de cómputo en test time para horizontes cortos. |
| [03:17](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=197s) | **Datos sintéticos desde un modelo aprendido** | Se plantea usar el modelo como simulador para aumentar el dataset, con rollouts cortos desde cualquier estado del buffer real. |
| [07:39](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=459s) | **Algoritmo de model-based RL con rollouts cortos** | Se detalla el loop: recolectar datos reales, actualizar el modelo, generar datos sintéticos y actualizar la policy con ambos. |
| [10:00](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=600s) | **Preguntas: convergencia, rewards, cómputo y estabilidad** | Se responden dudas sobre cómo se obtienen rewards, el trade-off de cómputo por datos reales y la compatibilidad con algoritmos on-policy y off-policy. |
| [16:20](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=980s) | **Cuándo conviene model-based RL** | Se discuten las ventajas (eficiencia de datos, uso de datos sin reward, transferencia entre tareas) y desventajas (desajuste de objetivo, hiperparámetros extra, modelos difíciles). |
| [21:37](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=1297s) | **Modelo vs. policy: qué es más difícil** | Con ejemplos de laberinto y verter agua se muestra que la dificultad relativa depende del dominio, y cómo le fue al enfoque en robótica. |
| [24:47](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=1487s) | **Otros modelos: inverso, multistep y sin acciones** | Se mencionan otros objetos aprendibles como modelos inversos, predicción de futuros sin acciones e interpolación entre estados. |
| [27:21](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=1641s) | **Multitask RL: motivación** | Se introduce la idea de una policy generalista condicionada en la tarea y por qué entrenar multitarea mejora la eficiencia de datos y la performance. |
| [32:01](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=1921s) | **Qué es una tarea: MDPs y ejemplos** | Se define cada tarea como un MDP distinto y se ven ejemplos como recomendación personalizada, animación de personajes y distintos brazos robóticos. |
| [37:16](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=2236s) | **Task identifiers y MDP agregado** | Se muestra que el identificador de tarea puede incluirse en el estado para formar un único MDP, incluyendo el caso de goal-conditioned RL. |
| [44:46](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=2686s) | **Multitask imitation learning y mini-batches estratificados** | Se plantea minimizar la loss de behavior cloning promediada sobre tareas, con mini-batches estratificados y normalización por tarea. |
| [48:28](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=2908s) | **Arquitecturas multimodales para task descriptors** | Se revisan ejemplos con encoders de lenguaje y video, y policies modernas basadas en transformers para robótica. |
| [52:41](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=3161s) | **Ejemplos robóticos y preguntas sobre jerarquía** | Se muestran robots con prompts de lenguaje a distintos niveles de abstracción y se discute una policy única versus una por tarea. |
| [57:27](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=3447s) | **Multitask RL y compartir datos entre tareas** | Se explica condicionar Q y policy en la tarea, y la idea de reutilizar experiencia de una tarea para otra relabeleando rewards, con el ejemplo del hockey. |
| [1:00:41](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=3641s) | **Algoritmo de hindsight relabeling** | Se presenta el algoritmo de recolectar datos, relabelear con el reward de otra tarea y actualizar la policy, junto con heurísticas para elegir tareas. |
| [1:05:01](https://www.youtube.com/watch?v=qNdsI_4AQJw&t=3901s) | **Condiciones para aplicar relabeling** | Se discute que se necesitan dynamics compartidas, espacios de estado y acción comunes, función de reward conocida y un algoritmo off-policy, cerrando con el caso goal-conditioned. |
