# Lecture 5 -  LLM Systems

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 5 de 8 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=25KIyaeI_Fg)

## Resumen

Clase de Stanford CME295 sobre sistemas para LLMs: cómo entrenar y servir modelos enormes con hardware limitado. Se ven flash attention para usar mejor la memoria de la GPU, las formas de paralelismo para entrenar en varias GPUs, y las optimizaciones de inferencia (KV cache, paged attention, GQA, MLA y speculative decoding).

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** GPU memory (HBM vs SRAM), flash attention, softmax iterativo, data parallelism y ZeRO, tensor parallelism, pipeline parallelism, expert parallelism, roofline model, KV cache, paged attention, GQA y MLA, speculative decoding

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=25KIyaeI_Fg) | **Motivación: LLMs a escala y GPUs** | Se explica por qué entrenar y servir LLMs exige hardware especializado y por qué las GPUs son buenas para multiplicar matrices. |
| [04:24](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=264s) | **Métricas de GPU y límite de memoria** | Se presentan FLOPs vs FLOPS, la datasheet de una H200 y una cuenta de servilleta que muestra que los parámetros no entran en una sola GPU. |
| [09:12](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=552s) | **HBM vs SRAM y el problema de attention** | Se describe la jerarquía de memoria de la GPU y por qué guardar la matriz n×n de attention en la HBM es costoso. |
| [14:37](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=877s) | **Softmax iterativo: numerador y denominador** | Se muestra que softmax(s)·v puede calcularse de forma iterativa acumulando numerador y denominador sin procesar la fila completa. |
| [27:10](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=1630s) | **Estabilidad numérica con máximo corriente** | Se introduce el rescaling con el máximo visto hasta el momento para evitar exponenciales enormes, con la fórmula de actualización. |
| [38:26](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=2306s) | **Flash attention: fusión y recomputación** | Se junta todo: se envían bloques de q, k y v a la SRAM, se recomputa en el backward pass y se aclara que el método es exacto. |
| [50:42](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=3042s) | **Entrenamiento: por qué hace falta más de una GPU** | Se repasa qué ocupa memoria al entrenar (parámetros, activaciones, gradientes, estados de Adam). |
| [54:26](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=3266s) | **Data parallelism y ZeRO** | Se divide el batch entre dispositivos y se hace sharding de optimizer states, gradientes y parámetros a costa de comunicación. |
| [1:00:19](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=3619s) | **Tensor y pipeline parallelism** | Se parten las operaciones matriciales por heads o filas entre GPUs y se reparten las capas en etapas, con el problema de los bubbles. |
| [1:04:01](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=3841s) | **Context y expert parallelism** | Se reparten queries entre dispositivos rotando keys y values, y se ubican los experts de MoE en distintas GPUs; se resume el trade-off de los cinco tipos de paralelismo. |
| [1:09:49](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=4189s) | **Inferencia: latencia, TTFT y TPOT** | Se compara prefill contra decoding autoregresivo, se definen TTFT, TPOT y TTLT y se mira el precio de tokens de entrada y salida. |
| [1:16:22](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=4582s) | **Arithmetic intensity y roofline model** | Se relacionan throughput de cómputo y ancho de banda de memoria para ver cuándo se está memory-bound o compute-bound en prefill y decode. |
| [1:22:46](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=4966s) | **KV cache y paged attention** | Se explica el KV cache y su efecto en el precio, y cómo paged attention evita la fragmentación de memoria con bloques de tamaño B. |
| [1:28:04](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=5284s) | **Reducir el KV cache: GQA y MLA** | Se comparan MHA, GQA y MQA y se presenta multi-latent attention, que guarda una única representación latente compartida por token. |
| [1:32:51](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=5571s) | **Speculative decoding y rejection sampling** | Un draft model propone k tokens que el target verifica en paralelo, con una regla de aceptación y rechazo con distribución residual. |
| [1:36:01](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=5761s) | **Prueba de que se recupera la distribución target** | Se demuestra con probabilidad total que el esquema reproduce exactamente la distribución del modelo target. |
| [1:44:18](https://www.youtube.com/watch?v=25KIyaeI_Fg&t=6258s) | **Alinear draft y target; cierre** | Se mencionan knowledge distillation y multi-token prediction para mejorar la aceptación, y se cierra respondiendo las dos preguntas de la clase. |
