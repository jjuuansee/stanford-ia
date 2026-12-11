# Lecture 7 - Kate Rakelly (UC Berkeley)

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 7 de 14 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=k6rL4wzykGA)

## Resumen

Clase de Kate Rakelly sobre meta-reinforcement learning y exploración. Repasa policy gradient y cómo construir algoritmos de meta-RL con RNNs, MAML y MAESN, y después presenta PEARL, un método off-policy que modela la tarea como un POMDP con una creencia posterior sobre una variable latente.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Meta-reinforcement learning, Policy gradient y REINFORCE, RL² (meta-RL con RNN), MAML aplicado a RL, Exploración estructurada con variable latente (MAESN), POMDP y creencia sobre la tarea, Posterior sampling (Thompson sampling), Inferencia variacional y cuello de botella de información, Soft actor-critic (SAC), PEARL: meta-RL off-policy, Eficiencia muestral y distribution shift

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k6rL4wzykGA) | **Objetivos de la clase y motivación del meta-learning** | Se presenta el temario y se motiva por qué queremos agentes generalistas que aprovechen la estructura compartida entre tareas. |
| [02:12](https://www.youtube.com/watch?v=k6rL4wzykGA&t=132s) | **Formalismo de meta-learning supervisado y en RL** | Se comparan adaptación en clasificación few-shot y en RL, con inner loop y outer loop, y se explica que en RL además hay que explorar para recolectar datos. |
| [04:48](https://www.youtube.com/watch?v=k6rL4wzykGA&t=288s) | **Policy gradient y REINFORCE como base** | Se recuerda la búsqueda directa de políticas con REINFORCE como formalización de trial and error. |
| [05:50](https://www.youtube.com/watch?v=k6rL4wzykGA&t=350s) | **Meta-RL con redes recurrentes: pros y contras** | Se usa una RNN como política entrenada con policy gradient para aprender el algoritmo de adaptación en el hidden state, con ventajas en expresividad y desventaja en consistencia. |
| [07:56](https://www.youtube.com/watch?v=k6rL4wzykGA&t=476s) | **MAML en RL: consistencia y limitaciones de expresividad** | La adaptación con gradiente es consistente, pero con recompensas esparsas el policy gradient no aprende nada de trayectorias sin recompensa. |
| [10:04](https://www.youtube.com/watch?v=k6rL4wzykGA&t=604s) | **Asignación de crédito para aprender a explorar** | Se muestra cómo el gradiente de MAML y el backprop through time de RL² dan crédito a las acciones exploratorias por las recompensas posteriores. |
| [12:11](https://www.youtube.com/watch?v=k6rL4wzykGA&t=731s) | **Resultados de exploración en laberintos y navegación** | Se muestran ejemplos donde el enfoque recurrente y MAML exploran bien, y otros donde MAML no logra exploración coherente en ant y cart. |
| [15:21](https://www.youtube.com/watch?v=k6rL4wzykGA&t=921s) | **Exploración temporalmente coherente vs. ruido aleatorio** | Se contrasta la exploración sistemática de un niño con la exploración aleatoria típica de RL y se argumenta que el ruido por paso no alcanza. |
| [17:59](https://www.youtube.com/watch?v=k6rL4wzykGA&t=1079s) | **MAESN: exploración estructurada con variable latente** | Se condiciona la política en una variable latente Z muestreada del prior y adaptada con gradiente, y se muestran resultados de empuje de bloques. |
| [22:49](https://www.youtube.com/watch?v=k6rL4wzykGA&t=1369s) | **Comparación de métodos y necesidad de off-policy** | Se resumen consistencia, expresividad y exploración de los tres métodos, y se marca que policy gradient es poco eficiente en muestras, lo que complica usarlo en robots. |
| [26:35](https://www.youtube.com/watch?v=k6rL4wzykGA&t=1595s) | **Meta-RL como POMDP y creencia sobre la tarea** | Se plantea la tarea como una POMDP con la tarea como estado oculto y se ilustra con un grid world cómo actualizar una creencia con bayes y usar posterior sampling para explorar. |
| [35:06](https://www.youtube.com/watch?v=k6rL4wzykGA&t=2106s) | **Inferencia variacional, ELBO y encoder invariante** | Se aproxima el posterior con inferencia variacional, se interpreta el término de likelihood con Bellman error y el KL como cuello de botella, y se usa un encoder por tuplas con Gaussianas multiplicadas. |
| [40:04](https://www.youtube.com/watch?v=k6rL4wzykGA&t=2404s) | **Soft actor-critic como base off-policy** | Se explica SAC, que maximiza recompensa y entropía con actor y critic separados entrrenados con Bellman error sobre un replay buffer. |
| [43:27](https://www.youtube.com/watch?v=k6rL4wzykGA&t=2607s) | **PEARL: integración de la creencia con SAC y resultados** | Se agrega la creencia Q(z\|c) como entrada al actor y critic, se separan datos on-policy para inferir la tarea de datos off-policy para entrenar, y se muestran 20 a 100 veces más eficiencia muestral que RL² y MAML. |
| [52:13](https://www.youtube.com/watch?v=k6rL4wzykGA&t=3133s) | **Limitaciones de posterior sampling frente a exploración óptima** | Se explica que posterior sampling no es óptimo, por ejemplo en un entorno donde conviene recorrer el arco, y se compara con MAESN al cambiar dónde se aplica la restricción KL. |
| [55:25](https://www.youtube.com/watch?v=k6rL4wzykGA&t=3325s) | **Resumen final y discusión sobre estabilidad** | Se resumen los puntos principales y se discute por qué el método es inestable en algunas regiones y los problemas de optimización multitarea y de distribution shift. |
| [59:06](https://www.youtube.com/watch?v=k6rL4wzykGA&t=3546s) | **Preguntas sobre replay buffer, contexto y encoder** | Se responde cómo se usa el replay buffer para el contexto on-policy, si el encoder se entrena en paralelo con SAC y si re-muestrear el contexto en cada paso ayudaría. |
| [1:06:27](https://www.youtube.com/watch?v=k6rL4wzykGA&t=3987s) | **Relabeling de recompensas entre tareas y cierre** | Se propone reutilizar datos de una tarea en otra mediante relabeling con un modelo generativo de recompensas, que no funcionó, y se cierra la clase. |
