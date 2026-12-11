# Feature / Model selection, ML Advice · Lecture 11

**CS229 — Machine Learning (Primavera 2022)** · Clase 11 de 19 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=NirZnqwYfYU)

## Resumen

Segunda mitad de la clase de CS229 sobre cómo controlar la complejidad de un modelo. Cubre regularización (L2, L0, L1 y LASSO), el efecto de regularización implícita del optimizador en modelos sobrepar­ametrizados y cómo usar train, validation y test para elegir hiperparámetros. Cierra con una introducción aplicada al diseño de sistemas de ML: datos, leakage, especificación de la tarea y distribution shift.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** underfitting y overfitting, medidas de complejidad del modelo, regularización L2 (weight decay), regularization stress (lambda), norma L0 y sparsity, surrogate L1 y LASSO, regularización implícita, gradient descent con inicialización en cero, minimum norm solution, train, validation y test set, hiperparámetros, data leakage, distribution shift

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NirZnqwYfYU) | **Repaso de underfitting y overfitting** | Se recuerdan las causas de overfitting y underfitting y por qué el objetivo es generalizar a ejemplos no vistos. |
| [02:40](https://www.youtube.com/watch?v=NirZnqwYfYU&t=160s) | **Medidas de complejidad del modelo** | Se discuten distintas formas de medir complejidad: cantidad de parámetros, normas, suavidad y invariancias, sin una definición universal. |
| [06:18](https://www.youtube.com/watch?v=NirZnqwYfYU&t=378s) | **Plan de la clase y definición de regularización** | Se presenta el temario y se define regularización como un término extra en la training loss, con su lambda y su regularizador R(theta). |
| [08:36](https://www.youtube.com/watch?v=NirZnqwYfYU&t=516s) | **Regularización L2 y el rol de lambda** | Se explica la regularización L2, también llamada weight decay, y cómo lambda controla el trade-off entre ajustar los datos y tener norma baja. |
| [12:19](https://www.youtube.com/watch?v=NirZnqwYfYU&t=739s) | **Sparsity con norma L0 y surrogate L1** | Se introduce la norma L0 como medida de sparsity y feature selection, por qué no es diferenciable y por qué se usa la L1 como sustituto. |
| [18:52](https://www.youtube.com/watch?v=NirZnqwYfYU&t=1132s) | **Priors sobre el modelo, L1 vs L2 y LASSO** | Se interpreta la regularización como una forma de imponer priors y estructura, y se decide cuándo usar L1 o L2 en modelos lineales, con LASSO como ejemplo. |
| [23:19](https://www.youtube.com/watch?v=NirZnqwYfYU&t=1399s) | **Regularización en deep learning y preguntas** | Se señala que en deep learning casi siempre se usa L2 con lambda chica, y se mencionan otras técnicas como data augmentation y regularizar la Lipschitzness. |
| [27:33](https://www.youtube.com/watch?v=NirZnqwYfYU&t=1653s) | **Regularización implícita del optimizador** | Se explica por qué las redes sobreparametrizadas generalizan sin regularización explícita, mostrando que el optimizador elige entre soluciones de training loss cero. |
| [37:27](https://www.youtube.com/watch?v=NirZnqwYfYU&t=2247s) | **Ejemplo lineal: gradient descent y minimum norm** | Con n menor que d, gradient descent desde cero converge a la solución de mínima norma L2, un resultado que aparece como tarea del homework. |
| [52:31](https://www.youtube.com/watch?v=NirZnqwYfYU&t=3151s) | **Validation set e hiperparámetros** | Se explica por qué el test set solo debe usarse una vez y cómo un validation set permite iterar sobre hiperparámetros, con la analogía de Kaggle. |
| [1:00:28](https://www.youtube.com/watch?v=NirZnqwYfYU&t=3628s) | **Confiabilidad del validation set en la práctica** | Se analiza qué tan bien predice el validation set al test set, con referencia a un estudio de competencias de Kaggle y a la práctica en papers como ImageNet. |
| [1:04:44](https://www.youtube.com/watch?v=NirZnqwYfYU&t=3884s) | **Cómo partir los datos: random y cross validation** | Se explica la partición aleatoria típica de train y validation y se menciona cross validation para datasets chicos. |
| [1:06:34](https://www.youtube.com/watch?v=NirZnqwYfYU&t=3994s) | **Introducción a ML advice y pasos de un proyecto** | Se presentan las diapositivas de ML advice para el contexto industrial, se discute si hace falta ML y se enumeran los siete pasos de un sistema usando el ejemplo del detector de spam. |
| [1:11:56](https://www.youtube.com/watch?v=NirZnqwYfYU&t=4316s) | **Adquisición y revisión de datos** | Se remarca que hay que buscar datos parecidos a los de producción, mirarlos con herramientas propias y usar el conocimiento de dominio para detectar errores. |
| [1:16:12](https://www.youtube.com/watch?v=NirZnqwYfYU&t=4572s) | **Splits, leakage y split temporal** | Se advierte sobre leakage por datos repetidos y se propone partir por tiempo en vez de al azar cuando el objetivo es predecir el futuro, como en el caso del precio de acciones. |
| [1:21:25](https://www.youtube.com/watch?v=NirZnqwYfYU&t=4885s) | **Especificación de la tarea y acuerdo entre anotadores** | Se exige definir con precisión qué es spam y se usa el inter-annotator agreement para medir si la definición es clara y hasta dónde tiene sentido apuntar. |
| [1:25:37](https://www.youtube.com/watch?v=NirZnqwYfYU&t=5137s) | **Modelo simple, baselines y medición continua** | Se recomienda empezar con el modelo más simple, usar los modelos para entender los datos y medir el sistema para no repetir errores. |
| [1:27:12](https://www.youtube.com/watch?v=NirZnqwYfYU&t=5232s) | **Distribution shift y cierre de la clase** | Se presenta el distribution shift entre entrenamiento y despliegue, con ejemplos como autos autónomos, como uno de los mayores desafíos actuales, y se cierra la clase. |
