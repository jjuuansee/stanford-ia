# Lecture 17 - Discrete Latent Variable Models

**CS236 — Deep Generative Models (2023)** · Clase 17 de 18 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=vBv7Mf1zsg8)

## Resumen

La clase retoma los modelos de difusión: muestra cómo los DDPM se interpretan como VAEs con decoders gaussianos y cómo, en el límite continuo, el proceso se describe con SDEs y ODEs. Luego explica el muestreo rápido (DDIM, solvers, distillation), los latent diffusion models y cómo condicionar la generación con scores, clasificadores y classifier-free guidance.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** DDPM (denoising diffusion probabilistic models), Score matching y denoising score matching, ELBO, SDE y ODE en modelos de difusión, Flujos normalizantes continuos (neural ODE), DDIM y muestreo acelerado, Distillation (progressive distillation, consistency models), Latent diffusion models, Guía por clasificador y classifier-free guidance, Langevin dynamics, Probabilidad exacta vía change of variables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vBv7Mf1zsg8) | **Repaso de diffusion y score-based models** | Se retoma la clase anterior y se recuerda la conexión entre score-based models y DDPM. |
| [01:14](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=74s) | **DDPM como VAE con denoisers gaussianos** | Se interpreta el proceso de agregar ruido como encoder y el de quitarlo como decoder, y se muestra que el ELBO equivale a denoising score matching. |
| [06:06](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=366s) | **Versión continua: procesos estocásticos y SDE** | Se pasa de infinitos niveles de ruido a un proceso continuo descrito por una SDE, con drift y ruido infinitesimal. |
| [13:39](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=819s) | **Revertir el tiempo y condicionar con el score** | Se muestra que la SDE inversa usa el score como drift y cómo cambiarlo con Bayes para generar muestras condicionales. |
| [18:56](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=1136s) | **Discretización y relación entre DDPM y Langevin** | Se discretiza el tiempo, se compara con Langevin dynamics y se explican los errores de discretización y la no tightness del ELBO. |
| [28:31](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=1711s) | **De SDE a ODE: modelo de flujo determinista** | Se define un proceso determinista con las mismas marginales, convirtiendo el VAE en un flujo normalizante continuo (neural ODE). |
| [37:37](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=2257s) | **Verosimilitud exacta y solvers de ODE** | Se calcula la likelihood con la fórmula de cambio de variables y se destaca el uso de solvers numéricos clásicos. |
| [43:53](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=2633s) | **Muestreo rápido: DDIM, solvers y paralelismo** | Se comparan SDE y ODE para muestrear, se usa DDIM con menos pasos y se propone paralelizar en el tiempo con varias GPUs. |
| [52:25](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=3145s) | **Distillation y consistency models** | Se reduce progresivamente la cantidad de pasos de muestreo con progressive distillation y se menciona consistency models. |
| [56:10](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=3370s) | **Latent diffusion models y Stable Diffusion** | Se explica entrenar la difusión sobre el espacio latente de un autoencoder preentrenado, lo que habilita datos discretos como texto. |
| [1:01:26](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=3686s) | **Condicionamiento con texto y etiquetas** | Se modela el score condicional p(x\|y) y se incorpora el texto mediante un modelo de lenguaje y cross-attention. |
| [1:05:05](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=3905s) | **Generación controlada con clasificadores y Bayes** | Se combina el prior con un clasificador usando Bayes a nivel de scores para generar, por ejemplo, solo perros. |
| [1:12:04](https://www.youtube.com/watch?v=vBv7Mf1zsg8&t=4324s) | **Classifier-free guidance** | Se explica cómo obtener el gradiente del clasificador como diferencia entre un modelo condicional y uno no condicional. |
