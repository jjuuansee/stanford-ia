# Lecture 2 - Multi-Task Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 2 de 14 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=z42FTu87Eh4)

## Resumen

La clase introduce el aprendizaje multitarea (multi-task learning) con redes neuronales: define qué es una tarea, cómo condicionar el modelo sobre la tarea y cuánto compartir parámetros entre tareas. También cubre cómo ponderar las pérdidas, cómo optimizar, y los problemas típicos como el negative transfer y el overfitting. Cierra con un caso de estudio del sistema de recomendación multitarea de YouTube (Multi-gate Mixture of Experts).

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Aprendizaje multitarea (multi-task learning), Definición formal de tarea: p(x), p(y|x) y loss, Task descriptor (z_i) y one-hot encoding, Compartición de parámetros (hard y soft parameter sharing), Condicionamiento concatenativo, aditivo y multiplicativo, Ponderación de tareas (GradNorm, incertidumbre homoscedástica), Frente de Pareto y optimización del peor caso, Negative transfer, Multi-gate Mixture of Experts (MMoE), Mini-batches estratificados por tarea

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=z42FTu87Eh4) | **Plan de la clase y objetivos de aprendizaje** | Se presenta la agenda: multi-task learning, nociones básicas de transfer learning, un caso de estudio real y los objetivos de la clase. |
| [01:11](https://www.youtube.com/watch?v=z42FTu87Eh4&t=71s) | **Notación y aprendizaje de una sola tarea** | Se define x como entrada, y como salida, theta como parámetros de la red y la función de pérdida con descenso por gradiente estocástico para el caso single-task. |
| [03:18](https://www.youtube.com/watch?v=z42FTu87Eh4&t=198s) | **Definición formal de tarea y tipos de multitarea** | Una tarea se define como p(x), p(y\|x) y la función de pérdida, y se muestran ejemplos de multitask classification, multi-label learning y casos con pérdidas distintas. |
| [08:33](https://www.youtube.com/watch?v=z42FTu87Eh4&t=513s) | **Preguntas sobre distribuciones y ejemplos de tareas** | Se responden dudas sobre qué significan p(x) y p(y\|x), cómo tratar caracteres de distintos idiomas como tareas y si se puede ver el problema como una sola tarea. |
| [15:33](https://www.youtube.com/watch?v=z42FTu87Eh4&t=933s) | **Task descriptor z_i y cómo informa la tarea al modelo** | Se introduce z_i como descriptor de la tarea (one-hot, metadatos o descripción en lenguaje) para que el modelo sepa qué tarea debe resolver. |
| [20:16](https://www.youtube.com/watch?v=z42FTu87Eh4&t=1216s) | **Objetivo vanilla y mapa de decisiones de diseño** | Se presenta la suma de pérdidas por tarea como objetivo base y se enumeran las decisiones de diseño sobre el modelo, el objetivo y la optimización. |
| [21:21](https://www.youtube.com/watch?v=z42FTu87Eh4&t=1281s) | **Condicionamiento sobre la tarea y compartición de parámetros** | Se analiza cómo condicionar la red con el one-hot de la tarea, desde redes totalmente separadas hasta compartir todo, usando gating multiplicativo y ramas. |
| [29:23](https://www.youtube.com/watch?v=z42FTu87Eh4&t=1763s) | **Gradientes con parámetros compartidos y datos desbalanceados** | Se explica cómo se actualizan los parámetros compartidos y específicos de cada tarea, y cómo estratificar los batches para evitar que una tarea domine el entrenamiento. |
| [34:42](https://www.youtube.com/watch?v=z42FTu87Eh4&t=2082s) | **Condicionamiento concatenativo, aditivo y multiplicativo** | Se comparan las formas de condicionar: concatenar, sumar mediante una capa lineal (equivalentes a concatenar) y multiplicar, que es más expresivo por capa, y se discute la relación con la arquitectura multi-cabeza y con attention. |
| [48:01](https://www.youtube.com/watch?v=z42FTu87Eh4&t=2881s) | **Ponderación de tareas: pesos manuales y heurísticas** | Se explica por qué conviene ponderar las tareas, las opciones manuales y la heurística de GradNorm que iguala la magnitud de los gradientes. |
| [50:10](https://www.youtube.com/watch?v=z42FTu87Eh4&t=3010s) | **Pesos según incertidumbre homoscedástica** | Se deriva desde máxima verosimilitud que el peso de cada tarea depende de su varianza aprendida, de modo que las tareas más inciertas pesan menos. |
| [57:02](https://www.youtube.com/watch?v=z42FTu87Eh4&t=3422s) | **Frente de Pareto y optimización del peor caso** | Se define optimalidad de Pareto y se propone optimizar la tarea de peor desempeño, con aplicaciones en robustez y fairness, y se discute cuándo conviene cada enfoque. |
| [1:03:53](https://www.youtube.com/watch?v=z42FTu87Eh4&t=3833s) | **Optimización con mini-batches por tarea** | Se describe el procedimiento de muestrear tareas y mini-batches, calcular las pérdidas, hacer backpropagation y actualizar con Adam, cuidando la escala de las pérdidas. |
| [1:05:25](https://www.youtube.com/watch?v=z42FTu87Eh4&t=3925s) | **Negative transfer, sobreajuste y soft parameter sharing** | Se muestran casos donde entrenar juntas las tareas empeora el resultado, sus causas (interferencia de gradientes, capacidad) y cómo mitigarlo con menos compartición o soft parameter sharing. |
| [1:10:42](https://www.youtube.com/watch?v=z42FTu87Eh4&t=4242s) | **Caso de estudio: ranking de videos en YouTube** | Se describe el pipeline de recomendación (candidatos y ranking) y las métricas de engagement y satisfacción combinadas con pesos ajustados a mano, junto con una reflexión sobre sus riesgos. |
| [1:15:28](https://www.youtube.com/watch?v=z42FTu87Eh4&t=4528s) | **Multi-gate Mixture of Experts y resultados** | Se presenta la arquitectura MMoE, con expertos y gating softmax por tarea, su entrenamiento en TPUs y los resultados offline y en A/B testing. |
| [1:17:42](https://www.youtube.com/watch?v=z42FTu87Eh4&t=4662s) | **Cierre y recordatorios** | Se resumen las decisiones de diseño del multitask learning, se posterga el transfer learning para una clase futura y se responden preguntas finales. |
