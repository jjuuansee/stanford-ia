# Lecture 10: Inference

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 10 de 18 · 1 h 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=EfM546A79aM)

## Resumen

Clase sobre inferencia en modelos de lenguaje: por qué es un problema distinto del entrenamiento, memory-bound por culpa del KV cache en la atención. Se analizan arithmetic intensity, latencia y throughput, y se repasan técnicas para acelerar la inferencia (GQA, MLA, sliding window, quantization, pruning, speculative decoding, continuous batching y PagedAttention).

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** KV cache, arithmetic intensity, memory-bound, prefill vs generation, time to first token, latencia vs throughput, grouped query attention, multi-head latent attention, sliding window attention, quantization, speculative decoding, PagedAttention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EfM546A79aM) | **Por qué importa la inferencia** | Se plantea el problema de inferencia, sus usos (chat, agentes, evaluación, RL) y por qué su costo repetido supera al del entrenamiento, con los frameworks más usados. |
| [05:00](https://www.youtube.com/watch?v=EfM546A79aM&t=300s) | **Métricas: TTFT, latencia y throughput** | Se definen time to first token, latencia y throughput, y se explica que la generación autoregresiva impide paralelizar sobre la secuencia como en training. |
| [08:30](https://www.youtube.com/watch?v=EfM546A79aM&t=510s) | **Notación del transformer y repaso de matmul** | Se presenta la notación de dimensiones del transformer block y se repasa el arithmetic intensity de una multiplicación de matrices y su comparación con el hardware. |
| [20:30](https://www.youtube.com/watch?v=EfM546A79aM&t=1230s) | **KV cache y pasos de inferencia** | Se muestra la generación ingenua, por qué es cúbica, y cómo el KV cache permite reutilizar cómputo entre prefill y generación. |
| [25:20](https://www.youtube.com/watch?v=EfM546A79aM&t=1520s) | **Arithmetic intensity en MLP y attention** | Se calcula que prefill es compute-bound, pero en generación la attention tiene intensidad ~1 porque cada secuencia tiene su propio KV cache, volviendo todo memory-bound. |
| [35:00](https://www.youtube.com/watch?v=EfM546A79aM&t=2100s) | **Latencia y throughput en Llama 2 13B** | Con un ejemplo numérico en H100 se muestra que subir el batch size mejora el throughput pero empeora la latencia, hasta quedarse sin memoria. |
| [45:50](https://www.youtube.com/watch?v=EfM546A79aM&t=2750s) | **Reducir el KV cache: GQA y MLA** | Se explican grouped query attention y multi-head latent attention de DeepSeek como formas de achicar el KV cache sin perder demasiada precisión. |
| [55:20](https://www.youtube.com/watch?v=EfM546A79aM&t=3320s) | **Cross-layer attention y ventanas locales** | Se cubren cross-layer attention, sliding window attention, modelos híbridos y linear attention como alternativas para reducir memoria. |
| [1:02:20](https://www.youtube.com/watch?v=EfM546A79aM&t=3740s) | **Atenciones esparsas de DeepSeek y resumen** | Se mencionan compressed y sparse attention de DeepSeek y se resume que reducir el KV cache mejora latencia y throughput. |
| [1:04:30](https://www.youtube.com/watch?v=EfM546A79aM&t=3870s) | **Quantization y pruning** | Se presentan quantization-aware training, post-training quantization (GPTQ, activation-aware) y pruning con distillation para achicar modelos. |
| [1:11:30](https://www.youtube.com/watch?v=EfM546A79aM&t=4290s) | **Speculative decoding** | Un draft model barato propone tokens que el target model verifica en paralelo, logrando muestras exactas del target con menor costo. |
| [1:16:55](https://www.youtube.com/watch?v=EfM546A79aM&t=4615s) | **Continuous batching y selective batching** | Se explica cómo servir cargas dinámicas agregando y sacando secuencias del batch en cada paso y procesando el MLP concatenado. |
| [1:19:30](https://www.youtube.com/watch?v=EfM546A79aM&t=4770s) | **PagedAttention y gestión del KV cache** | Se usa la metáfora de paginación de sistemas operativos para evitar fragmentación y compartir prefijos con copy-on-write. |
| [1:23:46](https://www.youtube.com/watch?v=EfM546A79aM&t=5026s) | **Resumen y arquitecturas futuras** | Se resume que la inferencia es memory-bound y se plantea el potencial de nuevas arquitecturas como state space models, linear attention y diffusion. |
