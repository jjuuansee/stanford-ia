# Lecture 2: PyTorch (einops)

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 2 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=kuYAsz7zspQ)

## Resumen

Clase de resource accounting en PyTorch: cómo se almacenan los tensors según su precisión, cómo contar FLOPs y memoria, y cuándo una operación está limitada por memoria o por cómputo. Se presenta einops, la fórmula de 6·N·D para el entrenamiento, el costo de gradientes y optimizer states, y técnicas para reducir memoria como gradient accumulation y activation checkpointing.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** float32 vs bf16 vs fp8/fp4, mixed precision training, einops (einsum, reduce, rearrange), FLOPs vs FLOP/s, MFU (Model FLOPs Utilization), arithmetic intensity, memory bound vs compute bound, roofline plot, 6 × parámetros × tokens, memoria del optimizer (AdaGrad/Adam), gradient accumulation, activation checkpointing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kuYAsz7zspQ) | **Novedades de Marin y motivación del curso** | Se comenta que la corrida de 1e23 FLOPs de Marin coincidió con el scaling law predicho, y se plantea el objetivo de maximizar la eficiencia computacional. |
| [02:00](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=120s) | **Cálculos de ejemplo: días de entrenamiento y memoria** | Se muestran cuentas de servilleta para estimar cuánto tarda entrenar un modelo de 70B y cuál es el modelo más grande que entra en una H100 con AdamW. |
| [03:47](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=227s) | **Mecánica, mindset e intuiciones de la clase** | Se explica que el foco es entender cómo funcionan los tensors en PyTorch y adoptar el hábito de pensar en el costo de cada línea de código. |
| [04:52](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=292s) | **Tensors y tipos de punto flotante** | Se presentan los tensors como bloque de construcción y se comparan float32, float16 y bfloat16 en memoria, dynamic range y resolución. |
| [11:21](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=681s) | **Mixed precision, fp8 y fp4** | Se explica la práctica de usar bf16 para parámetros y activaciones y fp32 para optimizer states, y se mencionan fp8 y nvfp4 con escalado por bloques. |
| [16:41](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=1001s) | **Cuantización y tensors en GPU** | Se aclara la diferencia entre entrenar y cuantizar a pocos bits, y se recuerda mover los tensors a GPU. |
| [18:15](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=1095s) | **einops: einsum, reduce y rearrange** | Se introduce la notación con dimensiones nombradas para multiplicaciones de matrices, reducciones y reordenamiento de dimensiones. |
| [27:19](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=1639s) | **Contando FLOPs de operaciones con tensors** | Se distingue FLOPs de FLOP/s y se deriva que una multiplicación de matrices cuesta 2·B·D·K FLOPs, es decir 2 por tokens por parámetros. |
| [34:41](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=2081s) | **Benchmarking y MFU** | Se explica cómo medir tiempos en GPU con sincronización y se define MFU como FLOPs reales sobre FLOPs prometidos. |
| [40:28](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=2428s) | **Arithmetic intensity: memory bound vs compute bound** | Se analiza ReLU, GELU, dot product, matriz-vector y matmul para ver cuáles están limitadas por ancho de banda de memoria y cuáles por cómputo. |
| [54:12](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=3252s) | **MFU bajo y roofline plots** | Se relaciona la baja MFU con los cuellos de botella de memoria y se visualiza la relación entre intensidad aritmética y rendimiento con un roofline plot. |
| [57:26](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=3446s) | **Modelo profundo y cómputo de gradientes** | Se arma un deep network de ejemplo y se cuentan los FLOPs del backward pass, que cuesta el doble del forward, llegando a 6·B·parámetros. |
| [1:07:01](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=4021s) | **Optimizer y uso de memoria** | Se implementa AdaGrad y se contabiliza la memoria de parámetros, activaciones, gradientes y optimizer states en fp32. |
| [1:12:30](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=4350s) | **Gradient accumulation y activation checkpointing** | Se presentan dos técnicas para reducir memoria: acumular gradientes en micro batches y recomputar activaciones, con el punto óptimo en raíz de L checkpoints. |
| [1:16:08](https://www.youtube.com/watch?v=kuYAsz7zspQ&t=4568s) | **Resumen y cierre** | Se repasan tensors, einops, la fórmula de 6·N·D, arithmetic intensity y las técnicas de reducción de memoria. |
