# Lecture 8 - Diffusion LLMs

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 8 de 8 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=rkByitBwAQo)

## Resumen

Clase sobre diffusion LLMs, un paradigma de generación de texto alternativo al autoregressive. Se motiva la idea de generar texto de forma holística desde ruido, se comparan la formulación continua y la discreta (masked diffusion, D3PM), se deriva la loss vía ELBO y se cubren entrenamiento, inferencia, failure modes, aceleración y combinación con speculative decoding.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** autoregressive generation, next token prediction, encoder-only, continuous diffusion, discrete diffusion, mask token, forward y reverse process, ELBO, Jensen's inequality, remasking, dLLM-cache, block diffusion, distillation, speculative decoding

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rkByitBwAQo) | **Introducción y disclaimer sobre la matemática** | Se presenta la clase como la primera dedicada a diffusion LLMs y se aconseja abordar las fórmulas desde la intuición y la probabilidad. |
| [02:10](https://www.youtube.com/watch?v=rkByitBwAQo&t=130s) | **Repaso del paradigma autoregressive** | Se repasa cómo los LLMs generan un token a la vez con transformers decoder-only y cross-entropy, y cómo el costo crece con la longitud de la respuesta. |
| [06:03](https://www.youtube.com/watch?v=rkByitBwAQo&t=363s) | **Limitaciones del next token prediction** | Se plantean tres límites: lentitud en respuestas largas, atención solo al pasado e imposibilidad de corregir errores ya generados. |
| [09:17](https://www.youtube.com/watch?v=rkByitBwAQo&t=557s) | **Inspiración desde la generación de imágenes** | Se motiva generar desde ruido con la analogía de la escultura de Michelangelo y se mencionan DDPM, score matching y flow matching. |
| [13:31](https://www.youtube.com/watch?v=rkByitBwAQo&t=811s) | **Diffusion para texto y arquitectura encoder-only** | Con la analogía de escribir un discurso de lo general a lo específico, se plantea denoising iterativo con encoder-only y número de pasos independiente de la longitud. |
| [20:58](https://www.youtube.com/watch?v=rkByitBwAQo&t=1258s) | **Diffusion continua sobre embeddings** | Se adapta el proceso forward/reverse de imágenes a embeddings de tokens y se discuten sus problemas: espacio no significativo, loss L2 y ruido gaussiano. |
| [33:50](https://www.youtube.com/watch?v=rkByitBwAQo&t=2030s) | **Diffusion discreta y matriz de transición** | Se define un forward process directo sobre tokens con distribución categórica, mask token como estado absorbente y probabilidad alpha_t de seguir sin enmascarar. |
| [48:27](https://www.youtube.com/watch?v=rkByitBwAQo&t=2907s) | **Objetivo de máxima verosimilitud y reverse process** | Se plantea aprender el reverse process p theta por maximum likelihood, contrastándolo con la chain rule autoregresiva y con la marginalización intratable sobre trayectorias. |
| [1:00:30](https://www.youtube.com/watch?v=rkByitBwAQo&t=3630s) | **Derivación del ELBO con Jensen** | Se obtiene una cota inferior tratable usando el forward process q y la desigualdad de Jensen sobre el log. |
| [1:09:07](https://www.youtube.com/watch?v=rkByitBwAQo&t=4147s) | **KL divergence y cómputo de los términos** | Se expresa el ELBO como KL entre q y p theta, y se calculan las probabilidades de los tokens enmascarados y no enmascarados en t-1. |
| [1:22:21](https://www.youtube.com/watch?v=rkByitBwAQo&t=4941s) | **Loss final, entrenamiento e inferencia** | Con un noise schedule lineal la loss queda ponderada, y se describe el entrenamiento por enmascarado aleatorio y la inferencia con predicción, remasking y commit iterativos. |
| [1:26:38](https://www.youtube.com/watch?v=rkByitBwAQo&t=5198s) | **Comparación con BERT y failure modes** | Se distingue diffusion de BERT y se muestran inconsistencias al decodificar tokens en paralelo, con remasking y confianza como remedios. |
| [1:33:32](https://www.youtube.com/watch?v=rkByitBwAQo&t=5612s) | **Velocidad de inferencia y caching** | Se analiza cuándo diffusion es más lenta que autoregressive y se proponen cache de prompt (dLLM-cache) y diffusion por bloques. |
| [1:40:25](https://www.youtube.com/watch?v=rkByitBwAQo&t=6025s) | **Reducir pasos con distillation** | Se explica la distillation de un teacher a un student para ajustar varios pasos de denoising en uno, llegando a unos 10 pasos. |
| [1:42:33](https://www.youtube.com/watch?v=rkByitBwAQo&t=6153s) | **Eficiencia de la señal de entrenamiento** | Se compara el teacher forcing autoregresivo con la señal más débil de diffusion, que requiere cerca de 10 veces más cómputo para igual loss. |
| [1:45:11](https://www.youtube.com/watch?v=rkByitBwAQo&t=6311s) | **Combinar ambos con speculative decoding y cierre** | Se propone un dLLM como draft model con verificador autoregressive, y se destacan ventajas en coding y fill in the middle junto con el costo de entrenamiento. |
