# Exponential family, Generalized Linear Models · Lecture 4

**CS229 — Machine Learning (Primavera 2022)** · Clase 4 de 19 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=goDDnBbJQ4g)

## Resumen

La clase presenta la familia exponencial, una forma canónica de distribuciones de probabilidad que permite hacer inferencia y aprendizaje de manera uniforme. Luego muestra cómo esa forma da lugar a los modelos lineales generalizados (GLM), incluida la regresión logística y la clasificación multiclase con softmax. El profesor cierra con la cross-entropy y con una discusión sobre features y el valor de los modelos lineales.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** familia exponencial, parámetros naturales, estadísticos suficientes (T(y)), log partition function, Bernoulli y Gaussian en forma exponencial, modelos lineales generalizados (GLM), función canónica de respuesta, one-hot encoding, softmax, cross-entropy y logits, label smoothing, concavidad de la log-verosimilitud

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=goDDnBbJQ4g) | **Contexto del curso y por qué importa la familia exponencial** | Se ubica la clase dentro del curso de supervised learning, se anticipa el bloque de unsupervised y se aclara que el formalismo es histórico y útil pero no el estado del arte. |
| [05:20](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=320s) | **Definición: forma canónica y sus componentes** | Se define p(y; η) = b(y) exp(η·T(y) − a(η)) y se explican los parámetros naturales, los estadísticos suficientes, la base measure y la log partition function. |
| [13:43](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=823s) | **Bernoulli como familia exponencial** | Se reescribe la distribución de Bernoulli en la forma canónica, se propone η = log(φ/(1−φ)) y se verifica que a(η) = log(1 + e^η). |
| [20:14](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=1214s) | **Qué se gana al llevar una distribución a esa forma** | Se explica que, una vez en forma exponencial, la inferencia y el aprendizaje se vuelven procedimientos mecánicos, y que no se debe usar la transformación de forma abusiva porque implica perder información. |
| [23:49](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=1429s) | **Gaussian con varianza fija como ejemplo** | Se escribe la Gaussian con σ² = 1 en forma exponencial, con η = μ, T(y) = y y a(η) = η²/2, y se muestra que la derivada de a da la media. |
| [28:28](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=1708s) | **Media, varianza y concavidad de la log-verosimilitud** | Se enuncian las propiedades E[y\|η] = ∂a/∂η y Var = ∂²a/∂η², y se concluye que el MLE en las coordenadas naturales es un problema cóncavo. |
| [35:27](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=2127s) | **Supuestos de los modelos lineales generalizados** | Se plantean tres supuestos: y \| x sigue una familia exponencial, la η es lineal en x, y la predicción es E[y\|x]; también se mapea el tipo de dato a la distribución (binario, real, conteo). |
| [42:56](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=2576s) | **Regresión logística vista como GLM** | Se traduce la regresión logística a la terminología de GLM (parámetro del modelo, parámetro natural, parámetro canónico, respuesta canónica) y se muestra que la Gaussian también encaja en el mismo esquema. |
| [47:14](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=2834s) | **Poder de lo lineal, features y el caso Gaussiano** | Se discute por qué los modelos lineales siguen siendo potentes si se eligen buenas features, se compara con kernels y se argumenta que, con muchos datos, los modelos simples funcionan muy bien. |
| [51:53](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=3113s) | **Multiclase: one-hot y scores lineales con softmax** | Se presenta la clasificación multiclase con vectores one-hot, un score lineal por clase, la normalización por exponencial y la intuición de one-vs-all. |
| [1:02:26](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=3746s) | **Entrenamiento con cross-entropy, logits y label smoothing** | Se deriva la pérdida de cross-entropy como −log p̂(y_i), se define el término logit, se explica el signo negativo y se conecta con la regresión logística binaria; también se menciona el label smoothing. |
| [1:11:56](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=4316s) | **Features, PCA y errores sistemáticos del modelo** | Se responde sobre dimensiones altas, la utilidad de PCA para centrar y normalizar datos, el paso a features crudas en redes neuronales y por qué los modelos fallan cuando las features son malas o correlacionan con el fondo. |
| [1:16:03](https://www.youtube.com/watch?v=goDDnBbJQ4g&t=4563s) | **Recap y cierre de la clase** | Se resumen la familia exponencial, los GLM y la multiclase, y se anticipa que las próximas clases verán kernels, SVM, redes neuronales y luego unsupervised learning. |
