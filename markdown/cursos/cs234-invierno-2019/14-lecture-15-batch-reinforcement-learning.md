# Lecture 15 - Batch Reinforcement Learning

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 14 de 15 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=zPU1SRHuAW8)

## Resumen

La clase presenta el aprendizaje por refuerzo seguro en modo batch (offline), donde solo se dispone de datos históricos generados por otra política y se quiere estimar y garantizar la calidad de una nueva política antes de desplegarla. Explica la evaluación off-policy con importance sampling, sus variantes (per-decision, weighted, doubly robust y control variates), y cómo obtener cotas de confianza con Hoeffding para decidir cuándo una política nueva es realmente mejor.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** batch reinforcement learning, off-policy evaluation, importance sampling, weighted importance sampling, per-decision importance sampling, doubly robust estimator, control variates, cobertura (support), política de comportamiento, cotas de confianza de Hoeffding, mejora segura (safe policy improvement), varianza del estimador

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zPU1SRHuAW8) | **Logística del examen, grupos y quiz** | Se explican el formato del examen individual y grupal, la asignación de salas y el quiz de la semana siguiente. |
| [02:44](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=164s) | **Batch RL seguro y ejemplo de estudiantes** | Se presenta el problema con dos grupos de estudiantes con distinto orden de actividades y se discuten los desafíos de datos censurados y generalización. |
| [09:42](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=582s) | **Qué significa seguridad en batch RL** | Se define seguridad como tener confianza en el desempeño esperado antes de desplegar una política, y se distinguen otras formas como exploración segura y sensibilidad al riesgo. |
| [11:16](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=676s) | **Notación, objetivo y estimación de la política de comportamiento** | Se fijan la notación de trayectorias y datos, el objetivo de que la política obtenida sea al menos tan buena como la de comportamiento, y cómo estimar su valor por Monte Carlo. |
| [17:38](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=1058s) | **Pipeline en tres pasos y mejora segura** | Se describe el flujo de evaluación off-policy, obtención de cotas de confianza y optimización de políticas con garantías de mejora. |
| [22:02](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=1322s) | **Evaluación off-policy frente a Q-learning** | Se argumenta por qué conviene un estimador insesgado basado en retornos en lugar de Q-learning, que samplea y bootstrapea y puede tener sesgo. |
| [24:09](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=1449s) | **Distribution mismatch e importance sampling en RL** | Se explica por qué las distribuciones de trayectorias difieren entre políticas y cómo reponderar los datos con la razón de probabilidades de las trayectorias. |
| [36:31](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=2191s) | **Cobertura, per-decision y weighted importance sampling** | Se analiza el supuesto de cobertura, la reducción de varianza usando solo recompensas pasadas y la versión ponderada que renormaliza los pesos, con el trade-off entre sesgo y varianza. |
| [50:49](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=3049s) | **Control variates y estimador doubly robust** | Se introduce la idea de restar una variable de control con esperanza conocida para reducir varianza y se presenta el estimador doubly robust que combina importance sampling con un modelo o Q estimado. |
| [57:17](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=3437s) | **Comparación empírica en Gridworld y estimador de MSE** | Se comparan modelos, importance sampling y variantes sobre un Gridworld según el error cuadrático medio, y se propone un estimador que optimiza directamente el MSE usando cotas sobre el sesgo. |
| [1:05:08](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=3908s) | **Hoeffding aplicado a evaluación off-policy** | Se usa la desigualdad de Hoeffding para obtener cotas inferiores sobre el valor de una política evaluada con datos antiguos. |
| [1:09:25](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=4165s) | **Pesos de importancia explosivos y cotas vacías** | Se muestra que el producto de pesos de importancia en horizontes largos, como en Mountain Car, hace que las cotas de Hoeffding sean vacías por su rango enorme. |
| [1:12:33](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=4353s) | **Cota conservadora que descarta la cola superior** | Se propone recortar la cola superior de los retornos ponderados para obtener cotas inferiores informativas, con resultados comparados contra otras desigualdades y una aplicación en marketing digital. |
| [1:15:40](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=4540s) | **Optimización con cotas y aplicación en diabetes** | Se describe cómo separar datos para optimizar y evaluar políticas con cotas de confianza, y se menciona un simulador de diabetes para regulación de insulina. |
| [1:17:46](https://www.youtube.com/watch?v=zPU1SRHuAW8&t=4666s) | **Desafíos abiertos y objetivos de aprendizaje** | Se mencionan horizontes largos, equidad del importance sampling, políticas de comportamiento desconocidas y transfer learning, y se cierra con los objetivos del tema. |
