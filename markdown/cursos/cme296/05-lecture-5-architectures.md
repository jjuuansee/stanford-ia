# Lecture 5 - Architectures

**CME296 — Diffusion & Large Vision Models** · Clase 5 de 8 · 1 h 46 min · [Ver en YouTube](https://www.youtube.com/watch?v=HpFdSlMeXzQ)

## Resumen

Clase de Stanford CME296 sobre las arquitecturas detrás de los modelos de generación de imágenes. Se recorre la evolución desde la U-Net convolucional hasta el Diffusion Transformer (DiT) y sus variantes multimodales (MM-DiT), cómo se inyectan el timestep y la condición (adaptive layer norm), y finalmente cómo se representan las posiciones (embeddings sinusoidales, RoPE y sus versiones 2D).

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** U-Net, convolución y receptive field, skip connections, sinusoidal timestep embedding, Diffusion Transformer (DiT), adaptive layer norm (adaLN), patchify, cross-attention vs joint attention, MM-DiT single/double stream, position embeddings, RoPE, axial vs mixed RoPE

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HpFdSlMeXzQ) | **Recap de las clases 1 a 4** | Se repasan las losses de DDPM, score matching y flow matching, la representación en latent space con VAE y el classifier free guidance. |
| [05:27](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=327s) | **Qué debe cumplir el modelo de generación** | Se definen inputs (xt, t, condición) y output (velocidad), y la lista de deseos: estructura global, detalles locales, condicionamiento y escalabilidad. |
| [09:38](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=578s) | **Convoluciones, receptive field y down-sampling** | Se motiva la convolución como inductive bias, se explica el receptive field y la necesidad de pooling y transpose convolution. |
| [19:16](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=1156s) | **Arquitectura U-Net y skip connections** | Se detalla el encoder de down-sampling, el decoder de up-sampling y las conexiones que copian detalles locales, con preguntas de la audiencia. |
| [27:16](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=1636s) | **Representar y inyectar timestep y condición** | El timestep se codifica con funciones sinusoidales a distintas frecuencias, la condición con embeddings, y se mencionan métodos de inyección y la línea de tiempo de la U-Net. |
| [34:47](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=2087s) | **Limitaciones de la U-Net y self-attention** | Se motiva el paso a transformers: la U-Net no captura bien interacciones entre patches lejanos, y se repasa queries, keys y values. |
| [40:39](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=2439s) | **Del ViT al Diffusion Transformer** | Se toma solo el encoder del transformer, se divide el latent en patches y se discute el trade-off entre tamaño de patch y longitud de secuencia. |
| [44:00](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=2640s) | **Métodos de condicionamiento en DiT y adaLN** | Se comparan adaptive layer norm, cross-attention y concatenación, y se muestra con FID que adaLN rinde mejor. |
| [47:47](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=2867s) | **Intuición y fórmula de adaptive layer norm** | Con el ejemplo del osito marrón se explica cómo scale (gamma), shift (beta) y gate (alpha) modulan las dimensiones según condición y nivel de ruido, y qué es adaLN-Zero. |
| [58:38](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=3518s) | **Escalado de DiT: parámetros y FLOPs** | Se cierra el bloque DiT y se ve que escalar a la vez el tamaño del transformer y la granularidad de los patches da los mejores resultados. |
| [1:02:23](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=3743s) | **Ejemplo end-to-end de generación con DiT** | Recorrido completo desde z0 en el latent space, patchify, embeddings, bloque DiT, velocidad predicha, pasos de Euler y decodificación con el VAE. |
| [1:12:37](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=4357s) | **Limitaciones de adaLN para el texto** | Modular todos los tokens igual no permite tratar distinto regiones de la imagen, lo que motiva cross-attention y joint attention. |
| [1:16:22](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=4582s) | **Cross-attention vs joint attention y MM-DiT** | Con la analogía del pintor y el poeta se explican ambos enfoques y se presenta MM-DiT, con variantes single stream, double stream e híbridas y ejemplos de modelos actuales. |
| [1:25:37](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=5137s) | **Position embeddings sinusoidales absolutos** | Se analiza la fórmula del transformer original, sus frecuencias altas y bajas, la interpretación del dot product y sus limitaciones. |
| [1:38:40](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=5920s) | **RoPE y su extensión a 2D** | Se rotan queries y keys según posición, y se comparan axial RoPE y mixed RoPE para imágenes. |
| [1:43:00](https://www.youtube.com/watch?v=HpFdSlMeXzQ&t=6180s) | **Posiciones con distintas resoluciones y texto** | Se ven coordenadas centradas para resoluciones variables y la posición diagonal para tokens de texto en MM-DiT, además de un cierre sobre el problema abierto. |
