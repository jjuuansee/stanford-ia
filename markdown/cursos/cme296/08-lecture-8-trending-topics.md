# Lecture 8 - Trending Topics

**CME296 — Diffusion & Large Vision Models** · Clase 8 de 8 · 1 h 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=oyLUvz9nR6E)

## Resumen

Última clase del curso: primero se hace un repaso integrador de todo lo visto (diffusion, score matching, flow matching, latent space, arquitecturas, entrenamiento y evaluación) y se comparan con los modelos state-of-the-art actuales. Después se exploran campos adyacentes (video, edición de imágenes, diffusion para LLMs) y se cierra con costos, desafíos, y recomendaciones para seguir aprendiendo.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** flow matching, rectified flow, VAE y latent space, classifier-free guidance, diffusion transformer (DiT/MMDiT), Elo score y FID, causal 3D VAE, space-time patches, diffusion para LLMs (masked tokens), block diffusion, model collapse, watermarking (SynthID, C2PA)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=oyLUvz9nR6E) | **Introducción y plan de la clase** | Se presenta la estructura de la última clase: repaso del curso y luego campos adyacentes. |
| [01:10](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=70s) | **Repaso: diffusion y ELBO (lecture 1)** | Se recuerda el proceso forward que corrompe imágenes con ruido Gaussiano y la loss L2 para predecir el ruido derivada del ELBO. |
| [05:17](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=317s) | **Repaso: score matching y SDEs (lecture 2)** | Se repasa el score como brújula hacia la distribución de datos, el denoising score matching y la formulación continua con SDEs (VP y VE). |
| [12:28](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=748s) | **Repaso: flow matching y rectified flow (lecture 3)** | Se resume el campo de velocidades, la ecuación de continuidad y la conditional flow matching loss, y por qué hoy se usa flow matching por defecto. |
| [18:56](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=1136s) | **Repaso: latent space, VAE y guidance (lecture 4)** | Se recuerda por qué comprimir imágenes con autoencoders y VAE, los encoders (ViT, CLIP) y classifier-free guidance. |
| [25:11](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=1511s) | **Repaso: arquitecturas U-Net, DiT y MMDiT (lecture 5)** | Se comparan U-Net y diffusion transformer, con adaptive layer norm y joint attention en MMDiT. |
| [29:55](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=1795s) | **Repaso: entrenamiento, tuning y distillation (lecture 6)** | Se cubren el muestreo logit-normal de timesteps, el efecto de la resolución, las etapas de pre-training, DreamBooth, LoRA y distillation. |
| [37:24](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=2244s) | **Repaso: evaluación con Elo, FID y MLLM judge (lecture 7)** | Se resumen el Elo rating para comparaciones por pares, el FID como métrica automática y el uso de MLLMs como jueces. |
| [44:10](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=2650s) | **Modelos state-of-the-art actuales** | Se analiza el leaderboard y cómo FLUX 2 y Qwen Image siguen lo visto en clase, mientras un modelo nuevo trabaja en pixel space sin VAE ni text encoder pre-entrenado. |
| [54:42](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=3282s) | **Generación de video: desafíos y métricas** | Se introduce la dimensión temporal, la consistencia temporal, el costo computacional y métricas como Fréchet video distance. |
| [58:58](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=3538s) | **Video: causal 3D VAE y DiT espacio-temporal** | Se explican la compresión espacio-temporal, el frame ancla, la convolución causal y los DiT con space-time patches y self-attention completa (ej. Wan). |
| [1:12:47](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=4367s) | **Edición de imágenes con VLMs** | Se plantea editar imágenes como acciones sobre software de edición guiadas por un VLM, en lugar de generar desde cero, y cómo conseguir datos de intención del usuario. |
| [1:20:49](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=4849s) | **Diffusion para LLMs** | Se explica generar texto con tokens enmascarados y denoising iterativo en vez de autoregresivo, con ventajas de velocidad, fill-in-the-middle, block diffusion y manejo de largo variable. |
| [1:39:04](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=5944s) | **Costos, desafíos y futuro del campo** | Se discuten el precio por megapixel, reasoning con imágenes, robótica, hardware, model collapse, C2PA, watermarking y seguridad. |
| [1:46:30](https://www.youtube.com/watch?v=oyLUvz9nR6E&t=6390s) | **Cómo seguir actualizado y cierre** | Se recomiendan seguir arXiv, clonar repos de código, comunidades y el curso CS231n, y se despide el curso. |
