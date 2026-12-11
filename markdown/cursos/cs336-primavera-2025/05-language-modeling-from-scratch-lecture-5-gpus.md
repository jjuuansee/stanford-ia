# Language Modeling from Scratch · Lecture 5: GPUs

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 5 de 17 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=6OBtO9niT00)

## Resumen

Clase de CS336 sobre cómo funcionan las GPUs y qué las hace rápidas o lentas. Se explica la arquitectura (SMs, warps, jerarquía de memoria), el roofline model y los trucos para reducir accesos a memoria (precisión baja, fusion, recomputation, coalescing, tiling), y se aplica todo a FlashAttention con online softmax.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** SMs (streaming multiprocessors), warps y threads, jerarquía de memoria (HBM, L2, shared memory), roofline model, precisión mixta, kernel fusion, recomputation, memory coalescing, tiling, wave quantization, online softmax, FlashAttention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6OBtO9niT00) | **Introducción y objetivos de la clase** | Se presentan los objetivos: entender las GPUs, el misterio de las curvas de rendimiento de matmul y cómo se hacen algoritmos rápidos como FlashAttention. |
| [03:46](https://www.youtube.com/watch?v=6OBtO9niT00&t=226s) | **Por qué el hardware importa: scaling paralelo** | Del fin de Dennard scaling y el single-thread al parallel scaling como motor del progreso en deep learning. |
| [06:22](https://www.youtube.com/watch?v=6OBtO9niT00&t=382s) | **CPU vs GPU y anatomía de la GPU** | Se contrasta latencia contra throughput y se describen SMs, streaming processors y unidades de cómputo. |
| [10:37](https://www.youtube.com/watch?v=6OBtO9niT00&t=637s) | **Jerarquía de memoria física de la GPU** | Cuanto más cerca del SM, más rápida la memoria: shared memory/L1, L2 y HBM global con latencias muy distintas. |
| [13:17](https://www.youtube.com/watch?v=6OBtO9niT00&t=797s) | **Modelo de ejecución: blocks, warps y threads** | Los bloques se asignan a SMs, los threads se ejecutan en warps de 32 y se repasa el modelo lógico de memoria. |
| [16:22](https://www.youtube.com/watch?v=6OBtO9niT00&t=982s) | **TPUs y por qué las GPUs escalan** | Las TPUs son conceptualmente similares; se explica el éxito de las GPUs y el rol de los tensor cores en matmuls. |
| [22:08](https://www.youtube.com/watch?v=6OBtO9niT00&t=1328s) | **Compute crece más rápido que la memoria** | El cómputo escala mucho más rápido que el ancho de banda de memoria, así que la memoria es el cuello de botella. |
| [25:14](https://www.youtube.com/watch?v=6OBtO9niT00&t=1514s) | **Roofline model y divergencia de threads** | Se plantea el puzzle de la curva de matmul, el roofline (memory vs compute bound) y el costo de los condicionales en un warp. |
| [29:56](https://www.youtube.com/watch?v=6OBtO9niT00&t=1796s) | **Menor precisión y mixed precision** | Menos bits implican menos memoria a mover; se muestra el ejemplo de ReLU y matmul con acumulación en FP32. |
| [33:37](https://www.youtube.com/watch?v=6OBtO9niT00&t=2017s) | **Operator fusion** | Fusionar operaciones evita ir y venir a memoria global; ejemplo con sin/cos y torch.compile. |
| [37:18](https://www.youtube.com/watch?v=6OBtO9niT00&t=2238s) | **Recomputation para ahorrar memoria** | Recomputar activaciones en el backward pass cambia cómputo sobrante por menos accesos a memoria, con el ejemplo de tres sigmoids. |
| [41:28](https://www.youtube.com/watch?v=6OBtO9niT00&t=2488s) | **Memory coalescing y burst mode** | La DRAM devuelve bloques contiguos, así que acceder de forma alineada entre threads de un warp multiplica el throughput. |
| [46:47](https://www.youtube.com/watch?v=6OBtO9niT00&t=2807s) | **Tiling en multiplicación de matrices** | Cargar tiles a shared memory reduce las lecturas de memoria global por un factor T. |
| [53:03](https://www.youtube.com/watch?v=6OBtO9niT00&t=3183s) | **Discretización y alineación de tiles** | Tamaños de tile que no dividen la matriz o no alinean con burst sections desperdician SMs y accesos; hace falta padding. |
| [58:16](https://www.youtube.com/watch?v=6OBtO9niT00&t=3496s) | **Resolviendo el misterio de la curva de matmul** | Se explican las curvas por intensidad aritmética, divisibilidad de dimensiones y wave quantization con 108 SMs. |
| [1:03:31](https://www.youtube.com/watch?v=6OBtO9niT00&t=3811s) | **Resumen de trucos para reducir memoria** | Coalescing, fusion, tiling, recomputation y baja precisión como bolsa de trucos centrada en la memoria. |
| [1:04:33](https://www.youtube.com/watch?v=6OBtO9niT00&t=3873s) | **FlashAttention: tiling y online softmax** | Se aplica tiling y recomputation a attention, usando online softmax para evitar materializar la matriz n². |
| [1:12:58](https://www.youtube.com/watch?v=6OBtO9niT00&t=4378s) | **Backward pass y cierre** | El backward recomputa por tiles y se cierra con la idea de que el movimiento de memoria es el cuello de botella. |
