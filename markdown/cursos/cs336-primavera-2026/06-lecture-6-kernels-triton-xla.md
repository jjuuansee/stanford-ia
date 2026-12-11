# Lecture 6: Kernels, Triton, XLA

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 6 de 18 · 1 h 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=xnDHaNUvHBg)

## Resumen

Continuación de la clase sobre GPUs: se repasa la jerarquía de memoria y el modelo de programación (threads, thread blocks, grids) y cómo el hardware condiciona el rendimiento (warps, occupancy, bank conflicts, coalescing). Después se ve cómo hacer benchmarking y profiling en PyTorch, y se escriben kernels en Triton de dificultad creciente: GeLU, softmax, row sum y matmul con tiling.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Streaming Multiprocessors, thread blocks, warps, occupancy, bank conflicts, memory coalescing, benchmarking y profiling, kernel fusion, torch.compile, Triton, tiling, arithmetic intensity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xnDHaNUvHBg) | **Repaso de la jerarquía de memoria de la GPU** | Se recuerdan los SMs, registros, L1/shared memory, L2 y HBM, con su relación inversa entre tamaño y velocidad. |
| [03:00](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=180s) | **Modelo de programación: threads, blocks y grids** | Se explica por qué existen los thread blocks: permiten comunicar threads vía shared memory en operaciones como softmax o matmul. |
| [08:20](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=500s) | **Warps, divergencia y occupancy** | Se describen los warps de 32 threads, la control divergence, el cambio de warps para ocultar latencia y el cálculo de occupancy según registros. |
| [14:04](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=844s) | **Bank conflicts, coalescing y block occupancy** | Se ven los conflictos de bancos en shared memory, el coalescing de accesos a HBM y el problema de la última ola de thread blocks. |
| [19:23](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=1163s) | **Resumen y preguntas sobre bloques y SMs** | Se resume la brecha entre el modelo de programación y el hardware, y se responde si un SM puede compartirse entre bloques. |
| [21:59](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=1319s) | **Benchmarking: warm-up y sincronización** | Se muestra cómo medir bien tiempos con warm-up, CUDA events y synchronize, y cómo escala el matmul con el tamaño. |
| [26:15](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=1575s) | **Profiling con el profiler de PyTorch** | Se inspeccionan los kernels que PyTorch invoca por debajo para add y matmul, y qué dice su nombre sobre la implementación. |
| [30:00](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=1800s) | **GeLU: naive, built-in y torch.compile** | Se comparan tres implementaciones de GeLU y se explica que la versión naive es lenta por múltiples kernels y lecturas/escrituras a HBM, mientras que la compilada hace kernel fusion. |
| [36:48](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=2208s) | **Triton vs CUDA y primer kernel de GeLU** | Se presenta Triton, que piensa en bloques en vez de threads, y se escribe un kernel GeLU con program ID, offsets, máscara, load y store. |
| [50:37](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=3037s) | **Código PTX generado por el compilador** | Se mira el ensamblador PTX resultante, con thread coarsening, y se responde cómo se ocultan las esperas de memoria entre warps. |
| [57:32](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=3452s) | **Kernel de softmax con una fila por bloque** | Se implementa softmax donde cada fila cabe en un bloque, comparando con la versión naive y su exceso de lecturas y escrituras. |
| [1:05:30](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=3930s) | **Row sum con tiles cuando la fila no entra** | Se introduce el loop sobre tiles con un acumulador por thread para filas más grandes que el blocksize. |
| [1:12:00](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=4320s) | **Matmul: enfoque naive e idealizado** | Se analizan las lecturas redundantes del matmul naive y el problema de que las matrices no caben en shared memory. |
| [1:16:14](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=4574s) | **Matmul con tiling y fusión de ReLU** | Se explica el tiling para subir la arithmetic intensity y se recorre el kernel en Triton con strides, acumulador y no linealidad fusionada. |
| [1:22:06](https://www.youtube.com/watch?v=xnDHaNUvHBg&t=4926s) | **Cierre y preguntas sobre alternativas a Triton** | Se resume la clase y se discuten alternativas como ThunderKittens o CuTe y el procesamiento de tensores de alta dimensión. |
