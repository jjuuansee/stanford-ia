# Lecture 3: Architectures

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 3 de 18 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=lVynu4bo1rY)

## Resumen

Clase de Stanford CS336 que repasa, a modo de survey, las decisiones de arquitectura y los hiperparámetros de los transformers modernos comparándolos con el transformer original. Cubre normalización, activaciones gated, position embeddings (RoPE), hiperparámetros típicos, trucos de estabilidad de entrenamiento y variantes de attention (GQA, sliding window) pensadas para inferencia y contexto largo.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** prenorm vs postnorm, RMSNorm, SwiGLU / gated linear units, RoPE, ratio de feedforward (4x, 2.67x), aspect ratio (d_model/n_layers ≈ 100), weight decay y learning rate decay, z-loss, QK norm, logit soft-capping, KV cache, GQA / MQA, sliding window attention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lVynu4bo1rY) | **Introducción y enfoque de survey** | Se plantea la lección como un repaso de los modelos recientes (Llama, Qwen, Gemma, OLMo) para ver qué decisiones de arquitectura son consenso y cuáles varían. |
| [05:47](https://www.youtube.com/watch?v=lVynu4bo1rY&t=347s) | **Trade-offs y evolución histórica de la arquitectura** | La arquitectura equilibra generalización, eficiencia en GPUs y estabilidad, y la historia pasa de experimentar mucho a converger tras Llama 2 y luego a buscar estabilidad y contexto largo. |
| [07:18](https://www.youtube.com/watch?v=lVynu4bo1rY&t=438s) | **Prenorm vs postnorm y residual stream** | Todos los modelos modernos sacan el LayerNorm del residual stream porque mejora la propagación de gradientes y la estabilidad, y algunos agregan norms después del cómputo. |
| [13:36](https://www.youtube.com/watch?v=lVynu4bo1rY&t=816s) | **RMSNorm y eliminación de bias** | RMSNorm y quitar los bias rinden igual pero reducen movimiento de memoria, que pesa mucho más en runtime que en flops. |
| [20:00](https://www.youtube.com/watch?v=lVynu4bo1rY&t=1200s) | **Activaciones y gated linear units** | Se recorren ReLU, GeLU y las variantes gated (GeGLU, SwiGLU), que mejoran consistentemente la loss con parámetros equivalentes usando el ajuste de 2/3. |
| [27:19](https://www.youtube.com/watch?v=lVynu4bo1rY&t=1639s) | **Capas paralelas vs seriales** | El bloque paralelo de GPTJ y PaLM ahorra cómputo pero cayó en desuso porque se pierde profundidad efectiva. |
| [31:02](https://www.youtube.com/watch?v=lVynu4bo1rY&t=1862s) | **Position embeddings y RoPE** | Se comparan sinusoidales, absolutos y relativos, y se explica RoPE como rotación de pares de coordenadas de queries y keys para obtener dependencia puramente relativa. |
| [39:19](https://www.youtube.com/watch?v=lVynu4bo1rY&t=2359s) | **Preguntas sobre RoPE y paralelismo** | Se discuten rotaciones en más dimensiones, cómo aprender de los papers, ablations de capas paralelas y p-RoPE. |
| [43:30](https://www.youtube.com/watch?v=lVynu4bo1rY&t=2610s) | **Hiperparámetros: ratio del feedforward** | El ratio d_ff/d_model suele ser 4 (o ~2.67 con GLU) y existe una cuenca amplia y plana donde la loss es casi óptima, con T5 como excepción extrema. |
| [49:49](https://www.youtube.com/watch?v=lVynu4bo1rY&t=2989s) | **Dimensión de heads y aspect ratio** | Se mantiene head_dim × n_heads = d_model y un aspect ratio de unos 100 entre ancho y capas, condicionado por paralelismo en sistemas. |
| [55:05](https://www.youtube.com/watch?v=lVynu4bo1rY&t=3305s) | **Tamaño de vocabulario** | Los modelos monolingües usan ~30k tokens y los multilingües o más grandes entre 100k y 200k, y se discute la comparación entre tokenizers con bits por byte. |
| [59:27](https://www.youtube.com/watch?v=lVynu4bo1rY&t=3567s) | **Dropout y weight decay** | Aunque casi no hay overfitting en una sola pasada, weight decay se sigue usando porque actúa como mejora de optimización junto con el learning rate decay. |
| [1:04:09](https://www.youtube.com/watch?v=lVynu4bo1rY&t=3849s) | **Preguntas sobre difusión y regularización** | Breves respuestas sobre arquitecturas de difusión y cómo interactúa la regularización con el optimizador. |
| [1:05:12](https://www.youtube.com/watch?v=lVynu4bo1rY&t=3912s) | **Estabilidad: z-loss, QK norm y soft-capping** | Se atacan los softmax de salida y de attention con z-loss, QK norm y logit soft-capping para evitar spikes de entrenamiento. |
| [1:14:06](https://www.youtube.com/watch?v=lVynu4bo1rY&t=4446s) | **Inferencia, KV cache y GQA/MQA** | La baja intensidad aritmética en la generación con KV cache motiva MQA y GQA, que reducen keys y values con poca pérdida de calidad. |
| [1:23:24](https://www.youtube.com/watch?v=lVynu4bo1rY&t=5004s) | **Preguntas sobre hiperparámetros durante entrenamiento** | Se comenta cuánto se busca sobre hiperparámetros y que casi solo el weight decay se cambia durante el entrenamiento. |
| [1:25:01](https://www.youtube.com/watch?v=lVynu4bo1rY&t=5101s) | **Sliding window y modelos híbridos** | Alternar full attention con sliding window, NoPE o capas tipo state space es la tendencia actual para manejar contexto largo a menor costo. |
