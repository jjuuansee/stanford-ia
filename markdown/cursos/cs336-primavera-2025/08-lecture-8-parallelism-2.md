# Lecture 8: Parallelism 2

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 8 de 17 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=LHpr5ytssLo)

## Resumen

Segunda clase de sistemas: paralelismo entre múltiples GPUs. Se repasan las operaciones colectivas (all_reduce, reduce_scatter, all_gather), su implementación en NCCL y torch.distributed con benchmarks de ancho de banda, y luego se implementan desde cero versiones mínimas de data, tensor y pipeline parallelism sobre MLPs profundos. Cierra con Jax/Levanter, trade-offs de cómputo vs. comunicación y preguntas sobre hardware.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** operaciones colectivas, all_reduce, reduce_scatter + all_gather, NCCL, torch.distributed, NVLink / NVSwitch, world size y rank, ancho de banda (benchmarking), data parallelism (DDP), tensor parallelism, pipeline parallelism y micro-batches, Jax y sharding declarativo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LHpr5ytssLo) | **Repaso: jerarquía de memoria y comunicación** | Se plantea el objetivo de evitar cuellos de botella de transferencia de datos y se ordena la jerarquía desde L1 y HBM hasta NVLink y NVSwitch. |
| [03:15](https://www.youtube.com/watch?v=LHpr5ytssLo&t=195s) | **Plan de la clase** | Se anticipa que la clase baja a código los conceptos: bloques básicos (colectivas, NCCL, benchmarking) y luego entrenamiento distribuido. |
| [04:19](https://www.youtube.com/watch?v=LHpr5ytssLo&t=259s) | **Operaciones colectivas y terminología** | Se definen world size y rank, y se repasan broadcast, scatter, gather, reduce, all_gather, reduce_scatter y all_reduce. |
| [08:00](https://www.youtube.com/watch?v=LHpr5ytssLo&t=480s) | **Hardware: PCI-E, NVLink y NVSwitch** | Se compara la conexión clásica vía CPU y Ethernet con los enlaces directos de NVIDIA, con sus anchos de banda, y se inspecciona la topología real. |
| [13:17](https://www.youtube.com/watch?v=LHpr5ytssLo&t=797s) | **NCCL y torch.distributed** | Se explica cómo NCCL traduce las colectivas a paquetes y kernels CUDA, y cómo PyTorch las expone con backends como NCCL y gloo. |
| [15:57](https://www.youtube.com/watch?v=LHpr5ytssLo&t=957s) | **Ejemplos de colectivas en código** | Se corren all_reduce, reduce_scatter y all_gather con cuatro procesos y se verifica que reduce_scatter más all_gather equivale a all_reduce. |
| [24:05](https://www.youtube.com/watch?v=LHpr5ytssLo&t=1445s) | **Benchmark de ancho de banda** | Se miden all_reduce y reduce_scatter, calculando bytes transferidos y GB/s, y se discute por qué los resultados difieren. |
| [32:46](https://www.youtube.com/watch?v=LHpr5ytssLo&t=1966s) | **Data parallelism desde cero** | Se parte el batch entre ranks y se agrega un all_reduce de gradientes al SGD para que todos los parámetros queden sincronizados. |
| [40:20](https://www.youtube.com/watch?v=LHpr5ytssLo&t=2420s) | **Tensor parallelism** | Se parte el modelo por la dimensión oculta y se usa all_gather de las activaciones en cada capa, lo que exige interconexiones rápidas. |
| [46:15](https://www.youtube.com/watch?v=LHpr5ytssLo&t=2775s) | **Pipeline parallelism y micro-batches** | Se reparten capas entre ranks, se usan micro-batches y comunicación punto a punto send/receive para reducir las burbujas. |
| [49:58](https://www.youtube.com/watch?v=LHpr5ytssLo&t=2998s) | **Preguntas: overlap y sincronización** | Se discuten el solapamiento de comunicación y cómputo con envíos asíncronos, el orden de mensajes y el entrenamiento síncrono. |
| [56:49](https://www.youtube.com/watch?v=LHpr5ytssLo&t=3409s) | **Limitaciones y Jax como alternativa** | Se señalan las simplificaciones de las implementaciones y se muestra cómo Jax/Levanter define el sharding de forma declarativa. |
| [1:01:04](https://www.youtube.com/watch?v=LHpr5ytssLo&t=3664s) | **Resumen y trade-offs finales** | Se sintetiza que el paralelismo corta datos o modelo por alguna dimensión y que recomputar, almacenar o comunicar son compromisos permanentes. |
| [1:03:11](https://www.youtube.com/watch?v=LHpr5ytssLo&t=3791s) | **Preguntas: frameworks, hardware y entrenamiento continuo** | Se responde sobre batch norm, FSDP en PyTorch, activation checkpointing, hardware específico para transformers y continuar entrenando checkpoints. |
| [1:12:25](https://www.youtube.com/watch?v=LHpr5ytssLo&t=4345s) | **Preguntas: grafo de cómputo y colectivas en CPU/GPU** | Se aclara dónde vive el grafo de cómputo y que la CPU orquesta las colectivas lanzando kernels de NCCL. |
