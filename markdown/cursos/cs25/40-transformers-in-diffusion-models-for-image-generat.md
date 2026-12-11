# Transformers in Diffusion Models for Image Generation and Beyond

**CS25 — Transformers United** · Clase 40 de 50 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=vXtapCFctTI)

## Resumen

Sayak Paul (Hugging Face) recorre la evolución de las arquitecturas para generación de imágenes con modelos de difusión, desde las UNet hasta los Diffusion Transformers (DiT) y variantes como PixArt-alpha, SANA y MMDiT de Stable Diffusion 3. También incluye preguntas del público sobre text encoders, GANs y datos, y cierra con líneas futuras como el control estructural y la integración de generación de imágenes en LLMs.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** diffusion models, flow matching, latent diffusion, UNet, Diffusion Transformer (DiT), adaptive layer norm (adaLN), cross-attention, MMDiT, text encoders (T5, CLIP), PixArt-alpha, SANA (atención lineal), ControlNet y control estructural

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vXtapCFctTI) | **Presentación y alcance de la charla** | Se presenta al speaker, se aclara que la charla no es exhaustiva y se anuncia la agenda sobre diffusion y arquitecturas. |
| [02:44](https://www.youtube.com/watch?v=vXtapCFctTI&t=164s) | **Idea de la difusión iterativa y text-to-image** | Se muestran ejemplos de text-to-image, se explica el denoising iterativo frente a GANs y se describen los componentes de un sistema text-to-image con latent space. |
| [07:28](https://www.youtube.com/watch?v=vXtapCFctTI&t=448s) | **Entrenamiento, muestreo y flow matching** | Se explica la notación, el objetivo de predicción de ruido (epsilon) durante el entrenamiento, el sampling iterativo y la diferencia de flow matching con la difusión clásica. |
| [10:36](https://www.youtube.com/watch?v=vXtapCFctTI&t=636s) | **Requisitos de un backbone de difusión** | Se definen los inputs que debe manejar la red: latentes ruidosos, condiciones como texto o clase, time step y la forma de salida igual a la de entrada. |
| [13:44](https://www.youtube.com/watch?v=vXtapCFctTI&t=824s) | **Arquitectura UNet y sus limitaciones** | Se describe la UNet usada hasta SDXL (bloques residuales, convoluciones, bloques transformer y upsampling/downsampling) y por qué resulta compleja de escalar. |
| [18:29](https://www.youtube.com/watch?v=vXtapCFctTI&t=1109s) | **Motivación para transformers puros y DiT** | Se justifica el paso a transformers puros (escalado, reutilización de avances y backbones de LLM) y se muestra cómo DiT adapta el forward pass de ViT con embeddings de tiempo y clase. |
| [28:38](https://www.youtube.com/watch?v=vXtapCFctTI&t=1718s) | **Conditioning con adaLN y text-to-image con PixArt-alpha** | Se explica adaLN frente a cross-attention, la inicialización de los bloques y cómo PixArt-alpha suma cross-attention con text encoders y reduce cómputo con tablas de embeddings. |
| [36:04](https://www.youtube.com/watch?v=vXtapCFctTI&t=2164s) | **Preguntas sobre text encoders, GANs y datos** | El público pregunta por el uso de múltiples text encoders, la vigencia de las GANs frente a la difusión, la compatibilidad con cómputo y los requisitos de datos para entrenar. |
| [42:28](https://www.youtube.com/watch?v=vXtapCFctTI&t=2548s) | **Atención lineal y compresión latente en SANA** | Se analiza el costo cuadrático de la atención en alta resolución y cómo SANA combina latentes más comprimidos, atención lineal, Mix-FFN y sin positional embeddings. |
| [48:15](https://www.youtube.com/watch?v=vXtapCFctTI&t=2895s) | **Atención separada por modalidad: MMDiT** | Se presenta MMDiT de Stable Diffusion 3, que usa proyecciones QKV y adaLN separadas para texto e imagen antes de concatenar la atención, y se discuten sus costos y el QK-norm. |
| [55:14](https://www.youtube.com/watch?v=vXtapCFctTI&t=3314s) | **Bloques híbridos: Flux y Lumina2** | Se explican arquitecturas que combinan bloques MMDiT con bloques DiT estándar, o que procesan texto e imagen con bloques separados antes de concatenar, para usar mejor los FLOPs. |
| [57:29](https://www.youtube.com/watch?v=vXtapCFctTI&t=3449s) | **Preguntas sobre GPT-4, métricas, video y masking** | Se responden preguntas sobre arquitecturas híbridas, métricas de evaluación, desafíos de video (atención 3D y compresión temporal) y por qué es difícil el masking en MMDiT. |
| [1:04:57](https://www.youtube.com/watch?v=vXtapCFctTI&t=3897s) | **Simplificar el diseño: parameter sharing y DiT-Air** | Se propone compartir parámetros de QKVO, MLP y adaLN, concatenar tokens de imagen y texto, y se muestra que CLIP con un LLM de solo texto rinde mejor que la combinación CLIP y T5. |
| [1:09:09](https://www.youtube.com/watch?v=vXtapCFctTI&t=4149s) | **Control estructural: ControlNet, FluxControl y adapters** | Se revisan formas de agregar pose, segmentación u otras señales estructurales al modelo base, y se mencionan los casos sin correspondencia espacial como subject-driven generation. |
| [1:11:50](https://www.youtube.com/watch?v=vXtapCFctTI&t=4310s) | **Próximas arquitecturas: in-context learning y LLMs multimodales** | Se presentan líneas que parten de un LLM preentrenado y le agregan generación de imágenes con autoregresión discreta y difusión continua, como Bagel, Transfusion y FuseDiT. |
| [1:13:25](https://www.youtube.com/watch?v=vXtapCFctTI&t=4405s) | **Cierre: diffusers y temas no cubiertos** | Se recomienda la librería diffusers, se listan temas no tratados como MoE, entrenamiento, alineación y seguridad, y se agradece la asistencia. |
