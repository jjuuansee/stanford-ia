# Lecture 12

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 12 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=-y3ufzjgmlY)

## Resumen

Clase de CS330 sobre meta-learning bayesiano: se motiva por qué hace falta razonar sobre incertidumbre en los parámetros de cada tarea y no solo en las predicciones. Después se repasan familias de algoritmos (black box, optimization-based con MAML, ensembles y muestreo tipo Hamiltonian Monte Carlo) y cómo evaluarlos más allá de la accuracy.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Meta-learning bayesiano, Incertidumbre aleatoria vs epistémica, Calibración y reliability diagrams, Inferencia variacional amortizada, Reparameterization trick, ELBO y KL divergence, MAML como inferencia MAP, Ensembles de MAML, Stein Variational Gradient Descent, Muestreo tipo Hamiltonian Monte Carlo, Coverage de modos en evaluación, Active learning con incertidumbre

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-y3ufzjgmlY) | **Objetivos y repaso de las propiedades del inner loop** | Se presentan los objetivos de la clase y se recuerdan la expresividad y la consistencia estadística que se pedían a los algoritmos de meta-learning. |
| [02:41](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=161s) | **Incertidumbre, tareas compartidas y memorización** | Se motiva la necesidad de razonar sobre ambigüedad y se repasa cómo la dependencia latente theta reduce la entropía de phi, con el caso degenerado de memorización. |
| [07:00](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=420s) | **Límites de los métodos deterministas y ambigüedad en few-shot** | Se explica que los métodos que dan un único parámetro por tarea no representan hipótesis múltiples, algo clave en seguridad, active learning y exploración. |
| [08:37](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=517s) | **Distribuciones sobre y_test y sus limitaciones** | Se analiza qué distribuciones sobre la etiqueta de test se pueden parametrizar (Gaussianas, categóricas, mixturas) y por qué no se puede razonar sobre la incertidumbre de la función. |
| [11:43](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=703s) | **Calibración de redes y tipos de incertidumbre** | Se muestra que las redes entrenadas con máxima verosimilitud están mal calibradas, se introduce el reliability diagram y se distingue incertidumbre de datos de incertidumbre del modelo. |
| [17:31](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=1051s) | **Ensembles, redes bayesianas y el problema de phi sin ground truth** | Se presentan ensembles, redes neuronales bayesianas con medias y varianzas por peso, y se explica por qué no se puede aplicar máxima verosimilitud directamente sobre phi. |
| [21:44](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=1304s) | **Repaso de VAE, ELBO y reparameterization trick** | Se resumen los modelos de variables latentes, la cota inferior del log-likelihood y el reparameterization trick, y se mencionan flows, EBMs y GANs como alternativas. |
| [25:31](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=1531s) | **Meta-learning como inferencia variacional sobre phi** | Se traduce el ELBO a meta-learning tratando cada dataset como dato y phi_i como latente, con q condicionado en el training set y los meta-parámetros en q y en el prior. |
| [36:43](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=2203s) | **Black box bayesiano: ventajas y restricción gaussiana** | Se describe el beneficio de obtener una distribución sobre funciones y el costo de quedar limitado a distribuciones gaussianas sobre phi, aunque una red profunda pueda generar formas complejas. |
| [38:48](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=2328s) | **MAML como inferencia MAP y early stopping como prior** | Se interpreta MAML como una aproximación MAP con prior gaussiano centrado en la inicialización, y se explica que esto no permite muestrear la distribución de tareas. |
| [44:43](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=2683s) | **Gradient descent dentro del inference network** | Se propone usar SGD sobre mu y sigma como red de inferencia, con meta-parámetros que son el punto de partida, y se analizan sus ventajas en tareas fuera de distribución. |
| [51:36](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=3096s) | **Ensembles de MAML y Stein Variational Gradient Descent** | Se describe un ensemble de MAMLs con un término de repulsión tipo SVGD para diversificar las partículas, y se discuten kernels y costos de mantener varias copias. |
| [1:00:14](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=3614s) | **Muestreo tipo Hamiltonian Monte Carlo con ruido y gradient descent** | Se propone aprender un prior sobre los meta-parámetros tal que sumar ruido y correr gradient descent caiga en distintos modos de la posterior, con una sola instancia de modelo. |
| [1:10:28](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=4228s) | **Resumen comparativo de los métodos bayesianos** | Se comparan V0, el black box con VI, los tres enfoques optimization-based y sus compromisos entre expresividad, costo de memoria y complejidad de entrenamiento. |
| [1:11:32](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=4292s) | **Por qué los benchmarks estándar no alcanzan** | Se explica que MiniImagenet y Omniglot sirven como chequeo pero no miden calibración ni ambigüedad real, por lo que hacen falta métricas y problemas más exigentes. |
| [1:14:09](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=4449s) | **Visualizaciones, generación y coverage de modos** | Se muestran regresiones sinusoidales, clasificación con fronteras circulares, generación de viewpoints y métricas de coverage combinadas con accuracy y log-likelihood. |
| [1:18:18](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=4698s) | **Active learning y reliability diagrams** | Se evalúa qué tan rápido baja el error al consultar puntos adicionales, comparando métodos bayesianos con selección aleatoria y con mala incertidumbre. |
| [1:19:19](https://www.youtube.com/watch?v=-y3ufzjgmlY&t=4759s) | **Cierre, próximas clases y tarea 3** | Se anuncian los temas siguientes (domain adaptation, lifelong learning y guest lectures), la pausa de Thanksgiving y la fecha de entrega de la tarea 3. |
