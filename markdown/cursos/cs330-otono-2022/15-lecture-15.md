# Lecture 15

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 15 de 17 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=tQjDijHgblg)

## Resumen

La clase explica el lifelong learning como aprendizaje secuencial, donde las tareas o los datos llegan uno a uno, y muestra por qué el término es ambiguo en la literatura. Repasa métricas como el regret y la transferencia positiva o negativa, compara los enfoques básicos (follow the leader y SGD) y presenta GEM, un método con memoria episódica pequeña para evitar el olvido catastrófico. Cierra conectando el problema con el meta-learning, evaluando qué tan rápido aprende el modelo cada tarea nueva.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** lifelong learning, aprendizaje secuencial, streaming setting, regret, transferencia forward y backward, catastrophic forgetting, follow the leader, SGD en línea, GEM (gradient episodic memory), restricciones sobre gradientes, online meta-learning, warm start

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tQjDijHgblg) | **Motivación y ejemplos de aprendizaje secuencial** | Se introduce el problema de aprender tareas que llegan en secuencia, con ejemplos como estudiantes, robots, asistentes virtuales y sistemas de imágenes con usuarios que se suman. |
| [03:50](https://www.youtube.com/watch?v=tQjDijHgblg&t=230s) | **Terminología confusa y diferencias con datos secuenciales** | Se explica que términos como online, lifelong, continual o incremental learning se usan de forma intercambiable y se distingue el aprendizaje secuencial de los datos secuenciales y la toma de decisiones secuencial. |
| [05:23](https://www.youtube.com/watch?v=tQjDijHgblg&t=323s) | **Ejercicio en grupos sobre diseño del problema** | Los grupos discuten un caso concreto y responden cómo armarían el experimento, qué propiedades debería tener el algoritmo y cómo evaluarlo, y se comparan las respuestas. |
| [20:13](https://www.youtube.com/watch?v=tQjDijHgblg&t=1213s) | **Consensos y variantes: adaptabilidad, distribución y restricciones** | Se resumen las coincidencias del ejercicio y se analizan variaciones como tareas IID, secuencias adversariales, cambios continuos, costo de memoria y privacidad de los datos. |
| [26:30](https://www.youtube.com/watch?v=tQjDijHgblg&t=1590s) | **Formalización del problema online y streaming** | Se define el protocolo de predecir, observar la etiqueta y actualizar en cada paso, y se diferencian los escenarios IID, no estacionarios y de streaming sin almacenamiento. |
| [32:29](https://www.youtube.com/watch?v=tQjDijHgblg&t=1949s) | **Regret y por qué conviene que crezca sublinealmente** | Se define el regret como la pérdida acumulada del algoritmo menos la del mejor parámetro en retrospectiva, y se muestra con un ejemplo de basketball que una predicción constante da regret lineal. |
| [41:31](https://www.youtube.com/watch?v=tQjDijHgblg&t=2491s) | **Transferencia positiva y negativa, forward y backward** | Se definen las cuatro direcciones de transferencia y se muestra cuándo aparecen, como el olvido por poca memoria o la falta de capacidad del modelo. |
| [46:48](https://www.youtube.com/watch?v=tQjDijHgblg&t=2808s) | **Enfoques básicos: follow the leader y SGD en línea** | Se comparan reentrenar con todos los datos acumulados, con warm start, contra dar un paso de gradiente por cada dato, analizando costos de memoria, cómputo y olvido catastrófico. |
| [51:36](https://www.youtube.com/watch?v=tQjDijHgblg&t=3096s) | **Experimento de robots con fine-tuning continuo** | Un modelo de grasping preentrenado con 580 mil intentos se adapta a nuevas condiciones de luz y objetos mezclando datos originales y nuevos, con mejoras claras de tasa de éxito. |
| [54:49](https://www.youtube.com/watch?v=tQjDijHgblg&t=3289s) | **GEM: memoria episódica y restricciones sobre gradientes** | Se propone guardar pocos ejemplos por tarea y exigir que cada actualización no empeore las tareas pasadas, formalizado como restricciones sobre gradientes resueltas con un programa cuadrático. |
| [1:02:52](https://www.youtube.com/watch?v=tQjDijHgblg&t=3772s) | **Resultados de GEM en benchmarks sintéticos** | Se muestran resultados en permutaciones y rotaciones de MNIST y en CIFAR-100, donde GEM retiene mejor el desempeño en tareas viejas, y se advierte que estos benchmarks son artificiales. |
| [1:06:40](https://www.youtube.com/watch?v=tQjDijHgblg&t=4000s) | **Online meta-learning y follow the meta-leader** | Se cambia la evaluación para medir el desempeño después de un pequeño conjunto de datos por tarea y se propone meta-entrenar sobre todos los datos vistos, con resultados que mejoran eficiencia y error. |
| [1:11:30](https://www.youtube.com/watch?v=tQjDijHgblg&t=4290s) | **Conclusiones: variedad de settings y meta-learning** | Se resume que existen muchos tipos de lifelong learning bajo el mismo nombre, que definir bien el problema es clave, y que el meta-learning puede verse como una porción de este problema. |
