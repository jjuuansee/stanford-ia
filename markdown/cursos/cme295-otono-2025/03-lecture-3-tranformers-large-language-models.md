# Lecture 3 - Tranformers & Large Language Models

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 3 de 9 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q5baLehv5So)

## Resumen

Tercera clase del curso CME295 de Stanford. Introduce los LLMs como modelos decoder-only a gran escala, con mixture of experts para escalar sin aumentar el cómputo, las estrategias de generación de tokens (greedy, beam search, sampling, temperatura) y técnicas de prompting como in-context learning y chain of thought. Cierra con optimizaciones de inferencia: KV cache, PagedAttention, multi-latent attention, speculative decoding y multi-token prediction.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** decoder-only, mixture of experts, routing collapse, beam search, top-k y top-p sampling, temperatura, guided decoding, in-context learning, chain of thought, self-consistency, KV cache, PagedAttention, multi-latent attention, speculative decoding, multi-token prediction

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q5baLehv5So) | **Anuncios y repaso de arquitecturas** | Se repasan los tres tipos de modelos basados en el transformer: encoder-decoder, encoder-only y decoder-only. |
| [03:49](https://www.youtube.com/watch?v=Q5baLehv5So&t=229s) | **Qué es un LLM** | Se define un LLM como un language model decoder-only grande en parámetros, datos y cómputo, y se mencionan ejemplos como LLaMA, Gemma o DeepSeek. |
| [07:30](https://www.youtube.com/watch?v=Q5baLehv5So&t=450s) | **Mixture of experts: idea y gating** | Se presenta la idea de activar solo un subconjunto de la red mediante experts y un router, con la diferencia entre MoE denso y sparse. |
| [15:40](https://www.youtube.com/watch?v=Q5baLehv5So&t=940s) | **MoE en el feedforward y routing collapse** | Los experts reemplazan el feedforward network, y se explica el routing collapse y la loss auxiliar que balancea el uso de experts. |
| [24:05](https://www.youtube.com/watch?v=Q5baLehv5So&t=1445s) | **Preguntas sobre MoE y capacidad** | Se responden dudas sobre noisy gating, parámetros activos, escalado a trillones de parámetros y routers específicos por capa. |
| [36:12](https://www.youtube.com/watch?v=Q5baLehv5So&t=2172s) | **Generación de tokens: greedy y beam search** | Se analizan las limitaciones de elegir siempre el token más probable y cómo beam search mantiene los k caminos más probables. |
| [46:22](https://www.youtube.com/watch?v=Q5baLehv5So&t=2782s) | **Sampling, top-k y top-p** | Se explica el muestreo del siguiente token desde la distribución de probabilidad, restringido con top-k o top-p. |
| [50:36](https://www.youtube.com/watch?v=Q5baLehv5So&t=3036s) | **Softmax y temperatura** | Se deriva matemáticamente cómo la temperatura vuelve la distribución más spiky o más uniforme, y se discute el no determinismo en la práctica. |
| [1:04:58](https://www.youtube.com/watch?v=Q5baLehv5So&t=3898s) | **Guided decoding para formatos como JSON** | Se muestra cómo filtrar tokens inválidos durante la generación para forzar una salida con formato específico. |
| [1:07:11](https://www.youtube.com/watch?v=Q5baLehv5So&t=4031s) | **Context length y context rot** | Se define la longitud de contexto, sus órdenes de magnitud y cómo el rendimiento de retrieval cae al crecer el contexto. |
| [1:11:37](https://www.youtube.com/watch?v=Q5baLehv5So&t=4297s) | **Estructura de un prompt** | Se describen los componentes típicos de un prompt: contexto, instrucciones, inputs y constraints. |
| [1:14:14](https://www.youtube.com/watch?v=Q5baLehv5So&t=4454s) | **In-context learning: zero-shot y few-shot** | Se comparan zero-shot y few-shot y se discute cuándo mejores instrucciones superan a los ejemplos. |
| [1:18:27](https://www.youtube.com/watch?v=Q5baLehv5So&t=4707s) | **Chain of thought y self-consistency** | Se explica cómo forzar un razonamiento antes de la respuesta mejora el desempeño, y cómo el majority voting lo hace más robusto. |
| [1:24:56](https://www.youtube.com/watch?v=Q5baLehv5So&t=5096s) | **KV cache y PagedAttention** | Se presentan técnicas exactas de inferencia: cachear keys y values, grouped-query attention y manejo de memoria por bloques con PagedAttention. |
| [1:36:47](https://www.youtube.com/watch?v=Q5baLehv5So&t=5807s) | **Multi-latent attention de DeepSeek** | Se explica cómo comprimir keys y values en una representación latente compartida entre heads para reducir el cache. |
| [1:41:32](https://www.youtube.com/watch?v=Q5baLehv5So&t=6092s) | **Speculative decoding** | Un draft model chico propone tokens que el modelo grande verifica en un solo pass con un esquema de acceptance-rejection que preserva la distribución objetivo. |
| [1:46:47](https://www.youtube.com/watch?v=Q5baLehv5So&t=6407s) | **Multi-token prediction** | Se presenta la variante donde múltiples heads sobre el último decoder actúan como draft model dentro del mismo modelo. |
