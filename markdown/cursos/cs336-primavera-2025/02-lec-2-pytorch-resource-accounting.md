# Lec. 2: Pytorch, Resource Accounting

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 2 de 17 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=msHyYioAyNE)

## Resumen

Clase introductoria de CS336 sobre los primitivos de PyTorch y el resource accounting (memoria y cómputo) para entrenar modelos. Se recorren tensores, tipos de punto flotante, FLOPs, MFU, el costo de forward y backward (6 × parámetros × tokens), inicialización, optimizadores, training loop y mixed precision, con cálculos de servilleta.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** napkin math, FLOPs, MFU, float32 / bf16 / FP8, tensors y strides, einops / einsum, backward pass (4× params), inicialización Xavier, AdaGrad, memoria de optimizer states, checkpointing, mixed precision

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=msHyYioAyNE) | **Motivación: cuentas de servilleta y eficiencia** | Se plantean preguntas como cuánto tarda entrenar un modelo de 70B en 15T tokens y cuál es el modelo más grande en 8 H100, para mostrar por qué importa contar recursos. |
| [05:00](https://www.youtube.com/watch?v=msHyYioAyNE&t=300s) | **Tensores y precisión numérica en memoria** | Se explica cuánta memoria ocupa un tensor según su dtype: float32, float16, bfloat16 y FP8, con sus rangos dinámicos y trade-offs. |
| [13:23](https://www.youtube.com/watch?v=msHyYioAyNE&t=803s) | **CPU vs GPU y movimiento de datos** | Los tensores viven por defecto en CPU y hay que moverlos a la GPU explícitamente, teniendo siempre presente dónde residen. |
| [17:36](https://www.youtube.com/watch?v=msHyYioAyNE&t=1056s) | **Strides, views y tensores contiguos** | Un tensor es un puntero a memoria con metadata de strides; las views no copian pero contiguous/reshape sí pueden copiar. |
| [23:00](https://www.youtube.com/watch?v=msHyYioAyNE&t=1380s) | **Operaciones elementwise y matmuls en batch** | Se repasan operaciones que crean tensores nuevos y cómo se aplican las multiplicaciones de matrices sobre dimensiones de batch y secuencia. |
| [25:00](https://www.youtube.com/watch?v=msHyYioAyNE&t=1500s) | **Einops: einsum, reduce y rearrange** | Se presenta la notación con dimensiones nombradas para evitar índices negativos confusos en einsum, reduce y rearrange. |
| [33:15](https://www.youtube.com/watch?v=msHyYioAyNE&t=1995s) | **Conteo de FLOPs y hardware** | Se distingue FLOPs de FLOP/s, se dan órdenes de magnitud de modelos y se comparan A100 y H100 según dtype. |
| [37:32](https://www.youtube.com/watch?v=msHyYioAyNE&t=2252s) | **FLOPs de un matmul y MFU** | Un matmul cuesta 2 × producto de las tres dimensiones; se mide tiempo real y se calcula el model FLOPs utilization frente a lo prometido. |
| [49:30](https://www.youtube.com/watch?v=msHyYioAyNE&t=2970s) | **Costo de gradientes: forward y backward** | En un modelo lineal de dos capas el forward cuesta 2 × datos × parámetros y el backward 4×, lo que da el 6× total. |
| [59:00](https://www.youtube.com/watch?v=msHyYioAyNE&t=3540s) | **Parámetros e inicialización** | Se construyen parámetros en PyTorch y se muestra por qué conviene escalar por 1/sqrt(input dim) (Xavier) para evitar inestabilidad. |
| [1:03:48](https://www.youtube.com/watch?v=msHyYioAyNE&t=3828s) | **Aleatoriedad y carga de datos** | Se recomienda fijar seeds por fuente de aleatoriedad y usar memmap para cargar datasets enormes bajo demanda. |
| [1:06:32](https://www.youtube.com/watch?v=msHyYioAyNE&t=3992s) | **Optimizadores: de SGD a AdaGrad** | Se repasan SGD, momentum, AdaGrad, RMSProp y Adam, y se implementa AdaGrad como subclase de optimizer con su estado. |
| [1:10:20](https://www.youtube.com/watch?v=msHyYioAyNE&t=4220s) | **Memoria total: parámetros, activaciones, gradientes** | Se suma la memoria de parámetros, activaciones, gradientes y optimizer states y se confirma que los FLOPs son 6 × tokens × parámetros. |
| [1:13:32](https://www.youtube.com/watch?v=msHyYioAyNE&t=4412s) | **Training loop y checkpointing** | Se muestra el loop típico y por qué guardar modelo, optimizer e iteración; se menciona activation checkpointing. |
| [1:15:43](https://www.youtube.com/watch?v=msHyYioAyNE&t=4543s) | **Mixed precision y cierre** | Se discuten los trade-offs de precisión, el uso de bf16/FP8 en forward y float32 en el resto, y la cuantización en inferencia. |
