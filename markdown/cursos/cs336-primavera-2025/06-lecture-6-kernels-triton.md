# Lecture 6: Kernels, Triton

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 6 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=E8Mju53VB00)

## Resumen

Clase de CS336 sobre cómo escribir código de alto rendimiento para GPUs. Se repasa la arquitectura de la GPU, se muestra cómo hacer benchmarking y profiling (PyTorch profiler y Nsight Systems), y se implementa GELU como kernel en CUDA/C++, en Triton y con torch.compile, comparando tiempos. Cierra con un kernel de softmax en Triton que opera sobre filas completas.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** kernel fusion, thread blocks y warps, arithmetic intensity, benchmarking con warm-up, torch.cuda.synchronize, PyTorch profiler, Nsight Systems, kernel CUDA en C++, Triton, PTX, torch.compile, softmax fused

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=E8Mju53VB00) | **Introducción y plan de la clase** | Se presenta el objetivo de escribir código de alto rendimiento para GPUs, el plan (benchmarking, profiling, kernels en CUDA, Triton y torch.compile) y novedades de las tareas 1 y 2. |
| [02:11](https://www.youtube.com/watch?v=E8Mju53VB00&t=131s) | **Repaso del modelo de ejecución de GPUs** | Se repasan SMs, jerarquía de memoria, thread blocks, warps, waves y la importancia de la arithmetic intensity y de los kernels memory-bound. |
| [06:52](https://www.youtube.com/watch?v=E8Mju53VB00&t=412s) | **Por qué hacer benchmarking y profiling** | Se insiste en medir antes de optimizar, porque la teoría tiene límites y el rendimiento real depende de librerías y hardware. |
| [08:27](https://www.youtube.com/watch?v=E8Mju53VB00&t=507s) | **Benchmarking: warm-up y synchronize** | Se escribe una función de benchmark con warm-up y torch.cuda.synchronize, y se miden matmuls y un MLP al escalar tamaño, pasos y capas. |
| [17:45](https://www.youtube.com/watch?v=E8Mju53VB00&t=1065s) | **Profiling con el profiler de PyTorch** | Se perfilan add, matmul, cdist, GELU y softmax para ver qué kernels de CUDA se lanzan por debajo, incluyendo el lanzamiento y la sincronización. |
| [32:15](https://www.youtube.com/watch?v=E8Mju53VB00&t=1935s) | **Nsight Systems: CPU vs GPU** | Se analiza un MLP con anotaciones NVTX y se ve que la CPU corre adelantada a la GPU, y que un print del loss fuerza sincronización. |
| [44:26](https://www.youtube.com/watch?v=E8Mju53VB00&t=2666s) | **Kernel fusion y GELU manual vs PyTorch** | Se compara un GELU escrito con operaciones sueltas (8 ms) contra el fused de PyTorch (1,1 ms) y se ve el costo de lanzar muchos kernels. |
| [48:05](https://www.youtube.com/watch?v=E8Mju53VB00&t=2885s) | **Escribiendo un kernel CUDA en C++** | Se recorre el wrapper y el kernel de GELU en C++, con cálculo del índice global, chequeo de límites y compilación inline desde Python. |
| [59:08](https://www.youtube.com/watch?v=E8Mju53VB00&t=3548s) | **Preguntas sobre contigüidad y block size** | Se responde por qué se exige memoria contigua, qué pasa con otros block sizes y por qué la versión manual es lenta. |
| [1:02:15](https://www.youtube.com/watch?v=E8Mju53VB00&t=3735s) | **Kernel de GELU en Triton** | Se escribe el mismo kernel en Triton pensando en bloques con operaciones vectorizadas, máscaras, load y store. |
| [1:07:59](https://www.youtube.com/watch?v=E8Mju53VB00&t=4079s) | **Inspeccionando el código PTX** | Se mira el PTX generado para ver registros, cargas de cuatro valores a la vez y operaciones de punto flotante, y se comparan los tiempos. |
| [1:11:45](https://www.youtube.com/watch?v=E8Mju53VB00&t=4305s) | **torch.compile y cuándo escribir kernels** | torch.compile genera Triton fusionado con rendimiento similar o mejor, y se discute cuándo vale la pena escribir kernels a mano. |
| [1:15:25](https://www.youtube.com/watch?v=E8Mju53VB00&t=4525s) | **Softmax en Triton con reducciones** | Se implementa softmax con un bloque por fila, restando el máximo, exponenciando y normalizando, y se comparan manual, compile, PyTorch y Triton. |
