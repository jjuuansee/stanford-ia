# Lecture 11

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 11 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=iL1c1KmYPM0)

## Resumen

La clase introduce los modelos de variables latentes y cómo entrenarlos con inferencia variacional, con foco en el ELBO, la KL divergence y el reparameterization trick. También explica la amortized variational inference mediante una red de inferencia, que sirve de base para el meta-learning bayesiano que se verá la clase siguiente. Cierra con la derivación de los VAE como autoencoders regularizados.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Modelos de variables latentes, Inferencia variacional, ELBO (evidence lower bound), Desigualdad de Jensen, KL divergence, Entropía, Amortized variational inference, Red de inferencia (encoder), Reparameterization trick, Máxima verosimilitud, Mixture density networks, VAE (variational autoencoder)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iL1c1KmYPM0) | **Motivación bayesiana y plan de la clase** | Se presenta la clase como base para el meta-learning bayesiano, con el plan de modelos de variables latentes, VI y amortized VI, y la relación con la homework 4. |
| [02:08](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=128s) | **Modelos probabilísticos y máxima verosimilitud** | Se define modelar distribuciones p(x) y condicionales p(y\|x), y se muestra que la máxima verosimilitud equivale a cross-entropy y MSE. |
| [05:16](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=316s) | **Por qué modelar distribuciones complejas** | Se motivan distribuciones más ricas con ejemplos de generación de video, incertidumbre multimodal sobre etiquetas e incertidumbre sobre funciones en few-shot, con aplicaciones en active learning y meta-RL. |
| [09:23](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=563s) | **Ejemplos: Gaussian mixture y mixture density networks** | Se presentan los mixture models y las mixture density networks como primeros ejemplos de modelos con variables latentes. |
| [12:32](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=752s) | **Forma general de un modelo de variable latente** | Se explica cómo componer una distribución prior simple sobre z con una red neuronal que produce una Gaussiana condicional, y se discute la expresividad del modelo. |
| [17:44](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=1064s) | **Muestreo y evaluación de likelihood** | Se responde cómo muestrear desde el modelo y por qué evaluar p(x) exige una integral intratable sobre z, con preguntas de la clase. |
| [22:10](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=1330s) | **Intractabilidad del entrenamiento y familias de modelos** | Se muestra que la integral vuelve costoso el entrenamiento y se repasan GAN, VAE, flujos y difusión como variantes de LVM, frente a los modelos autorregresivos. |
| [28:06](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=1686s) | **Cota inferior del likelihood con Jensen** | Se introduce el posterior aproximado q_i(z) y, aplicando la desigualdad de Jensen, se deriva el ELBO como cota inferior del log-likelihood. |
| [37:52](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=2272s) | **Intuición de entropía y KL divergence** | Se interpreta la entropía como aleatoriedad y la KL divergence como medida de diferencia entre distribuciones, y se explica qué hace cada término del ELBO. |
| [44:17](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=2657s) | **Cuándo la cota es ajustada** | Se demuestra que el ELBO iguala al log-likelihood cuando q coincide con el posterior, y que optimizar la cota también reduce la KL, con preguntas sobre la igualdad. |
| [51:19](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=3079s) | **Algoritmo de optimización de theta y q** | Se describe el paso a paso para estimar el gradiente respecto de theta, muestrear z desde q_i y actualizar mu_i y sigma_i, con la discusión sobre cuántos parámetros implica un q por ejemplo. |
| [59:36](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=3576s) | **Amortized VI con red de inferencia** | Se reemplaza un q_i por ejemplo por una red de inferencia q_phi(z\|x) que comparte parámetros, y se discuten las pérdidas de expresividad al amortizar. |
| [1:03:13](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=3793s) | **Reparameterization trick y alternativas para latentes discretas** | Se explica cómo reescribir el muestreo como mu + epsilon*sigma para derivar a través de phi, y se mencionan estimadores para variables discretas como straight-through y REINFORCE. |
| [1:11:52](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=4312s) | **ELBO como reconstrucción menos KL** | Se reescribe el ELBO como error de reconstrucción más un término de regularización KL, interpretado como un autoencoder con encoder q y decoder p. |
| [1:17:16](https://www.youtube.com/watch?v=iL1c1KmYPM0&t=4636s) | **Muestreo en VAE, modelos condicionales y cierre** | Se resume cómo muestrear desde un VAE y cómo condicionar en una etiqueta, y se cierra la clase con un repaso y el recordatorio de la homework 3. |
