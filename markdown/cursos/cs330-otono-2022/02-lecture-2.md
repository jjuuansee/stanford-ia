# Lecture 2

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 2 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=vI46tzt4O7Y)

## Resumen

La clase introduce el multi-task learning como entrenar una sola red para resolver varias tareas a la vez, definiendo formalmente qué es una tarea y cómo indicarle a la red cuál debe resolver. Después repasa las decisiones de diseño clave (cómo condicionar la red, cómo ponderar las losses, cómo optimizar y qué hacer ante negative transfer) y cierra con un caso de estudio sobre recomendaciones de YouTube.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** multi-task learning, definición formal de tarea (p(x), p(y|x), loss), task descriptor z_i, condicionamiento de la red en la tarea, parámetros compartidos vs específicos por tarea, concatenación vs condicionamiento aditivo, condicionamiento multiplicativo y multi-head, ponderación de tareas en la loss, minimax sobre la tarea de peor loss, mini-batches de tareas, negative transfer, mixture of experts con gating (MMoE)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vI46tzt4O7Y) | **Plan de la clase y notación supervisada** | Se presentan los objetivos de la clase y la notación básica de una red neuronal con entradas x, salidas y y parámetros theta. |
| [02:40](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=160s) | **Loss y definición formal de tarea** | Se define la loss como negative log likelihood y se formaliza una tarea como la tupla de distribuciones p(x), p(y\|x) y su función de loss. |
| [05:52](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=352s) | **Tipos de multi-task y estructura compartida** | Se muestran ejemplos de multi-task classification, multi-label y tareas que solo cambian la distribución de labels, y se discute qué significa compartir estructura entre tareas. |
| [12:14](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=734s) | **Task descriptor z_i** | Se explica cómo indicarle a la red qué tarea debe resolver mediante un descriptor, desde un one-hot hasta una descripción en lenguaje natural. |
| [14:50](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=890s) | **Objetivo como suma de losses y preguntas sobre datos** | Se formula el objetivo como la suma de las losses de todas las tareas y se responde si cada tarea necesita su propio dataset y cómo entra el descriptor en la red. |
| [18:33](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=1113s) | **Extremos de compartir parámetros** | Se comparan los dos extremos de condicionamiento: redes completamente separadas por tarea y una sola red que comparte casi todo. |
| [23:15](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=1395s) | **Parámetros compartidos vs específicos y entrenamiento secuencial** | Se reescribe el objetivo separando parámetros compartidos y específicos, y se aclara que el entrenamiento puede ser simultáneo o secuencial. |
| [26:53](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=1613s) | **Condicionamiento como decisión de sharing** | Se plantea que elegir cómo condicionar la red equivale a elegir dónde y cuánto compartir parámetros entre tareas. |
| [30:11](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=1811s) | **Concatenación vs condicionamiento aditivo** | Se demuestra que concatenar z con la entrada es equivalente a sumar representaciones lineales de z y x, a partir de un ejercicio en parejas. |
| [33:54](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=2034s) | **Multi-head y condicionamiento multiplicativo** | Se presentan la arquitectura multi-head y el condicionamiento multiplicativo como una forma más expresiva que generaliza redes e heads independientes. |
| [37:47](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=2267s) | **Descriptores de tarea: lenguaje y embeddings** | Se resume que las arquitecturas básicas alcanzan y se discute si el lenguaje da más información que el one-hot y si existen task embeddings tipo word vectors. |
| [42:31](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=2551s) | **Ponderación de tareas en la función objetivo** | Se discuten criterios para asignar pesos a las tareas: cantidad de datos, magnitud de la loss, importancia relativa o tratar los pesos como hiperparámetros. |
| [47:16](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=2836s) | **Minimax sobre la tarea de peor loss** | Se propone optimizar siempre la tarea con mayor loss para equilibrar tareas, con utilidad en fairness, y se mencionan sus costos y el DRO. |
| [53:05](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=3185s) | **Optimización con mini-batches de tareas** | Se describe el proceso de SGD o Adam muestreando tareas y datos por tarea en cada mini-batch para que todas se muestreen uniformemente. |
| [55:42](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=3342s) | **Negative transfer y cómo diagnosticarlo** | Se muestra con CIFAR-100 que el multi-task puede rendir peor que entrenar por separado y se propone compartir menos o usar pre-entrenamiento y soft parameter sharing. |
| [1:01:27](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=3687s) | **Compartir poco vs mucho y similitud entre tareas** | Se explica que el overfitting indica compartir más y que medir la similitud entre tareas es un problema abierto, con un método basado en gradientes como aproximación. |
| [1:04:07](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=3847s) | **Recap teórico y cantidad de datos por tarea** | Se resumen los conceptos principales de la parte teórica y se responde que multi-task ayuda más cuando hay poco dato por tarea. |
| [1:06:41](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=4001s) | **Caso de estudio: recomendaciones de YouTube** | Se presenta el pipeline de recomendación de videos con generación de candidatos, ranking y las entradas de usuario y de video. |
| [1:09:17](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=4157s) | **Engagement y satisfacción como objetivos** | Se describe que el modelo predice clicks, tiempo de visualización, likes y ratings, y que el score final se arma con pesos elegidos a mano. |
| [1:11:54](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=4314s) | **Problemas sociales de optimizar engagement** | En discusión, se señalan datos faltantes, desbalance, feedback loops y el riesgo de optimizar tiempo de uso sin considerar el bien de los usuarios. |
| [1:13:25](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=4405s) | **Arquitectura MMoE y resultados en producción** | Se explica la arquitectura multi-gate mixture of experts, con gating softmax por tarea, y se muestran sus mejoras y la especialización de expertos frente al shared bottom. |
| [1:17:08](https://www.youtube.com/watch?v=vI46tzt4O7Y&t=4628s) | **Recap final y adelanto de transfer learning** | Se resumen las decisiones clave de diseño en multi-task (conditioning, pesos y grado de sharing) y se anuncia que la próxima clase cubre transfer learning. |
