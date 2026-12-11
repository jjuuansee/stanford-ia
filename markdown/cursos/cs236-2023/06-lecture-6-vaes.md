# Lecture 6 - VAEs

**CS236 — Deep Generative Models (2023)** · Clase 6 de 18 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=8cO61e_8oPY)

## Resumen

La clase termina de explicar el variational autoencoder (VAE): muestra por qué la verosimilitud es intratable, deriva el ELBO como cota inferior usando una distribución auxiliar q y conecta el método con EM. Después describe cómo optimizar el ELBO con gradientes, con amortized inference y el reparameterization trick, y cierra mostrando que el VAE es un autoencoder regularizado.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** VAE, ELBO, Inferencia variacional, Divergencia KL, Posterior intratable, Amortized inference, Encoder y decoder, Reparameterization trick, REINFORCE, Estimación Monte Carlo, EM (E-step y M-step), Gradient ascent sobre theta y phi

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8cO61e_8oPY) | **Repaso del VAE como modelo generativo** | Se recuerda la construcción del VAE: un z muestreado de una gaussiana simple que pasa por dos redes para generar p(x\|z) y una mezcla infinita de gaussianas como marginal. |
| [03:16](https://www.youtube.com/watch?v=8cO61e_8oPY&t=196s) | **Costo de la verosimilitud y preguntas sobre el prior** | Se explica que evaluar p(x) requiere integrar sobre z y por eso el entrenamiento es difícil, y se discute si p(z) puede aprenderse y si conviene más profundidad o más dimensiones de z. |
| [07:03](https://www.youtube.com/watch?v=8cO61e_8oPY&t=423s) | **ELBO como cota inferior con inferencia variacional** | Se introduce la distribución auxiliar q para inferir z a partir de x usando la desigualdad de Jensen, y se descompone el ELBO en un término de log-probabilidad completa y otro de entropía de q. |
| [11:20](https://www.youtube.com/watch?v=8cO61e_8oPY&t=680s) | **Derivación del ELBO vía KL y relación con EM** | Se deriva de nuevo el ELBO usando la no negatividad de la KL, se muestra que la cota es exacta cuando q es el posterior y se compara con el E-step de EM. |
| [15:04](https://www.youtube.com/watch?v=8cO61e_8oPY&t=904s) | **Posterior intratable y familia variacional q** | Se explica por qué no se puede calcular p(z\|x) al invertir el decoder, se propone una familia q parametrizada por phi (por ejemplo gaussianas) y se ilustra con una mezcla de dos gaussianas. |
| [29:57](https://www.youtube.com/watch?v=8cO61e_8oPY&t=1797s) | **Optimización conjunta de theta y phi** | Se muestra que se maximiza una familia de cotas indexadas por phi, que la brecha con la verosimilitud es la KL, y que en la práctica se hace una optimización coordinada, parecida a EM pero con gradientes. |
| [39:24](https://www.youtube.com/watch?v=8cO61e_8oPY&t=2364s) | **ELBO sobre todo el dataset y q por dato** | Se suma el ELBO de cada punto del dataset y se ilustra con un ejemplo de imagen con píxeles faltantes por qué el posterior cambia según el x observado. |
| [47:19](https://www.youtube.com/watch?v=8cO61e_8oPY&t=2839s) | **Gradient ascent ingenuo y coordinate ascent** | Se describe un algoritmo simple que optimiza phi por dato y luego theta, se discute su costo y la posibilidad de quedar en óptimos locales, y se señala que es una especie de coordinate ascent. |
| [51:06](https://www.youtube.com/watch?v=8cO61e_8oPY&t=3066s) | **Amortized inference: un encoder en lugar de phi por dato** | Se propone reemplazar los phi individuales por una red neuronal f(x) que predice los parámetros de q, lo que es escalable, a costa de una cota algo peor. |
| [54:19](https://www.youtube.com/watch?v=8cO61e_8oPY&t=3259s) | **Monte Carlo y restricciones sobre la distribución q** | Se aproximan las esperanzas con muestras porque no tienen forma cerrada, y se exige que q sea fácil de muestrear y evaluar, lo que descarta VAEs y GANs como q pero no flujos ni autoregresivos. |
| [1:00:04](https://www.youtube.com/watch?v=8cO61e_8oPY&t=3604s) | **REINFORCE y reparameterization trick para phi** | Se compara el estimador de REINFORCE, tomado de reinforcement learning, con el reparameterization trick para gaussianas, que escribe z como transformación determinística de un ruido fijo y permite derivar a través del muestreo. |
| [1:09:31](https://www.youtube.com/watch?v=8cO61e_8oPY&t=4171s) | **Encoder amortizado y trade-offs del entrenamiento** | Se entrena el decoder y el encoder juntos con gradientes por backprop, se discute el costo de inferencia para datos nuevos y el efecto regularizador del encoder sobre el modelo generativo. |
| [1:16:20](https://www.youtube.com/watch?v=8cO61e_8oPY&t=4580s) | **Entrenamiento conjunto y el VAE como autoencoder** | Se resume que el encoder q(z\|x) y el decoder p(x\|z) se optimizan juntos maximizando el ELBO, que este objetivo es un autoencoder con regularización sobre los latentes y se anticipa la próxima clase. |
