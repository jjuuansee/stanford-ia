# Lecture 16: Basic Concept in RL, Policy Gradient

**CS229 — Machine Learning (Primavera 2026)** · Clase 15 de 17 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=hHC-SF3utxg)

## Resumen

Clase de CS229 que repasa variantes de attention para ahorrar memoria y cómputo (grouped query attention, sliding window attention, normalización de queries y keys) y explica mixture of experts. Después presenta cómo adaptar LLMs ya preentrenados con in-context learning, zero-shot y supervised fine tuning / instruction tuning. Nota: el título del video menciona RL y policy gradient, pero la transcripción no los cubre.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** KV cache, grouped query attention, multi-query attention, sliding window attention, normalización por raíz de dh, mixture of experts, routing y shared experts, in-context learning (few-shot), zero-shot, instruction tuning, supervised fine-tuning, negative log likelihood

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hHC-SF3utxg) | **Repaso de attention y multi-head** | Se repasan queries, keys, values, la máscara autoregresiva, la fórmula con softmax y el uso de múltiples hats. |
| [04:55](https://www.youtube.com/watch?v=hHC-SF3utxg&t=295s) | **KV cache y cuello de botella de memoria** | Se explica que guardar K y V ocupa mucha memoria de GPU, limita el batch size y deja el cómputo subutilizado. |
| [07:30](https://www.youtube.com/watch?v=hHC-SF3utxg&t=450s) | **Grouped query attention** | Se reduce el número de grupos de keys y values compartiéndolos entre varias queries, con la formalización matemática y el caso de multi-query attention. |
| [15:15](https://www.youtube.com/watch?v=hHC-SF3utxg&t=915s) | **Normalización del producto interno (raíz de dh)** | Se justifica heurísticamente dividir por raíz de dh para mantener la escala independiente de la dimensión. |
| [18:10](https://www.youtube.com/watch?v=hHC-SF3utxg&t=1090s) | **Preguntas sobre queries, grupos y orden** | Se discute por qué no se guardan las queries, cómo elegir tau y que el orden del mapeo no importa porque todo se aprende. |
| [25:58](https://www.youtube.com/watch?v=hHC-SF3utxg&t=1558s) | **Sliding window attention** | Se limita cada query a las últimas w posiciones para pasar de cómputo cuadrático a lineal, con el límite de olvido de l por w tokens. |
| [30:30](https://www.youtube.com/watch?v=hHC-SF3utxg&t=1830s) | **Normalizar queries y keys antes del producto** | Se aplica RMS norm a q y k antes del inner product para mantener la escala estable, como en algunos modelos open source. |
| [32:50](https://www.youtube.com/watch?v=hHC-SF3utxg&t=1970s) | **Mixture of experts: idea y motivación** | Se reemplaza el MLP grande por muchos expertos con activación parcial, separando parámetros totales de parámetros activos (ej. 30B-A3B). |
| [41:10](https://www.youtube.com/watch?v=hHC-SF3utxg&t=2470s) | **Routing, shared experts y balanceo de carga** | Se detalla el módulo de routing con top-k y pesos renormalizados, los shared experts y la regularización para uso uniforme de los expertos. |
| [49:20](https://www.youtube.com/watch?v=hHC-SF3utxg&t=2960s) | **Por qué MoE es más eficiente** | Se explica que MoE permite más parámetros con cómputo de inferencia acotado, haciendo viable un modelo de un trillón de parámetros. |
| [51:28](https://www.youtube.com/watch?v=hHC-SF3utxg&t=3088s) | **In-context learning y few-shot** | Se muestra cómo adaptar un LLM a una tarea concatenando ejemplos en el prompt sin actualizar parámetros, con ejemplos de suma y clasificación de emails. |
| [59:17](https://www.youtube.com/watch?v=hHC-SF3utxg&t=3557s) | **Zero-shot y su impacto en la industria** | Se describe el prompting solo con descripción de tarea, el hallazgo de GPT-3 y cómo cambia el despliegue de modelos en empresas. |
| [1:03:00](https://www.youtube.com/watch?v=hHC-SF3utxg&t=3780s) | **Propiedades emergentes y destilación** | Se discute cuán grande debe ser el modelo para estas capacidades y cómo la destilación las lleva a modelos chicos. |
| [1:04:30](https://www.youtube.com/watch?v=hHC-SF3utxg&t=3870s) | **Instruction tuning y supervised fine-tuning** | Se define la loss de negative log likelihood sobre las respuestas y se distingue instruction tuning como tipo de SFT. |
| [1:08:10](https://www.youtube.com/watch?v=hHC-SF3utxg&t=4090s) | **Preguntas sobre SFT, chain of thought y MoE** | Se discute el riesgo de imitar a los humanos, chain of thought generado por el modelo, cuándo se hace SFT y fine-tuning de subconjuntos de expertos. |
