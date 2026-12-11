# Lecture 4: Adversarial Robustness and Generative Models

**CS230 — Deep Learning (Otoño 2025)** · Clase 4 de 9 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=aWlRtOlacYM)

## Resumen

Clase de Stanford CS230 sobre robustez adversarial y modelos generativos. Primero se ven ataques adversariales (ejemplos adversariales, FGSM, backdoor, prompt injection) y sus defensas; después se explican las GANs y los modelos de difusión, incluyendo latent diffusion y generación de video.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** adversarial examples, fast gradient sign method, white box vs black box, adversarial training, backdoor attacks / data poisoning, prompt injection, GAN: generator y discriminator, mode collapse, non-saturating loss, forward diffusion y denoising, latent diffusion, conditioning con texto, video como tokens espacio-temporales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aWlRtOlacYM) | **Introducción y panorama de la clase** | Se presentan los dos ejes de la clase, robustez adversarial y modelos generativos (GANs y difusión), y su relevancia actual. |
| [02:17](https://www.youtube.com/watch?v=aWlRtOlacYM&t=137s) | **Tipos de ataques a modelos de IA** | Los estudiantes dan ejemplos de ataques y se repasan las tres olas: ejemplos adversariales, backdoor/data poisoning y prompt injection. |
| [08:05](https://www.youtube.com/watch?v=aWlRtOlacYM&t=485s) | **Forjar un ejemplo adversarial: el iguana** | Se plantea como optimización sobre los píxeles de entrada con el modelo fijo, y se explica por qué la imagen resultante no parece un iguana. |
| [16:04](https://www.youtube.com/watch?v=aWlRtOlacYM&t=964s) | **Ataques imperceptibles y adversarial patches** | Se agrega un término que mantiene la imagen cerca de un gato, y se muestran ejemplos reales como el patch contra YOLO y ataques black box. |
| [24:37](https://www.youtube.com/watch?v=aWlRtOlacYM&t=1477s) | **Por qué las redes son vulnerables: linealidad y dimensión** | Con el ejemplo de regresión logística se muestra que las perturbaciones se acumulan en alta dimensión, lo que lleva al fast gradient sign method. |
| [33:36](https://www.youtube.com/watch?v=aWlRtOlacYM&t=2016s) | **Defensas contra ataques adversariales** | Se discuten white box vs black box, input sanitization, adversarial training, red teaming, RLHF y constitutional AI. |
| [38:58](https://www.youtube.com/watch?v=aWlRtOlacYM&t=2338s) | **Backdoor attacks y data poisoning** | Se explica cómo insertar un trigger con etiquetas falsas en el dataset para abrir una puerta trasera, y cómo se intenta defenderse. |
| [44:39](https://www.youtube.com/watch?v=aWlRtOlacYM&t=2679s) | **Prompt injection y preguntas** | Ataques directos e indirectos a LLMs con una plantilla de prompt, el ejemplo de la abuela, y preguntas sobre jailbreaking. |
| [49:35](https://www.youtube.com/watch?v=aWlRtOlacYM&t=2975s) | **Introducción a modelos generativos y casos de uso** | Diferencia entre modelos discriminativos y generativos, aplicaciones como super resolution e inpainting, y el objetivo de igualar distribuciones. |
| [56:03](https://www.youtube.com/watch?v=aWlRtOlacYM&t=3363s) | **GANs: generador y discriminador** | Se explica el juego entre generator y discriminator y cómo fluyen los gradientes hacia ambos. |
| [1:03:31](https://www.youtube.com/watch?v=aWlRtOlacYM&t=3811s) | **Funciones de costo y trucos de entrenamiento de GANs** | Se derivan las losses del discriminador y el generador, el problema del costo saturante, mode collapse y la aritmética en el espacio de códigos. |
| [1:15:23](https://www.youtube.com/watch?v=aWlRtOlacYM&t=4523s) | **Difusión: motivación frente a GANs** | Se muestran las ventajas de difusión en variedad de muestras y estabilidad, y la idea central de agregar y quitar ruido. |
| [1:21:20](https://www.youtube.com/watch?v=aWlRtOlacYM&t=4880s) | **Forward diffusion, loss y entrenamiento** | Se construye el dataset agregando ruido gaussiano, se entrena la red para predecir el ruido acumulado con loss L2 y se menciona el noise schedule. |
| [1:34:01](https://www.youtube.com/watch?v=aWlRtOlacYM&t=5641s) | **Sampling a test time y latent diffusion** | Se genera una imagen denoising progresivamente desde ruido, y se hace más barato operando en un espacio latente con encoder/decoder y conditioning con texto. |
| [1:42:58](https://www.youtube.com/watch?v=aWlRtOlacYM&t=6178s) | **Generación de video (Sora, Veo) y cierre** | El video agrega una dimensión temporal tratada como cubos o tokens, con conditioning por prompt, y se muestran ejemplos generados. |
