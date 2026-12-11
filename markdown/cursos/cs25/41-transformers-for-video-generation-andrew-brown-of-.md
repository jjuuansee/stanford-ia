# Transformers for Video Generation, Andrew Brown of Meta

**CS25 — Transformers United** · Clase 41 de 50 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=YGHF8_tf--g)

## Resumen

Andrew Brown, investigador de GenAI en Meta, explica cómo se entrenó Movie Gen, un modelo de 30.000 millones de parámetros para generar video HD con audio sincronizado. La charla recorre la representación latente con un autoencoder temporal, el objetivo de flow matching, una arquitectura tipo Llama 3 sin modificaciones grandes, el pipeline de datos y las scaling laws. Cierra con limitaciones del modelo y preguntas del público.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Text-to-video, Autoencoder temporal (TAE) y compresión latente 8x, Flow matching, Tokens de video y patchify, Cross-attention para condicionar texto, Adaptive layer norm para el timestep, Atención bidireccional sin máscara causal, Pipeline de filtrado y resampling de datos, Captions generados con Llama 3, Scaling laws y modality independence, Pérdidas adversariales en el VAE (VQGAN)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=YGHF8_tf--g) | **Presentación del orador y demos de text-to-video** | Andrew Brown se presenta como investigador de Meta GenAI y muestra ejemplos de video generado de alta calidad, con física y edición de video. |
| [03:42](https://www.youtube.com/watch?v=YGHF8_tf--g&t=222s) | **Contexto histórico: de GAN Dissection a los transformers** | Cuenta cómo el paper GAN Dissection le marcó el camino en el PhD y cómo el campo pasó de arquitecturas especializadas a transformers, con difusión en 2022 y unificación en 2024. |
| [07:59](https://www.youtube.com/watch?v=YGHF8_tf--g&t=479s) | **Movie Gen: modelo y objetivos de la charla** | Presenta Movie Gen como una familia de modelos fundacionales de 1080p con audio, centrada en el modelo de texto a video de 30.000 millones de parámetros, y plantea el plan en tres partes: representación, objetivo y arquitectura. |
| [10:40](https://www.youtube.com/watch?v=YGHF8_tf--g&t=640s) | **Representación latente con autoencoder temporal** | Compara texto con media, explica por qué modelar píxeles es inviable y cómo un TAE VAE comprime el video 8x en espacio y tiempo para que el transformer trabaje sobre latentes. |
| [19:35](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1175s) | **Flow matching como objetivo de entrenamiento** | Explica flow matching como generalización de difusión: interpolación lineal entre dato y ruido, predicción de velocidad con MSE y muestreo con un solver ODE. |
| [24:52](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1492s) | **Arquitectura: Llama 3 adaptada a video** | Describe el uso de la arquitectura Llama 3 sin preentrenar, con tres cambios: cross-attention para texto, adaptive layer norm para el timestep y atención bidireccional. |
| [31:47](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1907s) | **Preguntas sobre condicionamiento y denoising** | Se responde cómo entra el prompt si la entrada es solo ruido, cuántos pasos de denoising se usan (unos 250) y de dónde sale la mejora entre 2022 y 2024. |
| [34:57](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2097s) | **Pipeline de datos: filtrado, resampling y captions** | Muestra por qué los datos son lo más importante: filtros visuales y de movimiento, deduplicación, resampling de conceptos para equilibrar la distribución y captions automáticos con Llama 3. |
| [39:10](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2350s) | **Receta de entrenamiento multi-etapa** | Repasa las etapas de entrenamiento: T2I a 256p, preentrenamiento conjunto de imagen y video con resolución creciente hasta 768p con secuencias de 73K tokens, y un SFT final. |
| [41:14](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2474s) | **Resultados, edición y personalización** | Muestra ejemplos cualitativos de generalización (un perezoso en una dona flotante), el modelo de edición entrenado con datos pareados y el de personalización con imagen de referencia, además del modelo de audio. |
| [45:30](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2730s) | **Evaluación humana y scaling laws** | Explica la evaluación humana con métricas de movimiento, alineación con el prompt y calidad visual frente a otros modelos de 2024, y muestra que las scaling laws de Llama 3 predicen bien el tamaño óptimo para video. |
| [49:08](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2948s) | **Limitaciones actuales y hacia dónde va el campo** | Muestra fallas en movimientos complejos (autos que se duplican) y propone escalar más, usar razonamiento tipo chain of thought, verificar videos y generar de forma nativa multimodal. |
| [53:56](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3236s) | **Preguntas: arquitecturas, video largo y datos sintéticos** | Se debate si las CNN pueden competir con transformers, si el enfoque sirve para 3D y videojuegos, por qué los videos largos son difíciles (longitud de secuencia) y qué pasa cuando se agote el video real. |
| [1:00:14](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3614s) | **Preguntas: captions, text encoders y prompts detallados** | Se habla de la calidad de los captions automáticos, por qué se usan encoders como T5, UL2 y CLIP en vez de LLMs decoder-only, y qué tan bien sigue el modelo prompts con varias acciones en secuencia. |
| [1:06:28](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3988s) | **Preguntas: física, watermarking, GANs y cierre** | Se discuten priors físicos, watermarking contra deepfakes, el uso de pérdidas adversariales en el VAE, la infraestructura y la generación de audio, y se cierra la charla. |
