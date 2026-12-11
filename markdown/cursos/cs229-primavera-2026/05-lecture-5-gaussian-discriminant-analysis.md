# Lecture 5: Gaussian Discriminant Analysis

**CS229 — Machine Learning (Primavera 2026)** · Clase 5 de 17 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=zRdE8A4UZes)

## Resumen

Clase de CS229 que introduce los modelos generativos con Gaussian Discriminant Analysis (GDA). Se repasa la Gaussiana en 1D y multidimensional, se derivan los estimadores de maximum likelihood en forma cerrada y se muestra que el decision boundary es lineal cuando la covarianza es compartida. Después se compara con logistic regression, se conecta con la IA generativa moderna y se cierra con Naive Bayes para un spam filter.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** modelos generativos vs discriminativos, regla de Bayes, Gaussiana multivariada, matriz de covarianza, maximum likelihood, GDA, decision boundary lineal, QDA, logistic regression, Naive Bayes, Laplace smoothing, class prior

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zRdE8A4UZes) | **Introducción y plan de la clase** | Se presenta GDA como primer modelo generativo, su relación con GPT y la agenda: Gaussianas, GDA, MLE, decision boundary, logistic regression y Naive Bayes. |
| [03:44](https://www.youtube.com/watch?v=zRdE8A4UZes&t=224s) | **Generativo vs discriminativo: cats y elephants** | Se contrasta modelar P(y\|x) con aprender la distribución de cada clase y su prior, y clasificar con la regla de Bayes usando el ejemplo de gatos y elefantes. |
| [09:44](https://www.youtube.com/watch?v=zRdE8A4UZes&t=584s) | **Gaussiana 1D y multidimensional** | Se repasan media, varianza, la covarianza simétrica y positive definite, y las formas de los contornos (identidad, diagonal, rotada) con sus level sets. |
| [21:34](https://www.youtube.com/watch?v=zRdE8A4UZes&t=1294s) | **Inversa de la covarianza e independencia** | Digresión sobre cómo los ceros en la inversa de la covarianza indican independencia condicional, base de los graphical models. |
| [23:55](https://www.youtube.com/watch?v=zRdE8A4UZes&t=1435s) | **El modelo GDA y sus supuestos** | Se define el modelo con prior Bernoulli, dos medias distintas y covarianza compartida, y se discuten las críticas a esos supuestos y la diferencia de prior entre clases. |
| [32:01](https://www.youtube.com/watch?v=zRdE8A4UZes&t=1921s) | **Parámetros a aprender y rol de la covarianza** | Se enumeran los parámetros (phi, mu0, mu1, sigma), se compara con logistic regression y se explica por qué se necesita la covarianza para tener una verosimilitud. |
| [34:37](https://www.youtube.com/watch?v=zRdE8A4UZes&t=2077s) | **Maximum likelihood de GDA en forma cerrada** | Se escribe la log-likelihood conjunta y se obtienen estimadores cerrados: fracción de clases, promedios por clase y covarianza pooled, sin gradient descent. |
| [41:57](https://www.youtube.com/watch?v=zRdE8A4UZes&t=2517s) | **Derivación de la media por MLE** | Se deriva la log-likelihood respecto de mu y se muestra por qué sigma invertible garantiza que la media sea el promedio. |
| [45:06](https://www.youtube.com/watch?v=zRdE8A4UZes&t=2706s) | **Decision boundary lineal de GDA** | Al compartir sigma se cancelan los términos cuadráticos y la frontera de decisión resulta un hiperplano con offset dado por los log odds. |
| [55:39](https://www.youtube.com/watch?v=zRdE8A4UZes&t=3339s) | **QDA: covarianzas distintas y fronteras cuadráticas** | Si cada clase tiene su propia covarianza, la frontera es cuadrática, y se comenta el comportamiento lejos de los datos. |
| [58:11](https://www.youtube.com/watch?v=zRdE8A4UZes&t=3491s) | **GDA y logistic regression** | El posterior de GDA tiene forma sigmoidea, así que muchos supuestos generativos (exponential family) llevan a logistic regression, que asume menos pero no es equivalente a GDA. |
| [1:04:24](https://www.youtube.com/watch?v=zRdE8A4UZes&t=3864s) | **Por qué importan los generative models hoy** | Se discuten el trade-off de supuestos y robustez, y el rol de los modelos generativos en diffusion, LLMs, GANs y el pre-training seguido de fine-tuning. |
| [1:12:37](https://www.youtube.com/watch?v=zRdE8A4UZes&t=4357s) | **Naive Bayes para spam filter** | Con features binarias de palabras, el supuesto de independencia condicional reduce los parámetros de 2^d a 2d+1 y permite estimadores por conteo. |
| [1:19:59](https://www.youtube.com/watch?v=zRdE8A4UZes&t=4799s) | **Laplace smoothing y resumen** | Se usa Laplace smoothing para evitar probabilidades cero y se resume la clase, con un adelanto de train/test sets y regularization. |
