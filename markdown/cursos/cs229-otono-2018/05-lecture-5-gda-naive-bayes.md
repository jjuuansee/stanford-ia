# Lecture 5 - GDA & Naive Bayes

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 5 de 21 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=nt63k3bfXS0)

## Resumen

La clase presenta los algoritmos generativos de aprendizaje, en contraste con los discriminativos como la regresión logística. Desarrolla Gaussian Discriminant Analysis (GDA) con sus parámetros y su estimación por máxima verosimilitud, y luego introduce Naive Bayes para clasificar texto, como el filtrado de spam.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Modelos generativos vs discriminativos, Regla de Bayes, Clase prior P(y), Gaussiana multivariada, Matriz de covarianza compartida, Gaussian Discriminant Analysis (GDA), Máxima verosimilitud conjunta, Frontera de decisión lineal, Sigmoide como forma de P(y|x), Naive Bayes, Supuesto de independencia condicional, Representación bag of words binaria

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:03](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3s) | **Discriminativos vs generativos: introducción general** | Se presentan los algoritmos discriminativos vistos hasta ahora y se anuncia que la clase tratará algoritmos generativos, GDA y Naive Bayes. |
| [02:09](https://www.youtube.com/watch?v=nt63k3bfXS0&t=129s) | **Enfoque generativo: modelar cada clase por separado** | Se contrasta buscar una frontera que separe las clases con modelar cómo luce cada clase (tumores malignos y benignos) y clasificar comparando contra esos modelos. |
| [04:22](https://www.youtube.com/watch?v=nt63k3bfXS0&t=262s) | **Formalización: P(y|x) frente a P(x|y) y P(y)** | Se formaliza que el discriminativo aprende P(y\|x) y el generativo aprende P(x\|y) más la clase prior P(y), y que con Bayes se obtiene P(y\|x). |
| [08:17](https://www.youtube.com/watch?v=nt63k3bfXS0&t=497s) | **GDA: supuesto de features gaussianas por clase** | Se plantea el supuesto central de GDA: dado y, las features continuas x siguen una distribución gaussiana, con x en R^n y sin el término x0 = 1. |
| [09:51](https://www.youtube.com/watch?v=nt63k3bfXS0&t=591s) | **Gaussiana multivariada: media y covarianza** | Se define la gaussiana multivariada con vector de media y matriz de covarianza, y se muestra con ejemplos cómo cambian la forma y la orientación al variar Σ y μ. |
| [18:49](https://www.youtube.com/watch?v=nt63k3bfXS0&t=1129s) | **Parámetros del modelo GDA: μ0, μ1, Σ y φ** | Se escriben P(x\|y=0), P(x\|y=1) y P(y) como Bernoulli con parámetro φ, y se explica que ambas clases comparten la misma Σ pero tienen medias distintas. |
| [23:32](https://www.youtube.com/watch?v=nt63k3bfXS0&t=1412s) | **Máxima verosimilitud conjunta del modelo generativo** | Se define la verosimilitud conjunta P(x,y) como función objetivo, a diferencia de la verosimilitud condicional usada en los discriminativos, y se plantea su maximización. |
| [27:05](https://www.youtube.com/watch?v=nt63k3bfXS0&t=1625s) | **Estimadores de máxima verosimilitud para φ, μ y Σ** | Se obtienen las fórmulas cerradas: φ como fracción de positivos, μ0 y μ1 como promedios por clase y Σ como covarianza ponderada, con intuición de conteo y promedio. |
| [33:56](https://www.youtube.com/watch?v=nt63k3bfXS0&t=2036s) | **Predicción con Bayes y notación arg max** | Se explica cómo predecir la clase más probable usando Bayes y arg max, y que el denominador P(x) puede omitirse si solo se necesita la clase. |
| [36:36](https://www.youtube.com/watch?v=nt63k3bfXS0&t=2196s) | **Comparación visual: regresión logística vs GDA** | Sobre un mismo dataset 2D se muestra cómo la regresión logística converge a una línea separadora con gradient descent, mientras GDA ajusta dos gaussianas y obtiene otra frontera. |
| [39:16](https://www.youtube.com/watch?v=nt63k3bfXS0&t=2356s) | **Frontera lineal, Σ compartida y preguntas de la clase** | Se explica que Σ compartida produce una frontera lineal, que usar Σ distintas agrega parámetros y vuelve la frontera no lineal, y se responden preguntas sobre simetría de Σ y autovectores. |
| [40:54](https://www.youtube.com/watch?v=nt63k3bfXS0&t=2454s) | **GDA y regresión logística: ambos producen una sigmoide** | Se muestra que P(y=1\|x) en GDA tiene forma sigmoide, por lo que ambos modelos llegan a una función logística, aunque con parámetros distintos. |
| [48:25](https://www.youtube.com/watch?v=nt63k3bfXS0&t=2905s) | **Supuestos fuertes vs débiles: GDA y regresión logística** | Se argumenta que GDA hace supuestos más fuertes que implican la forma logística, por lo que es más eficiente si son correctos, mientras la regresión logística es más robusta. |
| [56:21](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3381s) | **Eficiencia computacional de GDA frente a iteraciones** | Se señala que GDA no requiere procesos iterativos, solo calcular medias y covarianzas, lo que lo hace útil cuando hay que entrenar muchos modelos. |
| [57:56](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3476s) | **Covarianzas distintas y tests de normalidad** | Se responde qué pasa con covarianzas distintas (frontera cuadrática) y se discute si conviene testear la normalidad antes de usar GDA, con la práctica de mirar los datos y usar conocimiento del dominio. |
| [1:00:01](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3601s) | **Big data vs habilidad de diseño con pocos datos** | Se argumenta que con muchos datos casi todos los métodos rinden bien, pero con pocos datos la elección de supuestos correctos marca la diferencia entre equipos. |
| [1:02:07](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3727s) | **Familia exponencial y extensión a múltiples clases** | Se menciona que si ambas clases pertenecen a la misma familia exponencial con distinto parámetro natural, la posterior es logística, y se introduce softmax para más de dos clases. |
| [1:03:48](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3828s) | **Naive Bayes: clasificación de texto y filtro de spam** | Se introduce Naive Bayes como primera incursión en procesamiento de lenguaje natural, con ejemplos como filtrado de spam y clasificación de descripciones de productos. |
| [1:05:27](https://www.youtube.com/watch?v=nt63k3bfXS0&t=3927s) | **Representación del email como vector binario** | Se construye un vocabulario de las palabras más frecuentes y cada email se representa como un vector binario que indica si cada palabra aparece. |
| [1:08:42](https://www.youtube.com/watch?v=nt63k3bfXS0&t=4122s) | **Supuesto de independencia condicional en Naive Bayes** | Se explica que, dada la clase, la aparición de cada palabra es independiente de las demás, lo que reduce drásticamente el número de parámetros, aunque el supuesto no sea estrictamente cierto. |
| [1:13:07](https://www.youtube.com/watch?v=nt63k3bfXS0&t=4387s) | **Parámetros y estimación por conteo en Naive Bayes** | Se definen φ_j\|y=1, φ_j\|y=0 y φ_y, y se obtienen sus estimadores de máxima verosimilitud como fracciones de conteo en el conjunto de entrenamiento. |
| [1:17:45](https://www.youtube.com/watch?v=nt63k3bfXS0&t=4665s) | **Ventajas de Naive Bayes y problema de probabilidades cero** | Se destaca que el algoritmo es eficiente y admite actualizaciones incrementales, aunque la regresión logística suele ser mejor, y se anticipa que el problema de probabilidades cero se tratará con Laplace smoothing en la próxima clase. |
