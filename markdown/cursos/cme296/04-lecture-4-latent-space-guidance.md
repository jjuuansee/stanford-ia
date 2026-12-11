# Lecture 4 - Latent Space & Guidance

**CME296 — Diffusion & Large Vision Models** · Clase 4 de 8 · 1 h 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=WUUq6TVAu8U)

## Resumen

Clase 4 del curso CME296 sobre cómo condicionar y guiar la generación de imágenes con difusión. Cubre el espacio latente (autoencoders y VAE, con losses perceptual y adversarial), la representación de condiciones de texto e imagen (transformers, ViT, CLIP) y el guidance (classifier guidance y classifier-free guidance).

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** espacio latente, autoencoder, VAE, KL divergence, perceptual loss (LPIPS), adversarial loss, latent diffusion, tokenización y attention, Vision Transformer (ViT), CLIP y contrastive learning, classifier guidance, classifier-free guidance

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WUUq6TVAu8U) | **Intro y repaso de las clases 1 a 3** | Se recapitulan DDPM, score matching y flow matching, y se plantea que hoy se trata la generación condicionada. |
| [06:30](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=390s) | **Por qué no trabajar en el espacio de píxeles** | Se muestran los problemas de la alta dimensionalidad, la redundancia y la falta de significado, y se arma la wish list para un mejor espacio. |
| [12:31](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=751s) | **Similitud semántica vs. perceptual** | Se definen ambos términos de similitud entre imágenes, que se usan en el resto de la clase. |
| [14:41](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=881s) | **Autoencoder y espacio latente** | Se presenta el autoencoder con encoder, bottleneck y decoder, y se explica por qué no estructura bien el espacio latente. |
| [23:21](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=1401s) | **Variational autoencoder: arquitectura** | El encoder predice media y desvío de una distribución, el decoder reconstruye y se introduce la prior normal, con preguntas de la audiencia. |
| [31:48](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=1908s) | **Derivación de la loss del VAE (ELBO)** | Se deriva una cota inferior de la log-likelihood con la desigualdad de Jensen, que da un término de reconstrucción y una KL divergence. |
| [46:29](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=2789s) | **Blurriness y perceptual loss** | Se explica por qué el VAE produce imágenes borrosas y cómo la perceptual loss (LPIPS) compara feature maps en lugar de píxeles. |
| [54:27](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=3267s) | **Adversarial loss con discriminador** | Se agrega un discriminador estilo GAN que penaliza al decoder por generar imágenes que parecen falsas. |
| [57:06](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=3426s) | **Difusión en el espacio latente y roles del VAE** | Se detalla el entrenamiento e inferencia de flow matching en el latente y los roles distintos del encoder (semántica) y el decoder (detalles). |
| [1:06:02](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=3962s) | **Representar texto: tokenización y transformers** | Se repasa la tokenización y la arquitectura transformer con attention para obtener embeddings de texto. |
| [1:12:28](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=4348s) | **Representar imágenes: Vision Transformer** | Se aplica la idea del transformer a patches de imagen con ViT y el token CLS, y se menciona DINO. |
| [1:18:28](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=4708s) | **CLIP: espacio compartido texto-imagen** | Se explica el entrenamiento contrastivo con in-batch negatives, la loss simétrica de cross entropy y la variante con sigmoid loss. |
| [1:27:34](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=5254s) | **Classifier guidance** | Se usa Bayes y una expansión de Taylor para guiar la generación con un classifier sobre imágenes ruidosas y un factor w, con sus desventajas. |
| [1:34:35](https://www.youtube.com/watch?v=WUUq6TVAu8U&t=5675s) | **Classifier-free guidance** | Se define un classifier implícito a partir de los modelos condicionado e incondicionado, el entrenamiento con probabilidad de descartar la condición y el rol de w. |
