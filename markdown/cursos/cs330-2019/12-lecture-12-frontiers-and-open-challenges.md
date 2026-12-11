# Lecture 12 - Frontiers and Open Challenges

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 12 de 14 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=o8CLDEAGXGo)

## Resumen

La clase final del curso CS330 de Stanford analiza los límites actuales del meta-learning y el multi-task learning. Se revisan problemas como la memorización de etiquetas, la construcción de tareas a partir de datos sin estructura (series temporales o imágenes sin etiquetar) y el aprendizaje por refuerzo con familias de tareas muy distintas. Al final se presentan el benchmark Meta-World, el método PCGrad para gradientes en conflicto y una lista de problemas abiertos.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** meta-learning, few-shot learning, memorization problem, mutual information, meta-regularization, Bayesian Online Changepoint Detection, clustering para construir tareas (CACTUs), DIAYN (diversity is all you need), one-shot imitation learning, Meta-World, gradientes en conflicto, PCGrad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o8CLDEAGXGo) | **Logística del curso y presentación de la clase final** | Se anuncian la poster session, la fecha límite del reporte final, la evaluación del curso y la agenda de la clase. |
| [01:45](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=105s) | **Cómo construir tareas para meta-learning** | Se repasa cómo se arman las tareas de few-shot classification y se plantea que en escenarios realistas no está claro cómo obtenerlas. |
| [03:55](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=235s) | **Shuffle de etiquetas y el problema de memorización** | Si las etiquetas no se mezclan entre tareas, el modelo puede memorizar la asignación y no usar los datos de entrenamiento, con el ejemplo del pose predictor. |
| [10:46](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=646s) | **Flujo de información y meta-regularización** | Se formaliza la memorización con mutual information y se propone un information bottleneck sobre los parámetros theta, con resultados en MAML y CNPs. |
| [21:17](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=1277s) | **Segmentar series temporales en tareas con MOCA** | Se presenta MOCA, que combina Bayesian Online Changepoint Detection con meta-learning para aprender sin límites de tarea explícitos. |
| [27:04](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=1624s) | **Generar tareas no supervisadas con clustering (CACTUs)** | Se agrupan embeddings de imágenes sin etiquetar con clustering para crear tareas few-shot y entrenar MAML o ProtoNets sobre ellas. |
| [35:32](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=2132s) | **Meta-RL no supervisado y propuesta de tareas con DIAYN** | Se comparan tareas aleatorias con skills diversas aprendidas con DIAYN como forma de preparar al agente antes de conocer la recompensa. |
| [42:55](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=2575s) | **Conclusiones de la primera parte** | Se resumen las formas de aprender priors para few-shot adaptation con tareas no excluyentes, series temporales y datos no etiquetados. |
| [44:01](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=2641s) | **Meta-learning entre familias de tareas distintas** | Se presenta el método watch, try, learn: una demostración para indicar la tarea y unos pocos trials para resolverla, comparado con otras variantes. |
| [53:03](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=3183s) | **Meta-World y el bajo rendimiento de meta-RL** | Se introduce Meta-World con 50 tareas de manipulación y se muestra que los algoritmos fallan incluso en el set de entrenamiento. |
| [56:50](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=3410s) | **Diagnóstico: el problema es de optimización** | Se descartan exploración, datos y capacidad del modelo, y se plantea que los gradientes de tareas distintas entran en conflicto y que la curvatura agrava el daño. |
| [1:02:32](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=3752s) | **PCGrad: proyección de gradientes en conflicto** | Se explica el método que proyecta cada gradiente sobre el plano normal del otro cuando tienen producto interno negativo, con resultados y ablations. |
| [1:07:15](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=4035s) | **Conclusiones sobre escalar a distribuciones amplias** | Se resume que escalar a distribuciones amplias de tareas es difícil y que conviene transmitir información de la tarea más allá de la recompensa. |
| [1:07:45](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=4065s) | **Problemas abiertos: supuestos, distribution shift y multimodalidad** | Se discuten las suposiciones de que train y test comparten distribución, la necesidad de priors multimodales y cuándo conviene usar multitarea. |
| [1:10:55](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=4255s) | **Benchmarks, eficiencia de algoritmos y tareas secuenciales** | Se plantea la necesidad de mejores benchmarks, de reducir el costo computacional de bi-level optimization, de entender teóricamente los métodos y de tratar tareas en secuencia. |
| [1:13:30](https://www.youtube.com/watch?v=o8CLDEAGXGo&t=4410s) | **Hacia sistemas generalistas y cierre del curso** | Se conecta el contenido del curso con la meta de construir sistemas más generales y se recuerdan las fechas de entrega y la evaluación. |
