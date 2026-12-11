# Lecture 5: GPUs, TPUs

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 5 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=izZba4UA7iY)

## Resumen

Clase de CS336 sobre cómo funcionan las GPUs y cómo hacer que los workloads de machine learning corran rápido. Se explica el modelo de hardware y programación (SMs, memory hierarchy, SIMT), se compara con las TPUs y se presentan seis trucos clave (control divergence, low precision, operator fusion, recomputation, memory coalescing y tiling). Todo se integra al final con FlashAttention y se explica el patrón de throughput de los matmuls.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** streaming multiprocessor (SM), memory hierarchy, SIMT y warps, tensor cores, TPU vs GPU, roofline model, low precision (FP8/FP4, MXFP8), operator fusion, recomputation, memory coalescing, tiling, wave quantization, FlashAttention, online softmax

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=izZba4UA7iY) | **Introducción y plan de la clase** | Se presenta la parte de sistemas del curso, el misterioso plot de throughput de matmuls que se va a explicar al final, los recursos recomendados y la estructura en tres partes. |
| [04:15](https://www.youtube.com/watch?v=izZba4UA7iY&t=255s) | **Por qué GPUs: del clock speed al paralelismo** | Fin del Dennard scaling y cómo el escalado paralelo de las GPUs impulsó el crecimiento exponencial de flops disponibles para entrenar LLMs. |
| [07:31](https://www.youtube.com/watch?v=izZba4UA7iY&t=451s) | **GPU vs CPU: latencia contra throughput** | Se contrasta la filosofía de la CPU (pocos cores, baja latencia) con la de la GPU (miles de cores livianos, alto throughput) y se describe el streaming multiprocessor. |
| [10:39](https://www.youtube.com/watch?v=izZba4UA7iY&t=639s) | **Jerarquía de memoria de la GPU** | Registros, L1/shared memory, L2 y global memory (HBM): sus latencias, ubicación física y por qué no se construye todo con SRAM. |
| [13:18](https://www.youtube.com/watch?v=izZba4UA7iY&t=798s) | **Modelo de ejecución: threads, blocks y warps** | El modelo SIMT, los bloques que corren en un SM con shared memory, los warps de 32 threads y los tipos de memoria accesibles desde el código. |
| [17:26](https://www.youtube.com/watch?v=izZba4UA7iY&t=1046s) | **TPUs como evolución convergente** | Similitudes y diferencias entre TPUs y GPUs: matrix multiply units, memoria, cantidad de unidades y el nombre confuso de tensor core. |
| [22:39](https://www.youtube.com/watch?v=izZba4UA7iY&t=1359s) | **Por qué funcionan las GPUs y el auge del matmul** | Escalabilidad y programación simple de las GPUs, aparición de los tensor cores en V100 y la brecha creciente entre compute y ancho de banda de memoria. |
| [27:21](https://www.youtube.com/watch?v=izZba4UA7iY&t=1641s) | **Preguntas sobre hardware e inferencia** | Respuestas sobre tensor cores previos a V100, L1 vs shared memory y chips especializados para prefill y decode en inferencia. |
| [29:57](https://www.youtube.com/watch?v=izZba4UA7iY&t=1797s) | **Roofline model y objetivo de la parte 2** | Se introduce el roofline model (zona memory-bound y compute-bound) y la necesidad de aumentar la intensidad aritmética con seis trucos. |
| [32:36](https://www.youtube.com/watch?v=izZba4UA7iY&t=1956s) | **Control divergence con condicionales** | En el modelo SIMT los threads ejecutan ambas ramas de un If, enmascarando los que no corresponden, lo que desperdicia cómputo. |
| [34:44](https://www.youtube.com/watch?v=izZba4UA7iY&t=2084s) | **Low precision: FP8, MXFP8 y FP4** | Reducir bits baja el movimiento de memoria; se explican mixed precision en matmuls, formatos FP8, scaling factors por bloques en MXFP8 y la necesidad de guardar copias transpuestas. |
| [44:18](https://www.youtube.com/watch?v=izZba4UA7iY&t=2658s) | **Preguntas sobre cuantización** | Qué operaciones conviene cuantizar, scaling factors, structured sparsity y enfoques actuales de quantization-aware training y post-training. |
| [47:27](https://www.youtube.com/watch?v=izZba4UA7iY&t=2847s) | **Operator fusion** | Fusionar operaciones en un solo kernel evita leer y escribir de global memory en cada paso; los compiladores como torch.compile lo hacen automáticamente en casos simples. |
| [50:01](https://www.youtube.com/watch?v=izZba4UA7iY&t=3001s) | **Recomputation en el backward pass** | Descartar activaciones y recomputarlas durante backpropagation reduce accesos a memoria (de 8 a 5 en el ejemplo) a cambio de más cómputo. |
| [52:39](https://www.youtube.com/watch?v=izZba4UA7iY&t=3159s) | **Memory coalescing y DRAM bursts** | La DRAM entrega datos en ráfagas contiguas, por lo que conviene que los threads de un warp lean posiciones contiguas, lo que depende del orden row-major. |
| [57:57](https://www.youtube.com/watch?v=izZba4UA7iY&t=3477s) | **Tiling de matrix multiply** | Cortar las matrices en tiles que se cargan a shared memory y se reutilizan reduce los accesos a global memory por un factor T. |
| [1:02:07](https://www.youtube.com/watch?v=izZba4UA7iY&t=3727s) | **Tamaños de tile, padding y alineación** | Los tiles interactúan con coalescing y el tamaño de las matrices; se explica max-autotune y el caso de nanoGPT con vocab padded a 50304. |
| [1:06:20](https://www.youtube.com/watch?v=izZba4UA7iY&t=3980s) | **Explicando el plot misterioso de matmuls** | Divisibilidad por 16/32, y la caída periódica por wave quantization cuando los tiles no entran en los 108 SMs de la A100; resumen de los trucos. |
| [1:10:05](https://www.youtube.com/watch?v=izZba4UA7iY&t=4205s) | **Preguntas sobre SRAM, tiles y wafer-scale** | Por qué no se reemplaza DRAM por SRAM, límites de la divisibilidad de tamaños y comentarios sobre chips wafer-scale. |
| [1:12:12](https://www.youtube.com/watch?v=izZba4UA7iY&t=4332s) | **FlashAttention: tiling y online softmax** | Se reconstruye FlashAttention combinando matmuls con tiling, un softmax calculado en forma online por tiles, fusión de kernels y recomputation en el backward. |
| [1:17:28](https://www.youtube.com/watch?v=izZba4UA7iY&t=4648s) | **Conclusiones** | Hay que entender el hardware hasta el detalle, priorizar matmuls, pensar en el movimiento de datos y diseñar arquitecturas conscientes del hardware. |
