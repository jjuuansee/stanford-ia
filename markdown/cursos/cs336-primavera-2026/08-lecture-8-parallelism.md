# Lecture 8: Parallelism

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 8 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=6-cXp-aOmdg)

## Resumen

Clase sobre las estrategias de paralelismo para entrenar LLMs a gran escala: data parallel (ZeRO/FSDP), pipeline, tensor, sequence, expert y context parallel. Explica los tradeoffs de memoria, cómputo y comunicación según la topología de hardware (TPU vs GPU), y cierra con reglas prácticas y ejemplos de corridas reales (Llama 3, DeepSeek, Qwen 3).

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** data parallelism, ZeRO stages 1-3 / FSDP, optimizer state, overlap de comunicación y cómputo, pipeline parallel y bubble, zero bubble pipelining, tensor parallel, sequence parallel, activation memory, expert parallel (MoE), context parallel / ring attention, 3D/4D parallelism

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6-cXp-aOmdg) | **Introducción y por qué paralelizar** | Se plantean los dos cuellos de botella (cómputo y memoria), la diferencia entre comunicación intranode e internode y el repaso de collectives como all-reduce = reduce-scatter + all-gather. |
| [04:13](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=253s) | **Hardware: TPUs, GPUs y redes** | Se compara la red toroidal de los TPUs con el fat tree de las GPUs, los nuevos TPU8t/8i y el enfoque de fuerza bruta del Huawei Ascend. |
| [10:29](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=629s) | **Data parallelism y problema de memoria** | Se presenta el data parallel ingenuo y el desglose de memoria por parámetro, con el optimizer state como mayor costo. |
| [16:43](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=1003s) | **ZeRO stages 1 y 2** | Se shardean optimizer state y gradientes sin costo extra de comunicación gracias a la equivalencia entre all-reduce y reduce-scatter más all-gather. |
| [20:21](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=1221s) | **ZeRO stage 3 / FSDP y overlap** | Se shardean también los parámetros, juntándolos on demand por capa y ocultando la comunicación bajo el cómputo. |
| [28:08](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=1688s) | **Límites del data parallel y model parallelism** | Se explican el critical batch size y la memoria de activaciones como motivos para pasar a model parallelism, donde se comunican activaciones. |
| [31:49](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=1909s) | **Pipeline parallelism y bubbles** | Se cortan las capas entre GPUs, se analiza el bubble, el uso de micro-batches y el zero bubble pipelining que separa los pasos B y W del backward. |
| [39:43](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=2383s) | **Tensor parallelism** | Se parten las matmuls en columnas y filas con dualidad forward/backward, y se explica por qué solo conviene dentro de un nodo. |
| [44:53](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=2693s) | **Memoria de activaciones y sequence parallel** | Se calcula la memoria de activaciones (34·sbh), cómo la reduce tensor parallel y cómo sequence parallel y la recomputation completan el ahorro. |
| [53:25](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=3205s) | **Expert parallelism en MoEs** | Se discute por qué EP se prefiere sobre TP en MoEs, las librerías DeepEP y Hybrid EP, y el desacople de TP entre attention y MLPs. |
| [1:00:48](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=3648s) | **Context parallel y resumen de tradeoffs** | Se menciona ring attention y se arma la tabla comparativa de estrategias, sin ninguna dominante. |
| [1:03:58](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=3838s) | **Combinar estrategias: 3D/4D y reglas prácticas** | Se analiza con roofline cuándo la comunicación queda oculta y se da la receta: tensor/expert dentro del nodo, pipeline o FSDP para que entre el modelo, y data parallel para el resto. |
| [1:09:43](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=4183s) | **Evidencia de Megatron y recomputación** | Se revisan los resultados del paper de Megatron sobre cómo escalan las configuraciones y por qué la recomputation permite batches mayores y mejor utilización. |
| [1:12:22](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=4342s) | **Casos reales de entrenamiento** | Se muestran las configuraciones de Olmo, DeepSeek, Yi, Llama 3, Gemma 2, Mixtral, Nemotron y Qwen 3. |
| [1:19:13](https://www.youtube.com/watch?v=6-cXp-aOmdg&t=4753s) | **Conclusiones** | Se resume que reglas simples permiten combinar los paralelismos para usar casi todo el hardware, y se anticipa la clase de scaling laws. |
