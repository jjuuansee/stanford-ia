# Lecture 7 - Normalizing Flows

**CS236 — Deep Generative Models (2023)** · Clase 7 de 18 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=m6dKKRsZwBQ)

## Resumen

Clase de Stanford CS236 (2023) sobre modelos generativos. Empieza cerrando la interpretación del VAE como autoencoder estocástico (ELBO, término de reconstrucción vs. KL con el prior) y responde muchas preguntas de la audiencia. Después introduce los normalizing flows: transformaciones invertibles de una distribución simple, con la fórmula de cambio de variables (determinante del Jacobiano) y ejemplos lineales, 1D y no lineales.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** VAE (variational autoencoder), ELBO, KL divergence, Posterior collapse, Prior gaussiano, Normalizing flows, Transformaciones invertibles, Fórmula de cambio de variables, Determinante del Jacobiano, Muestreo por Monte Carlo, Autoencoder estocástico

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=m6dKKRsZwBQ) | **Repaso del objetivo ELBO del VAE** | Se recuerda la cota inferior del likelihood marginal y cómo el encoder q aproxima la posterior, con el término de entropía que reparte la masa de probabilidad. |
| [03:16](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=196s) | **VAE como autoencoder estocástico** | Se descompone el ELBO en término de reconstrucción y KL contra el prior para explicar el nombre 'autoencoder' y cómo se generan muestras desde la distribución a priori. |
| [08:33](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=513s) | **Preguntas sobre el término KL y el prior** | La audiencia pregunta por qué la representación latente se parece a una Gaussiana, por el rol del KL, el posterior collapse y la posibilidad de usar otros priors. |
| [18:01](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=1081s) | **Dudas sobre la pérdida y el muestreo de z** | Se aclara que la cota es el objetivo real y no solo el término de reconstrucción, y que conviene muestrear z de la posterior en lugar de tomar siempre la más probable. |
| [29:13](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=1753s) | **Interpretabilidad de z y datos desbalanceados** | Se discute cómo interpretar las dimensiones latentes, cómo ponderar clases poco frecuentes y el riesgo de entrenar con datos sintéticos. |
| [34:59](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=2099s) | **Motivación de los flow models** | Se presentan los flujos como modelos con variables latentes donde la verosimilitud es tratable, y se compara con autoregresivos y VAEs. |
| [42:34](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=2554s) | **Cambio de variables en 1D** | Se derivan con ejemplos (multiplicar por 4, exponencial) las densidades de variables transformadas, y por qué hay que corregir por la derivada. |
| [55:18](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=3318s) | **Transformaciones lineales en vectores** | Se extiende el cambio de variables a vectores con una matriz A, usando el determinante como cambio de volumen del hipercubo. |
| [1:05:22](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=3922s) | **Transformaciones no lineales y Jacobiano** | Se generaliza la fórmula con el determinante del Jacobiano para redes invertibles y se muestra un ejemplo bidimensional. |
| [1:10:04](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=4204s) | **Preguntas sobre invertibilidad y dimensiones** | Se responde si z y x deben tener la misma dimensión, qué pasa con imágenes discretas y cuándo falla la invertibilidad. |
| [1:17:23](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=4643s) | **Relación con difusión y costo del Jacobiano** | Se comenta que los modelos de difusión pueden verse como flujos de profundidad infinita y se aclara que el flujo no comprime, solo cambia el sistema de coordenadas. |
| [1:22:06](https://www.youtube.com/watch?v=m6dKKRsZwBQ&t=4926s) | **Flujos con variables discretas y cierre** | Se explica por qué las transformaciones invertibles requieren continuidad y que, en discreto, solo quedan permutaciones. |
