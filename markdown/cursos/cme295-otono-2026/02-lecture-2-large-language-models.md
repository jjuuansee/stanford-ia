# Lecture 2 - Large Language Models

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 2 de 8 · 1 h 43 min · [Ver en YouTube](https://www.youtube.com/watch?v=GaIeu3npx04)

## Resumen

Segunda clase del curso CME295: repasa tokenización, embeddings y el transformer original, y muestra cómo derivó en variantes encoder-only (BERT) y decoder-only (GPT), con scaling laws y mixture of experts. Cubre las modificaciones modernas a la arquitectura (RoPE, sliding window attention, GQA, pre-norm, RMSNorm), las estrategias de decoding con temperature y guided decoding, y técnicas de prompting como in-context learning, chain of thought y self-consistency.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** BERT y masked language modeling, decoder-only (GPT), scaling laws y compute-optimal, Mixture of Experts y routing collapse, RoPE (rotary position embedding), sliding window attention, Grouped Query Attention y KV cache, pre-norm y RMSNorm, temperature, top-k y top-p, guided decoding, context window y context rot, chain of thought y self-consistency

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GaIeu3npx04) | **Repaso: tokenización, embeddings y transformer** | Se recapitula tokenización por subwords, Word2Vec, RNNs y la llegada de 'Attention is All You Need' con query, key y value. |
| [03:14](https://www.youtube.com/watch?v=GaIeu3npx04&t=194s) | **Variantes del transformer: encoder y decoder** | Se plantea qué pasa al usar solo una parte del transformer original para otros dominios además de traducción. |
| [04:53](https://www.youtube.com/watch?v=GaIeu3npx04&t=293s) | **BERT: modelo encoder-only** | BERT usa solo el encoder con un token CLS para obtener embeddings bidireccionales útiles en tareas downstream. |
| [07:32](https://www.youtube.com/watch?v=GaIeu3npx04&t=452s) | **Preentrenamiento y fine-tuning de BERT** | Se explican las proxy tasks Masked Language Modeling y Next Sentence Prediction, el fine-tuning con pocos labels y los pros y contras. |
| [13:53](https://www.youtube.com/watch?v=GaIeu3npx04&t=833s) | **GPT: modelos decoder-only** | Se presenta GPT como decoder con causal attention que plantea todo como text-to-text y se compara con el encoder-decoder. |
| [19:06](https://www.youtube.com/watch?v=GaIeu3npx04&t=1146s) | **Scaling laws y modelos compute-optimal** | Se muestra cómo mejora el rendimiento con más datos, parámetros y compute, y el balance de unos 20 tokens por parámetro hallado en 2022. |
| [26:59](https://www.youtube.com/watch?v=GaIeu3npx04&t=1619s) | **Qué es un LLM y su backbone** | Se define un Large Language Model y se describe el backbone decoder-only con causal multi-head attention y feed forward. |
| [28:34](https://www.youtube.com/watch?v=GaIeu3npx04&t=1714s) | **Mixture of Experts (MoE)** | Se explican dense y sparse MoE, el router, su ubicación en la feedforward network, el routing collapse y la loss auxiliar de load balancing. |
| [40:10](https://www.youtube.com/watch?v=GaIeu3npx04&t=2410s) | **MoE en LLMs actuales** | Se ven los shared experts, la tendencia a cientos de experts más finos y los órdenes de magnitud de los modelos open source de frontera. |
| [45:36](https://www.youtube.com/watch?v=GaIeu3npx04&t=2736s) | **Position embeddings y fórmula sinusoidal** | Se comparan position embeddings aprendidos y la formulación determinística con senos y cosenos a distintas frecuencias. |
| [57:04](https://www.youtube.com/watch?v=GaIeu3npx04&t=3424s) | **Posiciones en la atención: bias y ALiBi** | Se argumenta por qué conviene inyectar la posición solo en la attention layer, con métodos como T5 bias y ALiBi. |
| [1:01:47](https://www.youtube.com/watch?v=GaIeu3npx04&t=3707s) | **RoPE: rotary position embedding** | RoPE rota query y key según su posición, de modo que el producto punto depende de la distancia relativa entre tokens. |
| [1:09:24](https://www.youtube.com/watch?v=GaIeu3npx04&t=4164s) | **Sliding window attention y local attention** | Se muestra que limitar la atención a una ventana local alcanza tokens lejanos al apilar bloques, análogo al receptive field en CNNs. |
| [1:13:41](https://www.youtube.com/watch?v=GaIeu3npx04&t=4421s) | **KV cache y Grouped Query Attention** | Se explica por qué guardar keys y values consume memoria y cómo GQA comparte proyecciones entre heads para reducirla. |
| [1:18:31](https://www.youtube.com/watch?v=GaIeu3npx04&t=4711s) | **Normalización: pre-norm y RMSNorm** | Se contrasta post-norm con layer norm contra pre-norm con RMSNorm, que ayuda al flujo del gradiente y simplifica el cómputo. |
| [1:21:13](https://www.youtube.com/watch?v=GaIeu3npx04&t=4873s) | **Next token prediction: greedy y beam search** | Se describe cómo se elige el próximo token con la distribución del softmax y las debilidades de greedy y beam search, ambos deterministas. |
| [1:26:38](https://www.youtube.com/watch?v=GaIeu3npx04&t=5198s) | **Sampling, top-k, top-p y temperature** | Se introducen el muestreo con top-k y top-p y el efecto de la temperature sobre la distribución, además de la no determinación real en inferencia por batching y floating points. |
| [1:33:34](https://www.youtube.com/watch?v=GaIeu3npx04&t=5614s) | **Guided decoding para salidas estructuradas** | Se restringe el conjunto de tokens posibles según la sintaxis, por ejemplo JSON, para garantizar formato válido. |
| [1:35:10](https://www.youtube.com/watch?v=GaIeu3npx04&t=5710s) | **Prompt, context window y context rot** | Se definen prompt, context window y output tokens, con órdenes de magnitud y el problema de needle in a haystack al crecer el contexto. |
| [1:39:57](https://www.youtube.com/watch?v=GaIeu3npx04&t=5997s) | **In-context learning, chain of thought y self-consistency** | Se presentan zero/few-shot, chain of thought y self-consistency por mayoría de votos como formas de mejorar el desempeño sin cambiar pesos. |
