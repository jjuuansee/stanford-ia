# Lecture 10: Inference

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 10 de 17 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=fcgPYo3OtV0)

## Resumen

Clase de CS336 sobre inferencia en language models: por qué es una carga de trabajo memory-limited durante la generación y cómo se mide con latencia y throughput. Se revisan técnicas para acelerarla: reducir el KV cache (GQA, MLA, CLA, local attention), arquitecturas alternativas (state-space models, diffusion), quantization, pruning, speculative decoding y sistemas de serving como continuous batching y PagedAttention.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** KV cache, arithmetic intensity, memory-limited vs compute-limited, prefill y generation, latencia vs throughput, grouped-query attention, multi-head latent attention, state-space models, speculative decoding, quantization, continuous batching, PagedAttention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fcgPYo3OtV0) | **Qué es inferencia y por qué importa** | Se define el problema de generar respuestas con un modelo fijo y se muestra que la inferencia aparece también en evaluación, test-time compute y RL, además de las métricas TTFT, latencia y throughput. |
| [04:18](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=258s) | **Generación secuencial y notación del transformer** | Se contrasta el entrenamiento paralelizable con la generación secuencial y se repasa la notación (B, T, S, D, F, N, K) y los FLOPs del transformer. |
| [08:30](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=510s) | **Arithmetic intensity en matmul** | Se calcula la intensidad aritmética de una multiplicación de matrices y se la compara con la del H100 para ver cuándo se está compute-limited o memory-limited. |
| [14:19](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=859s) | **KV cache y etapas de prefill y generation** | Se explica cómo el KV cache evita el cómputo redundante y se distinguen prefill (paralelo, compute-limited) y generation (secuencial). |
| [18:01](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=1081s) | **Intensidad aritmética en MLP y attention** | Se muestra que en el MLP la intensidad depende de B·T, mientras que en attention es siempre cercana a 1 porque cada secuencia tiene su propio KV cache. |
| [27:41](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=1661s) | **Latencia y throughput con Llama 2 13B** | Con cuentas de servilleta sobre un H100 se ve el trade-off entre latencia y throughput al variar el batch size y el límite que impone la memoria. |
| [37:23](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=2243s) | **Reducir el KV cache: GQA y MLA** | Se presentan grouped-query attention y multi-head latent attention como formas de achicar el KV cache sin perder demasiada accuracy, con su efecto en throughput. |
| [45:56](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=2756s) | **Cross-layer y local attention** | Se cubren el sharing del KV entre capas y la local attention intercalada con capas globales como otras vías para reducir memoria. |
| [50:42](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=3042s) | **Resumen y preguntas sobre KV cache** | Se recapitulan las técnicas de reducción del KV cache y se responden preguntas sobre pesos compartidos y contextos largos. |
| [52:47](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=3167s) | **State-space models y linear attention** | Se explican los state-space models, Mamba y linear attention como arquitecturas con estado de tamaño constante que aceleran la inferencia. |
| [1:01:16](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=3676s) | **Diffusion models para texto** | Se plantea generar tokens en paralelo y refinarlos iterativamente, rompiendo el cuello de botella autoregresivo, con ejemplos de velocidad en código. |
| [1:04:56](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=3896s) | **Quantization y pruning** | Se ve cómo reducir la precisión (INT8, INT4, LLM.int8, AWQ) y podar modelos con distillation para ahorrar memoria y acelerar. |
| [1:10:47](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=4247s) | **Speculative decoding** | Un draft model barato propone tokens que el target model verifica en paralelo, logrando muestras exactas del modelo objetivo con cerca de 2x de speedup. |
| [1:17:41](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=4661s) | **Serving dinámico y PagedAttention** | Se tratan continuous batching, selective batching y PagedAttention de vLLM para manejar tráfico heterogéneo y fragmentación de memoria. |
| [1:21:30](https://www.youtube.com/watch?v=fcgPYo3OtV0&t=4890s) | **Resumen y cierre** | Se recapitula que la inferencia es memory-limited y dinámica, y que las mayores ganancias vienen de cambios en arquitectura y modelado. |
