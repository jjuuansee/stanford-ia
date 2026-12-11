# Lecture 17: Alignment - Multimodality

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 17 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=26FtD08ZpOU)

## Resumen

Clase de Stanford CS336 sobre modelos multimodales, centrada en cómo incorporar imágenes a un transformer. Se recorren CLIP y SigLIP como encoders de visión, las familias de VLMs LLaVA y Qwen (con dynamic resolution, M-RoPE y DeepStack) y el enfoque alternativo de Chameleon que discretiza todo con VQ-VAE.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** omni model, tokenización de imágenes, CLIP (contrastive loss), Vision Transformer (ViT), SigLIP (sigmoid loss), adapter / projector, LLaVA, AnyRes / dynamic resolution, M-RoPE, DeepStack, Chameleon, VQ-VAE

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=26FtD08ZpOU) | **Motivación: hacia modelos omni** | Se plantea que el mundo es multimodal y que el objetivo es un omni model, y que los transformers requieren convertir imágenes y audio en tokens discretos o continuos. |
| [04:17](https://www.youtube.com/watch?v=26FtD08ZpOU&t=257s) | **CLIP: objetivo contrastivo y datos** | Se explica el entrenamiento de CLIP con pares imagen-texto, la pérdida contrastiva sobre la matriz de similitudes, los datos (400M, LAION-5B) y el preprocesamiento. |
| [12:29](https://www.youtube.com/watch?v=26FtD08ZpOU&t=749s) | **Vision Transformer y text encoder de CLIP** | Se describe el ViT con patches, positional embeddings y attention pooling, junto con el encoder de texto estilo GPT-2. |
| [17:14](https://www.youtube.com/watch?v=26FtD08ZpOU&t=1034s) | **Resultados zero-shot y límites de CLIP** | CLIP supera a un ResNet supervisado en ImageNet de forma zero-shot; se discuten el ruido de los datos y la comparación con predecir texto, además de la dependencia de batches enormes. |
| [22:42](https://www.youtube.com/watch?v=26FtD08ZpOU&t=1362s) | **SigLIP: pérdida sigmoide y eficiencia** | SigLIP reemplaza el softmax por clasificación binaria por par, lo que permite paralelizar mejor, desacoplar el batch size de la pérdida y entrenar con menos cómputo. |
| [28:26](https://www.youtube.com/watch?v=26FtD08ZpOU&t=1706s) | **Receta de VLMs y LLaVA** | Se arma un VLM conectando un vision encoder con un LLM mediante una proyección, con datos sintéticos generados por GPT-4 y entrenamiento en dos etapas. |
| [35:25](https://www.youtube.com/watch?v=26FtD08ZpOU&t=2125s) | **LLaVA OneVision: AnyRes y multi-imagen/video** | Se introduce AnyRes para manejar alta resolución, el manejo de imágenes múltiples y video, el curado de datos y la transferencia entre modalidades. |
| [46:11](https://www.youtube.com/watch?v=26FtD08ZpOU&t=2771s) | **Qwen-VL y Qwen2-VL: resolución dinámica y M-RoPE** | Se recorre la evolución de Qwen-VL hacia dynamic resolution y rotary embeddings multimodales en tres dimensiones (alto, ancho, tiempo). |
| [52:41](https://www.youtube.com/watch?v=26FtD08ZpOU&t=3161s) | **Qwen3-VL: DeepStack, timestamps y contexto largo** | Qwen3-VL añade SigLIP-2, interleaved M-RoPE, timestamps explícitos, loss normalizada por raíz de longitud, DeepStack y entrenamiento a 256K de contexto. |
| [59:54](https://www.youtube.com/watch?v=26FtD08ZpOU&t=3594s) | **Preguntas: generación, sistemas y tamaño del encoder** | Se discuten por qué estos modelos solo generan texto, los costos de sistemas y data loading en video, el balance de tokens y el tamaño reducido del vision encoder. |
| [1:07:13](https://www.youtube.com/watch?v=26FtD08ZpOU&t=4033s) | **Chameleon: todo como tokens discretos** | Se presenta el enfoque de mapear imágenes a tokens discretos con VQ-VAE para entrenar un único modelo que entiende y genera texto e imágenes intercaladas. |
| [1:14:43](https://www.youtube.com/watch?v=26FtD08ZpOU&t=4483s) | **Reflexiones finales sobre multimodalidad** | Se resumen los desafíos: encoders continuos para entender, difusión para generar, balance entre modalidades y la vigencia de CLIP y transformers. |
