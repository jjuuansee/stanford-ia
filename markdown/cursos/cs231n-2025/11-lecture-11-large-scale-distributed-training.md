# Lecture 11: Large Scale Distributed Training

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 11 de 18 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=9MvD-XsowsE)

## Resumen

Clase de CS231n sobre entrenamiento distribuido a gran escala: cómo es el hardware (GPUs, tensor cores, clusters y TPUs) y cómo se reparte el cómputo entre miles de dispositivos. Se recorren data parallelism, FSDP/HSDP, activation checkpointing, context, pipeline y tensor parallelism, usando Llama3-405B como ejemplo y MFU como métrica guía.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** GPU H100 y tensor cores, jerarquía de memoria, clusters de GPUs, TPUs, data parallelism, FSDP / HSDP, activation checkpointing, pipeline parallelism, tensor parallelism, context parallelism, Model Flops Utilization (MFU), Llama3-405B

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9MvD-XsowsE) | **Introducción y Llama3 como ejemplo** | Se presenta el entrenamiento a gran escala como la nueva norma y por qué se usa Llama3-405B como caso, dado que los modelos cerrados ya no publican detalles. |
| [02:41](https://www.youtube.com/watch?v=9MvD-XsowsE&t=161s) | **Qué es una GPU y cómo está hecha por dentro** | Origen de las GPUs, el H100, la memoria HBM/L2/L1, los streaming multiprocessors y el binning. |
| [08:59](https://www.youtube.com/watch?v=9MvD-XsowsE&t=539s) | **Tensor cores y precisión mixta** | Los tensor cores hacen multiplicaciones de matrices en 16-bit con acumulación en 32-bit y concentran casi todo el throughput del dispositivo. |
| [11:37](https://www.youtube.com/watch?v=9MvD-XsowsE&t=697s) | **Crecimiento de 1000x en cómputo por GPU** | Evolución de teraflops desde la K40 hasta la B200 y por qué explica gran parte del avance del deep learning. |
| [14:44](https://www.youtube.com/watch?v=9MvD-XsowsE&t=884s) | **De una GPU a un cluster: servers, racks y pods** | Jerarquía de ancho de banda desde la GPU hasta el cluster de 24.576 GPUs de Llama3, con preguntas sobre espacio, tiempos y refrigeración. |
| [22:05](https://www.youtube.com/watch?v=9MvD-XsowsE&t=1325s) | **El data center como una supercomputadora y TPUs** | Se plantea pensar el cluster como una sola máquina y se comparan alternativas a NVIDIA: TPUs de Google, AMD y Trainium. |
| [26:18](https://www.youtube.com/watch?v=9MvD-XsowsE&t=1578s) | **Cinco ejes de paralelismo en transformers** | Se introduce la estrategia de dividir cómputo y solapar comunicación con cálculo, y los ejes de batch, layers, secuencia y dimensión. |
| [28:54](https://www.youtube.com/watch?v=9MvD-XsowsE&t=1734s) | **Data parallelism y all-reduce de gradientes** | Cada GPU procesa un minibatch distinto, se promedian los gradientes con all-reduce y se solapa la comunicación con el backward pass. |
| [39:16](https://www.youtube.com/watch?v=9MvD-XsowsE&t=2356s) | **Límite de memoria y FSDP** | Como cada GPU replica pesos y optimizer state, Fully Sharded Data Parallelism reparte los pesos entre GPUs con broadcast y prefetch por capa. |
| [48:40](https://www.youtube.com/watch?v=9MvD-XsowsE&t=2920s) | **Hybrid Sharded Data Parallelism (HSDP)** | Se combinan grupos FSDP con data parallelism entre grupos para aprovechar la topología de red y reducir comunicación. |
| [52:51](https://www.youtube.com/watch?v=9MvD-XsowsE&t=3171s) | **Activation checkpointing** | Se recalculan activaciones en el backward para ahorrar memoria, con el trade-off de cómputo y memoria según el número de checkpoints. |
| [55:30](https://www.youtube.com/watch?v=9MvD-XsowsE&t=3330s) | **Receta de escalado y MFU** | Qué estrategia usar según tamaño de modelo y cantidad de GPUs, y cómo MFU guía la optimización frente a HFU, con valores de Llama3. |
| [1:03:15](https://www.youtube.com/watch?v=9MvD-XsowsE&t=3795s) | **Context parallelism: ring y Ulysses attention** | División por la dimensión de secuencia, con el problema de attention resuelto por ring attention o paralelismo sobre heads. |
| [1:05:22](https://www.youtube.com/watch?v=9MvD-XsowsE&t=3922s) | **Pipeline parallelism y el bubble** | Dividir capas entre GPUs genera tiempos muertos que se reducen con microbatches intercalados. |
| [1:09:00](https://www.youtube.com/watch?v=9MvD-XsowsE&t=4140s) | **Tensor parallelism en el MLP** | Se parten las matrices de pesos en columnas y filas para evitar comunicación entre dos capas consecutivas del MLP. |
| [1:11:01](https://www.youtube.com/watch?v=9MvD-XsowsE&t=4261s) | **Paralelismo ND y conclusiones** | Se combinan los cuatro tipos de paralelismo como en Llama3 y se resumen los puntos clave con MFU como métrica guía. |
