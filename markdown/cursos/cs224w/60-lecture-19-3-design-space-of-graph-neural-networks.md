# Lecture 19.3 - Design Space of Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 60 de 60 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=8OhnwzT9ypg)

## Resumen

Jiaxuan presenta su investigación sobre el espacio de diseño de las Graph Neural Networks (GNNs) y el espacio de tareas, con el objetivo de encontrar buenas arquitecturas para una tarea sin recorrer todas las combinaciones posibles. Explica cómo medir la similitud entre tareas usando modelos ancla y cómo evaluar decisiones de diseño como BatchNorm, y resume las recomendaciones que surgen de los experimentos. Cierra con la transferencia de los mejores modelos a tareas nuevas de OGB y con la presentación de la plataforma GraphGym.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Espacio de diseño de GNNs, Espacio de tareas, Dimensiones y opciones de diseño, Diseño intra-capa (BatchNorm, dropout, activación, agregación), Diseño inter-capa y skip connections, Configuración de aprendizaje (batch size, learning rate, optimizador), Modelos ancla y similitud entre tareas, Controlled random search, Recomendaciones de diseño (BatchNorm, PReLU, sum aggregation), Transferencia del mejor modelo a OGB, GraphGym

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8OhnwzT9ypg) | **Planteo del problema de diseño de GNNs** | Se explica por qué elegir una buena arquitectura de GNN para una tarea específica es difícil, ya que el mejor diseño en una tarea puede fallar en otra y el grid search es inviable. |
| [01:39](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=99s) | **Terminología: diseño, dimensiones, opciones y tareas** | Se definen los términos de la charla: un diseño es una instancia concreta, las dimensiones de diseño y sus opciones, el espacio de diseño como producto cartesiano y la tarea. |
| [02:43](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=163s) | **Componentes del espacio de diseño de GNNs** | Se describen las decisiones intra-capa (BatchNorm, dropout, activación y agregación), las de inter-capa (pre y post-procesamiento, skip connections) y las de configuración de aprendizaje, que suman unas 315.000 combinaciones. |
| [05:51](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=351s) | **Espacio de tareas y limitaciones de la taxonomía clásica** | Se argumenta que dividir las tareas en nodos, aristas y grafos es impreciso, porque tareas de clasificación de nodos pueden ser semánticamente muy distintas. |
| [07:33](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=453s) | **Similitud cuantitativa entre tareas con modelos ancla** | Se caracteriza cada tarea por el ranking de desempeño de un conjunto de modelos ancla, elegidos entre 100 modelos aleatorios ordenados por rendimiento, y se considera similares a las tareas con rankings parecidos. |
| [10:12](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=612s) | **Evaluación de decisiones de diseño con controlled random search** | Se presenta un método para evaluar una dimensión, como BatchNorm, comparando modelos que solo difieren en ese parámetro bajo el mismo presupuesto computacional y rankeando los resultados sobre millones de combinaciones modelo-tarea. |
| [12:48](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=768s) | **Recomendaciones de diseño intra-capa e inter-capa** | Se resumen los hallazgos: BatchNorm suele ayudar, dropout no mucho, PReLU destaca frente a ReLU, sum es el mejor agregador, la cantidad óptima de capas depende de la tarea y Adam con más épocas suele ser mejor. |
| [14:53](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=893s) | **Diferencias entre tareas y agrupamiento con PCA** | Se muestra que el diseño óptimo varía según la tarea, se separan las tareas basadas en features de las basadas en estructura, y se visualiza la similitud con PCA en 2D. |
| [16:33](https://www.youtube.com/watch?v=8OhnwzT9ypg&t=993s) | **Transferencia a tareas nuevas de OGB y cierre** | Se aplica el método a la tarea de moléculas de OGB, recomendando el mejor modelo de la tarea más similar, con buenos resultados, y se cierra presentando GraphGym como plataforma. |
