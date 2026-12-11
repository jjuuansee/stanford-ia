# Lecture 6

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 6 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=SUJCgisKW1Y)

## Resumen

La clase de CS330 (Stanford, otoño 2022) cierra el módulo de meta-learning presentando los métodos no paramétricos de few-shot learning, como Siamese networks, matching networks y prototypical networks, que aprenden un embedding y luego clasifican por distancia sin hacer gradient descent en test. Después muestra un caso de estudio real de feedback automático sobre código Python en Code in Place, compara los tres enfoques de meta-learning (black box, optimization-based y no paramétricos) y cierra con aplicaciones en robótica, moléculas y predicción de movimiento.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Few-shot learning, Non-parametric learners, Siamese networks, Matching networks, Prototypical networks, Prototipos (average embedding por clase), Nearest neighbors en espacio aprendido, Expressive power vs. consistency, Task augmentation, Feedback automático con rubricas (Code in Place), CodeBERT / RoBERTa como encoder, Comparación black box vs. optimization-based vs. no paramétrico

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SUJCgisKW1Y) | **Objetivos de la clase y recap de meta-learning** | Se presenta el plan de la clase y se repasan black-box y optimization-based meta-learning, con sus costos de optimización de segundo orden. |
| [03:12](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=192s) | **Nearest neighbors y la idea de métodos no paramétricos** | Se explica por qué métodos simples como nearest neighbors sirven en regímenes de pocos datos y cómo usar learners paramétricos que producen predictores no paramétricos. |
| [04:13](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=253s) | **Elección de la métrica de distancia para comparar imágenes** | Se muestra que la distancia L2 en espacio de píxeles es mala para imágenes y se discuten alternativas como embeddings de redes preentrenadas o métricas aprendidas. |
| [08:30](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=510s) | **Siamese networks: entrenamiento binario y uso como métrica** | Se describe la red siamesa con pesos compartidos que se entrena como clasificador binario de pares y se usa para comparar el test con cada ejemplo de entrenamiento. |
| [13:20](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=800s) | **Mismatch entre meta-train y meta-test y matching networks** | Se argumenta que hay que igualar lo que pasa en meta-train con meta-test, reemplazando el indicador duro por una versión soft diferenciable, lo que lleva a matching networks con votación ponderada. |
| [22:16](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=1336s) | **Predicción directa y limitaciones de votar con varios ejemplos** | Se explica cómo los métodos no paramétricos integran los parámetros de la tarea y por qué la votación independiente de ejemplos puede fallar, motivando el uso de prototipos. |
| [26:27](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=1587s) | **Prototypical networks: promedio por clase y distancia** | Se define el prototipo de cada clase como el promedio de embeddings, se calcula la distancia al test y se aplica softmax sobre distancias negadas, con notas sobre la distancia y mezcla de prototipos. |
| [33:57](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=2037s) | **Ventajas computacionales y limitaciones de los métodos no paramétricos** | Se destaca que el test es totalmente feedforward y rápido, pero que escala mal con K grande y se limita a clasificación. |
| [36:32](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=2192s) | **Caso de estudio: feedback automático en Code in Place** | Se presenta el problema de dar feedback por rúbricas a código Python de 12.000 estudiantes, formulado como meta-learning con tareas por ítem de rúbrica, prototypical networks sobre RoBERTa/CodeBERT y aumento de tareas. |
| [50:23](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=3023s) | **Resultados del despliegue real y chequeo de sesgos** | Se reportan mejoras sobre supervisado de 8% a 17%, acuerdo de estudiantes con el feedback del sistema y utilidad 4.6/5, y ausencia de sesgo por género y país. |
| [54:40](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=3280s) | **Comparación conceptual de los tres enfoques de meta-learning** | Se muestran los tres enfoques como un mismo grafo de cómputo con distinto interior, los híbridos intermedios y las propiedades de expresividad y consistencia. |
| [59:57](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=3597s) | **Costos, recomendaciones y cuándo usar cada enfoque** | Se comparan pros y contras de cada familia, se recomienda métodos no paramétricos para clasificación y optimization-based o black-box en otros casos, y se discute meta-learning frente a multitask con pocas tareas. |
| [1:09:31](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=4171s) | **Uncertainty awareness y aplicaciones de meta-learning** | Se menciona la incertidumbre como propiedad futura y se presentan aplicaciones en imitación de una sola demo, predicción de propiedades moleculares y predicción de movimiento. |
| [1:14:16](https://www.youtube.com/watch?v=SUJCgisKW1Y&t=4456s) | **Tareas con ruido y cierre de la clase** | Se explica que el inner loop puede tener etiquetas ruidosas o distribución distinta, y se cierra con el adelanto de aprendizaje no supervisado y los recordatorios del curso. |
