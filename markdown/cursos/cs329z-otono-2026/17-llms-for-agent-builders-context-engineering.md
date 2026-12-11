# LLMs for Agent Builders: Context Engineering

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 17 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=Vr1NzH8bT44)

## Resumen

Clase 2 de CS329Z sobre cómo funcionan los LLMs desde la perspectiva de quien construye agentes: qué es un language model, la arquitectura transformer (attention, multi-head, linear attention), el entrenamiento (pre-training, mid-training, post-training con RLHF y RLVR) y la inferencia (prefill/decode, KV cache, test-time scaling). Cierra con el uso de LLMs en agentes: structured output, tool calling, context engineering, context rot, compaction y recursive language models.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Language model como probabilidad de secuencias, Temperature, top-p, top-k y beam search, Causal self-attention, Multi-head attention, Linear attention vs softmax attention, Pre-training, mid-training y post-training, RLVR (rewards verificables), Prefill vs decode y roofline model, KV cache, Speculative decoding, Test-time scaling y reasoning models, Constrained decoding y structured output, Context engineering y context rot, Recursive language models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Vr1NzH8bT44) | **Introducción y el stack de LLMs** | Se presenta la clase, las tres capas del stack (ingeniería, adaptación, aplicaciones), cómo se ubica este curso frente a CS336 y CS224N, y los objetivos y el temario del día. |
| [03:46](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=226s) | **Qué es un language model** | Se define un LM como la probabilidad de una secuencia de tokens factorizada token a token, y se discute si es generativo o discriminativo. |
| [07:34](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=454s) | **Sampling: greedy, top-p, top-k, temperature, beam search** | Se explica cómo se samplea el siguiente token, cómo la temperature reescala los logits y los trade-offs de cada estrategia de decodificación según la tarea. |
| [11:45](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=705s) | **Preguntas sobre sampling y tokenización** | Se responden dudas sobre temperature, tamaño del vocabulario, selección de beams, uso de temperature en RL y en reasoning models. |
| [15:59](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=959s) | **Arquitecturas: de N-gramas a Transformers** | Breve historia de arquitecturas de LM y presentación del transformer decoder-only: embeddings, positional embeddings y layer norm. |
| [19:12](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1152s) | **Self-attention paso a paso** | Se detalla el cálculo de queries, keys y values, la máscara causal, el softmax, la proyección y la conexión residual, con preguntas sobre la máscara y los positional embeddings. |
| [26:40](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1600s) | **Multi-head attention y bloque transformer** | Se extiende a multi-head attention, se agrega el feed-forward, se apilan bloques y se obtiene la predicción del siguiente token con el language modeling head. |
| [28:45](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1725s) | **Attention vs recurrencia y costo cuadrático** | Se compara la paralelización O(1) secuencial de los transformers con las RNNs y el costo O(n²) en la longitud del contexto. |
| [30:20](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=1820s) | **Linear attention y arquitecturas híbridas** | Se muestra cómo quitar el softmax permite un estado de memoria constante, su costo en tareas de contexto largo y los modelos híbridos como Kimi. |
| [35:01](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2101s) | **Por qué importa la arquitectura para agentes** | Se explica que conocer la arquitectura ayuda a elegir el modelo y diseñar el harness según las limitaciones de contexto largo. |
| [36:04](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2164s) | **Loss function y pre-training** | Se presenta la cross-entropy loss y el pipeline de datos de pre-training: extracción, filtrado, deduplicación y ejemplos como DCLM y The Pile. |
| [41:55](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2515s) | **Mezcla de datos y mid-training** | Se discute cómo mezclar fuentes de datos y cómo el mid-training sesga la distribución hacia los dominios objetivo. |
| [44:02](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2642s) | **Post-training: SFT, RLHF y RLVR** | Se cubren instruction fine-tuning, aprendizaje desde preferencias humanas y sus problemas, y el reinforcement learning con rewards verificables. |
| [47:36](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=2856s) | **Entrenamiento específico para agentes** | Se muestran entornos sintéticos de código con bugs generados y se responden preguntas sobre long-context, RL environments, calidad de datos y mid-training. |
| [52:55](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3175s) | **GPUs, roofline, prefill y decode** | Se explica la jerarquía de GPU, el modelo roofline, el prefill compute-bound, el decode memory-bound y el KV cache. |
| [57:16](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3436s) | **Speculative decoding** | Se muestra cómo un modelo chico propone tokens que el modelo grande verifica en paralelo para acelerar el decode. |
| [59:51](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3591s) | **Test-time scaling y reasoning models** | Se cubren chain-of-thought, modelos de razonamiento entrenados con RL, control del nivel de razonamiento, best-of-n y self-consistency. |
| [1:05:08](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=3908s) | **Structured output y tool calling** | Se presentan constrained decoding con máquinas de estados finitos, DSPy signatures, clasificadores y el formato de tool calls. |
| [1:10:24](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4224s) | **Context engineering y context rot** | Se enumera qué entra en el contexto de un agente y se muestra cómo el rendimiento cae con contextos largos (benchmark OOLONG). |
| [1:12:58](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4378s) | **Tips prácticos: bloat, retrieval, KV cache y evaluación** | Se recomiendan pocas tools, retrieval, agregar contexto secuencialmente para no invalidar el KV cache y evaluar empíricamente las decisiones. |
| [1:15:04](https://www.youtube.com/watch?v=Vr1NzH8bT44&t=4504s) | **Compaction y recursive language models** | Se discuten los riesgos de la compaction y la propuesta de recursive language models, donde el prompt es una variable manipulable por el modelo, más el cierre de la clase. |
