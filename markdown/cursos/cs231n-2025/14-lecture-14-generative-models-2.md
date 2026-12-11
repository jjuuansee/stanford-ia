# Lecture 14: Generative Models 2

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 14 de 18 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=Edr4uZFh4EE)

## Resumen

Segunda clase sobre modelos generativos: arranca con las GANs (generador vs. discriminador, juego minimax y por qué son difíciles de entrenar) y pasa a los modelos de difusión, en particular rectified flow. Cubre classifier-free guidance, latent diffusion, diffusion transformers, text-to-image y text-to-video, distillation y los formalismos matemáticos de difusión, cerrando con cómo todos los modelos se combinan en el pipeline moderno.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** GAN, generador y discriminador, juego minimax, mode collapse, diffusion models, rectified flow, classifier-free guidance, latent diffusion, diffusion transformer (DiT), text-to-video, distillation, score function

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Edr4uZFh4EE) | **Repaso y modelos de densidad implícita** | Se repasan modelos generativos vs. discriminativos, la taxonomía de modelos generativos, autoregressive models y VAEs, y se introduce la rama de modelos de densidad implícita. |
| [03:09](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=189s) | **Idea de las GANs: generador y discriminador** | Se plantea el generador que transforma ruido z en datos y el discriminador que clasifica real vs. fake, entrenados en competencia con gradientes que fluyen al generador. |
| [08:57](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=537s) | **Objetivo minimax y entrenamiento de GANs** | Se explica el objetivo minimax término a término, el entrenamiento alternado de ascenso y descenso de gradiente, y por qué el valor de V no funciona como loss interpretable. |
| [15:52](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=952s) | **Dinámica de entrenamiento y trucos prácticos** | Se discuten los gradientes planos al inicio del entrenamiento, el truco del loss no saturante, la no estacionariedad del problema y preguntas sobre generalización y local minima. |
| [22:04](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=1324s) | **Óptimo teórico, DC-GAN y StyleGAN** | Se presenta el discriminador óptimo y la garantía de que PG = pdata en el óptimo, sus caveats, y las arquitecturas DC-GAN y StyleGAN con interpolación suave en el espacio latente. |
| [26:49](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=1609s) | **Pros, contras y preguntas sobre GANs** | Se resumen ventajas (muestras nítidas, inferencia rápida) y problemas (inestabilidad, mode collapse, sin mapeo de x a z) en comparación con los VAEs. |
| [31:00](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=1860s) | **Intuición de los modelos de difusión** | Se introduce la idea de corromper datos con niveles de ruido t y entrenar una red para quitar ruido de a poco, generando muestras iterativamente desde ruido puro. |
| [35:39](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=2139s) | **Rectified flow: entrenamiento y sampling** | Se explica la interpolación lineal entre dato y ruido, la predicción del vector velocidad v con loss MSE, el loop de entrenamiento simple y el sampling iterativo con pasos a lo largo de v. |
| [43:28](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=2608s) | **Generación condicional y classifier-free guidance** | Se ve cómo condicionar rectified flow con y, y cómo CFG combina velocidades condicional e incondicional con un peso w a costa de duplicar el costo de sampling. |
| [49:47](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=2987s) | **Distribución de t y noise schedules** | Se explica por qué los niveles de ruido intermedios son más difíciles y se presentan logit-normal sampling y noise schedules desplazados para alta resolución. |
| [52:21](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3141s) | **Latent diffusion: VAE, GAN y difusión juntos** | Se describe el pipeline en dos etapas con un autoencoder (VAE más discriminador GAN) y difusión entrenada sobre el espacio latente. |
| [55:30](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3330s) | **Diffusion Transformers y condicionamiento** | Se presentan los DiTs y los mecanismos para inyectar timestep y texto: scale/shift, cross-attention y joint attention. |
| [57:04](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3424s) | **Text-to-image y text-to-video** | Se muestra el pipeline con text encoder congelado, ejemplo de FLUX, la extensión a video con latentes temporales y el costo de secuencias de decenas de miles de tokens. |
| [1:00:44](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3644s) | **Modelos de video: Sora y Veo 3** | Se repasa la ola reciente de modelos de video, desde Sora hasta el anuncio de Veo 3 con audio generado. |
| [1:02:25](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3745s) | **Distillation para acelerar el sampling** | Se menciona que el sampling iterativo es lento y que las técnicas de distillation reducen los pasos, incluso hasta uno, a costa de calidad. |
| [1:03:59](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=3839s) | **Formalismos matemáticos de la difusión** | Se resumen variantes de parametrización (variance preserving/exploding, targets) y las tres interpretaciones: variable latente, score function y ecuaciones diferenciales estocásticas. |
| [1:10:43](https://www.youtube.com/watch?v=Edr4uZFh4EE&t=4243s) | **Cierre y pipeline moderno combinado** | Se recomienda el blog de Sander Dieleman, se menciona el recipe autoregresivo con discrete VAE y se resume cómo GANs, VAEs y difusión convergen en latent diffusion. |
