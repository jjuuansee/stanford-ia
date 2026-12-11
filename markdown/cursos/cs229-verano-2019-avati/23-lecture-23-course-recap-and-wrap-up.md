# Lecture 23 - Course Recap and Wrap Up

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 23 de 23 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=_-uzSvC5m60)

## Resumen

Es el último repaso del curso CS229 de Stanford (verano 2019), en el que el docente recorre los temas del examen final. Cubre desde regresión lineal y logística hasta modelos generativos, kernels, redes neuronales, bias-variance, aprendizaje por refuerzo y aprendizaje no supervisado. Cierra con una reflexión sobre el uso responsable de machine learning.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Regresión lineal y regresión logística, Método de Newton, Perceptrón, Familia exponencial y GLM, Máxima verosimilitud vs. máxima entropía, GDA y Naive Bayes, Kernels y teorema de Mercer, Support vector machines (SVM), Gaussian processes, Backpropagation, Bias-variance y regularización, Value iteration y policy iteration, EM, GMM y PCA, Variational autoencoder (VAE)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_-uzSvC5m60) | **Repaso de regresión lineal, logística y Newton** | Se recuerdan las interpretaciones de la regresión lineal, la regresión logística como clasificador probabilístico y el método de Newton para encontrar puntos estacionarios. |
| [02:09](https://www.youtube.com/watch?v=_-uzSvC5m60&t=129s) | **Perceptrón y su regla de actualización** | Se explica el perceptrón como algoritmo en streaming, su regla de actualización ante errores y la garantía de converger a un hiperplano separador si existe. |
| [08:03](https://www.youtube.com/watch?v=_-uzSvC5m60&t=483s) | **Familia exponencial y modelos lineales generalizados** | Se definen la familia exponencial, el sufficient statistic, el natural parameter y el log partition function, y cómo un GLM conecta x con y mediante Theta transpose x. |
| [17:43](https://www.youtube.com/watch?v=_-uzSvC5m60&t=1063s) | **Máxima verosimilitud y máxima entropía** | Se muestra la dualidad entre MLE en la familia exponencial y maximizar la entropía sujeta a restricciones sobre los estadísticos suficientes. |
| [19:57](https://www.youtube.com/watch?v=_-uzSvC5m60&t=1197s) | **Modelos generativos vs. discriminativos y GDA** | Se contrastan modelar p(y\|x) con modelar p(x\|y)p(y) y se analiza GDA, cuya posterior toma forma logística con covarianza compartida y cuándo conviene cada enfoque. |
| [31:32](https://www.youtube.com/watch?v=_-uzSvC5m60&t=1892s) | **Naive Bayes y Laplace smoothing** | Se explican el supuesto de independencia condicional, los modelos de evento Bernoulli y multinomial para texto, y el suavizado de Laplace para palabras raras. |
| [40:39](https://www.youtube.com/watch?v=_-uzSvC5m60&t=2439s) | **Kernels, feature maps y teorema de Mercer** | Se define un kernel como producto interno en un espacio de features posiblemente infinito y se presenta la condición de matriz de kernel simétrica y semidefinida positiva. |
| [48:41](https://www.youtube.com/watch?v=_-uzSvC5m60&t=2921s) | **Kernel trick, SVM y vectores de soporte** | Se explica cómo reescribir algoritmos con productos internos para usar kernels y por qué SVM maximiza el margen geométrico, dando soluciones dispersas con support vectors. |
| [56:10](https://www.youtube.com/watch?v=_-uzSvC5m60&t=3370s) | **Gaussian processes para regresión** | Se presentan los procesos gaussianos como extensión de la gaussiana a dimensión infinita, con predicción por marginalización y condicionamiento usando una matriz de covarianza kernel. |
| [1:00:53](https://www.youtube.com/watch?v=_-uzSvC5m60&t=3653s) | **Redes neuronales fully connected y backpropagation** | Se describen las capas con no linealidades, la función de pérdida escalar y cómo backpropagation aplica la regla de la cadena con Jacobianos para obtener los gradientes. |
| [1:07:47](https://www.youtube.com/watch?v=_-uzSvC5m60&t=4067s) | **Bias-variance y descomposición del error** | Se distingue machine learning de la optimización, se descompone el error de test en irreducible error, bias y variance, y se usa el error de train y la brecha con validación para decidir acciones. |
| [1:15:46](https://www.youtube.com/watch?v=_-uzSvC5m60&t=4546s) | **Regularización como MAP con priors** | Se justifica la penalización de normas de los parámetros y su interpretación bayesiana: norma 2 equivale a prior gaussiano y norma 1 a prior de Laplace. |
| [1:17:55](https://www.youtube.com/watch?v=_-uzSvC5m60&t=4675s) | **Procesos de decisión de Markov: valor y política** | Se formaliza el RL con un MDP (estados, acciones, transiciones, descuento y recompensa) y se definen política, función de valor y policy evaluation. |
| [1:23:46](https://www.youtube.com/watch?v=_-uzSvC5m60&t=5026s) | **Policy iteration, value iteration y fitted VI** | Se comparan los algoritmos que alternan evaluación y mejora de política, el operador de Bellman como contracción hacia V* y la versión aproximada con un modelo parametrizado. |
| [1:34:57](https://www.youtube.com/watch?v=_-uzSvC5m60&t=5697s) | **Clustering y subespacios: k-means, PCA, GMM** | Se presentan el aprendizaje no supervisado como clustering o búsqueda de subespacios, con k-means y PCA como versiones no probabilísticas y GMM y factor analysis como sus equivalentes probabilísticos. |
| [1:38:13](https://www.youtube.com/watch?v=_-uzSvC5m60&t=5893s) | **Algoritmo EM: pasos E y M** | Se explica EM como procedimiento iterativo que calcula la posterior de las variables latentes en el paso E y maximiza el ELBO en el paso M, con garantía de convergencia. |
| [1:41:26](https://www.youtube.com/watch?v=_-uzSvC5m60&t=6086s) | **ICA y extensión de EM a semi-supervisado** | Se repasa ICA para separación de fuentes con supuesto no gaussiano y cómo EM se extiende al aprendizaje semi-supervisado. |
| [1:43:04](https://www.youtube.com/watch?v=_-uzSvC5m60&t=6184s) | **Variational autoencoder y amortized inference** | Se presenta el VAE, con un encoder que predice la posterior aproximada y un decoder, y la idea de amortized inference frente a un Q por cada ejemplo de EM. |
| [1:44:42](https://www.youtube.com/watch?v=_-uzSvC5m60&t=6282s) | **Métricas de evaluación, mencionadas brevemente** | Se mencionan las métricas de evaluación vistas en la última clase, remitiendo a las diapositivas por falta de tiempo. |
| [1:45:14](https://www.youtube.com/watch?v=_-uzSvC5m60&t=6314s) | **Reflexión ética: correlación, sesgos y responsabilidad** | Se advierte que machine learning encuentra correlaciones sin causalidad y que los sesgos del dataset pasan a las predicciones, especialmente cuando las predicciones disparan acciones. |
| [1:47:20](https://www.youtube.com/watch?v=_-uzSvC5m60&t=6440s) | **Aplicaciones, investigación y cierre del curso** | Se destaca el alcance de ML en distintos campos y la oportunidad de investigar, y se cierra con consejos para el final y agradecimientos. |
