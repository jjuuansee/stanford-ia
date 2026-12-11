# Lecture 11: Diffusion Models

**CS229 — Machine Learning (Primavera 2026)** · Clase 11 de 17 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=dqUMCzWjZSI)

## Resumen

Clase introductoria sobre diffusion models, modelos generativos para imágenes (y videos, robótica) que generan datos denoising paso a paso a partir de ruido. Se define el forward process que agrega ruido gaussiano, se parametriza el reverse process con una gaussiana cuya media es una red neuronal, y se deriva la función de pérdida a partir del ELBO usando la chain rule del KL.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** diffusion model, forward process (noising), reverse process (denoising), cadena de Markov, alpha bar, ruido gaussiano, Brownian motion, ELBO, chain rule del KL, KL entre gaussianas, mu theta, variational autoencoder

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dqUMCzWjZSI) | **Introducción a los diffusion models** | Se presentan como modelos generativos dominantes para imágenes, video, acciones en robótica y también lenguaje, frente a GANs y VAEs. |
| [02:41](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=161s) | **Objetivo y idea general de generación** | Se plantea aprender p theta para generar desde p data, partiendo de ruido xT y denoising paso a paso hasta x0 con una cadena de Markov. |
| [05:52](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=352s) | **Forward process: agregar ruido gaussiano** | Se define el proceso de noising x_t = sqrt(1-beta_t) x_{t-1} + sqrt(beta_t) epsilon_t con beta pequeño. |
| [10:46](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=646s) | **Covarianza y preservación de escala** | Se muestra que los coeficientes elegidos mantienen la covarianza si los datos están normalizados, interpolando hacia la identidad. |
| [14:03](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=843s) | **Fórmula cerrada con alpha bar** | Al desenrollar el proceso se obtiene x_t = sqrt(alpha_bar_t) x0 + sqrt(1-alpha_bar_t) epsilon, que converge a una gaussiana estándar. |
| [18:44](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=1124s) | **Correcciones de notación y dudas** | Se corrige la falta de raíces cuadradas, se aclara que los epsilon hat no son independientes y se deriva la constante kappa. |
| [27:53](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=1673s) | **Forward fijo y parametrización del reverse** | El forward no se aprende (a diferencia de los VAE); el reverse se parametriza como una gaussiana con media mu theta(xt, t) y varianza sigma_t^2. |
| [32:10](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=1930s) | **Por qué muchos pasos pequeños** | Se discute por qué no ir en un solo paso: denoising gradual es más fácil de aprender, con T de miles de pasos. |
| [35:53](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=2153s) | **Por qué el reverse es gaussiano** | Se justifica con intuición de Brownian motion y la ley de grandes números, y se menciona el resultado de Anderson 1985 para el proceso continuo. |
| [51:13](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=3073s) | **Aclaración de notación en ML** | Se discute la ambigüedad entre variable aleatoria y valor, y entre densidad y distribución al escribir p theta. |
| [54:49](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=3289s) | **Entrenamiento: ELBO para difusión** | Se aplica el ELBO tomando x1..xT como variables latentes y q(x1:T\|x0) como posterior, con la pérdida de reconstrucción menos el KL. |
| [1:07:31](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=4051s) | **Chain rule del KL** | Se descompone el KL entre trayectorias en una suma de KLs de un paso, condicionados a x0, donde el reverse verdadero es computable. |
| [1:14:13](https://www.youtube.com/watch?v=dqUMCzWjZSI&t=4453s) | **Posterior condicionado y pérdida final** | q(x_{t-1}\|x_t,x0) es gaussiana con media mu tilde, y el KL entre gaussianas de igual varianza se reduce a un error cuadrático entre mu theta y mu tilde. |
