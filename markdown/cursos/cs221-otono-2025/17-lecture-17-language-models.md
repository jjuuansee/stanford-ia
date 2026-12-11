# Lecture 17: Language Models

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 17 de 20 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=3orP3u2-jcg)

## Resumen

Clase de Stanford CS221 que introduce qué son los language models, por qué modelar lenguaje es una buena idea y qué ideas clave los hacen funcionar a escala (arquitectura Transformer, pre-training y post-training, tokenización y sistemas). Cierra con el panorama actual de modelos cerrados, open-weight y open source.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** next token prediction, autoregresión, n-grams, scaling laws, multitask learning, few-shot in-context learning, pre-training vs post-training, RLHF y reward model, safety tuning y jailbreaks, byte-pair encoding, cuantización y paralelismo, modelos open weight vs cerrados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3orP3u2-jcg) | **Escala industrial de los LLMs** | Se muestran los números de tokens, flops, GPUs, costo y equipos necesarios para entrenar modelos como Qwen3 y Llama 3. |
| [04:53](https://www.youtube.com/watch?v=3orP3u2-jcg&t=293s) | **Agenda y definición de language model** | Se plantean las cuatro preguntas de la clase y se define el lenguaje como secuencia estructurada con vocabulario y gramática, y el modelo como algo que asigna probabilidad a secuencias. |
| [09:43](https://www.youtube.com/watch?v=3orP3u2-jcg&t=583s) | **Vista tensorial y generación autoregresiva** | Se explican input IDs, embeddings, clasificación sobre el vocabulario, predicción en cada posición, sampling, autoregresión y batching. |
| [14:59](https://www.youtube.com/watch?v=3orP3u2-jcg&t=899s) | **Perspectiva probabilística y objetivos** | Se usa la regla de la cadena para descomponer la probabilidad de una secuencia y se compara next-token prediction con masked language modeling (BERT). |
| [19:07](https://www.youtube.com/watch?v=3orP3u2-jcg&t=1147s) | **Implementar LMs: conteo, n-grams y redes** | Se pasa del conteo ingenuo de secuencias a n-grams y finalmente a redes neuronales entrenadas con labels desplazados una posición. |
| [24:22](https://www.youtube.com/watch?v=3orP3u2-jcg&t=1462s) | **Por qué modelar lenguaje: tareas y multitask** | Muchas tareas reales son completar secuencias, y la misma objetivo de next-token obliga al modelo a aprender hechos, matemática y razonamiento (GPT-2). |
| [31:20](https://www.youtube.com/watch?v=3orP3u2-jcg&t=1880s) | **Scaling laws y modelos unificados** | Más datos, parámetros y cómputo bajan la pérdida de forma sostenida, lo que permite un único modelo general en lugar de modelos por tarea. |
| [36:03](https://www.youtube.com/watch?v=3orP3u2-jcg&t=2163s) | **Qué hace que los LMs funcionen: panorama** | Se resumen los motivos por los que la idea funciona hoy y se anticipan las ideas clave: arquitectura, pre/post-training, tokenización y sistemas. |
| [38:12](https://www.youtube.com/watch?v=3orP3u2-jcg&t=2292s) | **Arquitectura: por qué Transformer sobre MLP** | Se muestran los problemas de un MLP (parámetros que crecen con la secuencia, pesos fijos, sin reuso de cómputo) y cómo attention los resuelve. |
| [46:00](https://www.youtube.com/watch?v=3orP3u2-jcg&t=2760s) | **Pre-training: datos y few-shot learning** | Se ve cómo se curan datos de Common Crawl y cómo GPT-3 muestra rendimiento creciente y in-context learning sin entrenamiento específico. |
| [54:32](https://www.youtube.com/watch?v=3orP3u2-jcg&t=3272s) | **Post-training: instruction following y RLHF** | Se explica el pipeline de supervised fine-tuning, reward model entrenado con preferencias humanas y RL con policy gradient para seguir instrucciones. |
| [1:00:50](https://www.youtube.com/watch?v=3orP3u2-jcg&t=3650s) | **Safety tuning y jailbreaks** | Se muestran ejemplos de rechazo entrenado y de ataques (pasado, abuela, leetspeak, Base64) que evaden las defensas, y técnicas de mitigación. |
| [1:05:03](https://www.youtube.com/watch?v=3orP3u2-jcg&t=3903s) | **Tokenización y byte-pair encoding** | Se introduce el vocabulario de subwords construido por BPE para manejar palabras raras o mal escritas. |
| [1:07:39](https://www.youtube.com/watch?v=3orP3u2-jcg&t=4059s) | **Sistemas: memoria, cuantización y paralelismo** | Se calcula la memoria de un modelo de 70B y se presentan cuantización, data/model parallelism, sharding y kernel fusion. |
| [1:12:16](https://www.youtube.com/watch?v=3orP3u2-jcg&t=4336s) | **Otras ideas: test-time scaling, distillation, tools** | Se mencionan brevemente temas no cubiertos como razonamiento en inferencia, distillation, uso de herramientas, evaluación y multimodalidad. |
| [1:13:19](https://www.youtube.com/watch?v=3orP3u2-jcg&t=4399s) | **Panorama actual: modelos cerrados, abiertos y seguridad** | Se comparan frontier models cerrados, open weight y open source, y se cierra con preocupaciones sobre seguridad de la IA. |
