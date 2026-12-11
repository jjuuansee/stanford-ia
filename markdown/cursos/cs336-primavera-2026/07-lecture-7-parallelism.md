# Lecture 7: Parallelism

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 7 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=SzpOcwdIL0Y)

## Resumen

Clase sobre cómo usar múltiples GPUs para entrenar modelos. Primero se explican las operaciones colectivas (all reduce, all gather, reduce scatter, all to all), el hardware de interconexión (NVLink, NVSwitch, InfiniBand, RDMA) y su uso en PyTorch con benchmarking de ancho de banda. Después se implementan data parallelism (DDP), tensor parallelism y pipeline parallelism sobre MLPs, y se comparan según el hardware.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** collective operations, all reduce, all gather, reduce scatter, all to all, NVLink y NVSwitch, InfiniBand, RDMA, NCCL, effective bandwidth, data parallelism (DDP), tensor parallelism, pipeline parallelism y bubbles, micro-batches, overlap de comunicación y cómputo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SzpOcwdIL0Y) | **De una GPU a múltiples GPUs** | Se extiende la jerarquía de memoria a multi-GPU y multi-nodo, y se explica por qué paralelizar: memoria insuficiente y velocidad, con el costo de comunicación. |
| [04:56](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=296s) | **Plan de la clase y operaciones colectivas básicas** | Se introducen ranks, world size y las primitivas broadcast, scatter, gather y reduce como calentamiento. |
| [12:21](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=741s) | **All gather, reduce scatter, all reduce y all to all** | Se definen las operaciones clave del entrenamiento distribuido, que all reduce equivale a reduce scatter más all gather, y el rol de all to all en MoE. |
| [21:42](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=1302s) | **Hardware: NVLink, NVSwitch, InfiniBand y RDMA** | Se describe la topología de conexión entre GPUs y nodos, los anchos de banda relativos, RDMA, NVL72 y RoCE. |
| [29:47](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=1787s) | **NCCL y preguntas sobre hardware** | NCCL traduce las colectivas a kernels de comunicación; se responden dudas sobre racks, RDMA y nodos con GPUs impares. |
| [36:20](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=2180s) | **Colectivas en torch.distributed** | Se recorre código con spawn, barriers y ejemplos de all reduce, reduce scatter y all gather, incluyendo ejecución async. |
| [46:29](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=2789s) | **Benchmarking del ancho de banda efectivo** | Se mide el tiempo de all reduce y reduce scatter y se calcula el effective bandwidth, independiente del world size y la topología. |
| [55:10](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=3310s) | **Data parallelism con DDP** | Se parte el batch entre ranks y se promedian los gradientes con all reduce tras el backward pass, manteniendo los parámetros sincronizados. |
| [1:02:42](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=3762s) | **Tensor parallelism por columnas** | Se parte cada capa entre ranks y se usa all gather de las activaciones en el forward (y reduce scatter en el backward). |
| [1:09:30](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=4170s) | **Pipeline parallelism y micro-batches** | Se reparten las capas entre ranks con send y receive, y se usan micro-batches para reducir los pipeline bubbles. |
| [1:14:30](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=4470s) | **Lo que falta y elección según hardware** | Se mencionan overlap de comunicación y cómputo, sequence y expert parallelism, y cómo combinar técnicas según el ancho de banda y el critical batch size. |
| [1:18:14](https://www.youtube.com/watch?v=SzpOcwdIL0Y&t=4694s) | **Compiladores, resumen y cierre** | Se contrasta el enfoque manual con el de compiladores/TPUs y se resumen las formas de paralelizar y el tradeoff entre recomputar, almacenar y mover datos. |
