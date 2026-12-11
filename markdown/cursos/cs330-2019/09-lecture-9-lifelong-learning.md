# Lecture 9 - Lifelong Learning

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 9 de 14 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=c6VpDHoUIjQ)

## Resumen

La clase presenta el problema del lifelong learning, es decir, aprender de forma secuencial y continua a partir de tareas o datos que llegan de a uno, sin tener todo el conjunto de tareas de antemano. Se discuten cómo formularlo y evaluarlo (regret y transfer positivo o negativo), se comparan baselines como SGD y follow the leader con su olvido catastrófico, y se muestran dos enfoques para mejorarlos: meta-learning con mezcla de modelos y GEM con restricciones de gradiente.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Lifelong learning / aprendizaje secuencial, Catastrophic forgetting, Negative backward transfer, Regret en online learning, Follow the leader, SGD en modo streaming, MAML como inicialización para adaptación rápida, Inferencia de tarea con EM y mezcla de modelos, Chinese restaurant process como prior, GEM: memoria episódica y restricciones de gradiente, Quadratic programming para ajustar gradientes, Positive forward transfer

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4s) | **Logística y presentación de la clase** | Se anuncian las fechas de los project milestones y las dos charlas invitadas de la semana siguiente, y se presenta el plan general de la clase. |
| [01:05](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=65s) | **Motivación del aprendizaje secuencial frente a multitarea** | Se explica por qué en el mundo real las tareas llegan de a una y se repasa la diferencia con multitask learning y meta-learning. |
| [03:10](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=190s) | **Ejemplos de sistemas de lifelong learning** | Se mencionan casos como un estudiante que aprende conceptos, un clasificador de imágenes desplegado, un robot con skills crecientes y un asistente médico. |
| [05:16](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=316s) | **Terminología: online, continual e incremental learning** | Se distingue el aprendizaje secuencial de datos secuenciales y de sequential decision-making, y se advierte que la literatura no usa los términos de forma consistente. |
| [07:26](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=446s) | **Ejercicio grupal para definir el problema** | Los alumnos discuten en grupos cómo diseñar experimentos, qué propiedades necesita el algoritmo y cómo evaluarlo para uno de los ejemplos. |
| [32:38](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=1958s) | **Variaciones del problema y consideraciones de diseño** | Se revisan variantes como tareas en curriculum, IID, predecibles o adversarias, fronteras de tarea conocidas o no, y criterios como cómputo, memoria, privacidad e interpretabilidad. |
| [36:51](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=2211s) | **Online learning formal y el escenario streaming** | Se formaliza el bucle de predicción y observación de la etiqueta, se contrastan los supuestos IID y no estacionarios, y se define la restricción de streaming sin memoria. |
| [41:01](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=2461s) | **Regret como métrica teórica de online learning** | Se define el regret como la diferencia entre la pérdida acumulada y la del mejor modelo en retrospectiva, y se explica por qué un regret lineal es trivial de obtener. |
| [45:46](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=2746s) | **Transfer positivo y negativo como métricas prácticas** | Se definen el forward y backward transfer, positivos y negativos, y se muestra con un ejemplo de grasping y pick and place que el transfer no es simétrico. |
| [48:58](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=2938s) | **Baselines: follow the leader y SGD con olvido** | Se analizan follow the leader, que reentrena sobre todos los datos con alto costo de memoria y cómputo, y SGD en streaming, barato pero propenso al catastrophic forgetting. |
| [56:27](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=3387s) | **Meta-learning para online learning en terrenos** | Se retoma el caso del agente que atraviesa terrenos y se propone usar una inicialización MAML para adaptarse más rápido que SGD continuo. |
| [59:32](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=3572s) | **Mezcla de modelos con inferencia de tarea online** | Se plantea un modelo de mezcla con un conjunto de parámetros por tarea, la inferencia de tarea como paso E de EM y la actualización por SGD ponderada, con un prior tipo Chinese restaurant process para crear tareas nuevas. |
| [1:08:34](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4114s) | **Limitaciones de actualizar la inicialización meta-aprendida** | Se discute que incorporar datos nuevos al prior requiere una actualización lenta del meta-modelo y que una red sin meta-entrenamiento no se adapta bien. |
| [1:10:42](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4242s) | **Resultados experimentales del enfoque de mezcla** | Se comparan los métodos en escenarios de patas bloqueadas constantes y alternadas, mostrando que la meta-inicialización y la mezcla de modelos superan a los baselines. |
| [1:14:24](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4464s) | **Segundo caso: GEM y memoria episódica** | Se presenta GEM como forma de evitar el backward transfer negativo aprendiendo desde cero, guardando una pequeña memoria por tarea y evitando que las actualizaciones empeoren esas tareas. |
| [1:16:34](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4594s) | **Restricciones de gradiente y programación cuadrática en GEM** | Bajo linealidad local, la restricción se reescribe como productos internos no negativos entre gradientes, lo que permite resolver el ajuste del gradiente con un QP. |
| [1:20:20](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4820s) | **Experimentos con MNIST y CIFAR y crítica de benchmarks** | Se muestran los resultados en permutaciones y rotaciones de MNIST y en CIFAR-100, y se advierte que estos benchmarks son poco representativos porque es fácil guardar todos los datos. |
| [1:22:28](https://www.youtube.com/watch?v=c6VpDHoUIjQ&t=4948s) | **Conclusiones y recordatorios finales** | Se resume que lifelong learning abarca muchas variantes, que definir el problema es lo más difícil y que meta-learning es una porción del problema, y se recuerdan las entregas y las charlas invitadas. |
