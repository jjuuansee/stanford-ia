# Lecture 3 - LLM training

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 3 de 8 · 1 h 44 min · [Ver en YouTube](https://www.youtube.com/watch?v=S3bCDcJhz4s)

## Resumen

Clase 3 de CME295 sobre cómo se entrena un LLM de punta a punta: preentrenamiento con next-token prediction, midtraining y entrenamiento de contexto largo, SFT (con LoRA), alineación con preferencias (reward modeling, RLHF, DPO), entrenamiento de modelos de razonamiento con recompensas verificables y on-policy distillation. Cierra con un caso práctico donde se recorren las etapas de entrenamiento de GLM-5.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** pretraining, next-token prediction, cross-entropy loss, teacher forcing, midtraining, long context (RoPE/YaRN), SFT, LoRA, reward model (Bradley-Terry), RLHF, DPO, reward hacking, GRPO y recompensas verificables, on-policy distillation, model collapse

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=S3bCDcJhz4s) | **Repaso de la clase 2** | Se recapitulan scaling laws, Chinchilla, mixture of experts y las mejoras al transformer como RoPE, sliding window y GQA. |
| [03:22](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=202s) | **Motivación del preentrenamiento y transfer learning** | Se pasa de entrenar un modelo por caso de uso a un único preentrenamiento que aprende sobre lenguaje y luego se especializa. |
| [05:28](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=328s) | **Next-token prediction y teacher forcing** | El modelo decoder-only se entrena prediciendo el siguiente token de forma paralela gracias al masked self-attention. |
| [10:12](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=612s) | **Cross-entropy loss y bits per byte** | Se deriva la loss de cross-entropy desde máxima verosimilitud y se explica la métrica bits per byte independiente del tokenizer. |
| [17:20](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=1040s) | **Datos de preentrenamiento y mezcla** | Se discuten fuentes de datos, repetición de tokens, calidad (DataComp-LM), mezclas de dominios y escala de trillones de tokens. |
| [22:12](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=1332s) | **Midtraining y entrenamiento de contexto largo** | Se explica el uso de datos de mayor calidad y la extensión del contexto ajustando las frecuencias de RoPE (YaRN) y sus desafíos. |
| [29:05](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=1745s) | **Knowledge cutoff y límites del modelo preentrenado** | Se señala que el conocimiento queda fijo en el tiempo y que el modelo solo autocompleta en vez de responder preguntas. |
| [31:44](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=1904s) | **Supervised Fine-Tuning (SFT)** | Se entrena con pares instrucción/respuesta calculando la loss solo sobre la respuesta para lograr comportamiento de asistente. |
| [38:38](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=2318s) | **Desafíos del SFT y LoRA** | Se tratan calidad y distribución de datos y LoRA como actualización de bajo rango eficiente en cómputo y almacenamiento. |
| [46:40](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=2800s) | **Preferencias humanas y reward modeling** | Se motiva la alineación con datos de preferencia pareados y se entrena un reward model con la formulación Bradley-Terry. |
| [1:01:40](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=3700s) | **RLHF y DPO** | Se explica la etapa de RL con reward model congelado y penalización respecto al modelo de referencia, y DPO como alternativa supervisada. |
| [1:12:24](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=4344s) | **Modelos de razonamiento y recompensas verificables** | Se explica cómo se entrena un modelo para producir reasoning chains usando RL con recompensas verificables y GRPO. |
| [1:23:19](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=4999s) | **On-policy distillation** | Se combinan la señal densa a nivel de token con generaciones del propio modelo usando un teacher que evalúa cada token. |
| [1:28:08](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=5288s) | **Caso GLM-5: preentrenamiento y model collapse** | Se recorre la curación de datos del preentrenamiento de GLM-5, el empaquetado de documentos y el riesgo de model collapse. |
| [1:35:56](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=5756s) | **Caso GLM-5: midtraining y SFT** | Se describen el midtraining para contexto largo, el best-fit packing y el SFT con reasoning y think tokens. |
| [1:40:11](https://www.youtube.com/watch?v=S3bCDcJhz4s&t=6011s) | **Caso GLM-5: RL y cierre** | Se presentan reasoning, agentic y general RL, la cross-stage distillation y reflexiones finales sobre destilación y harnesses. |
