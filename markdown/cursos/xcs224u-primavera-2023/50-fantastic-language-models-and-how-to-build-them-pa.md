# Fantastic Language Models and How to Build Them, Part 2

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 50 de 50 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=JVKtPZsiv4k)

## Resumen

La primera mitad de la clase repasa métricas de evaluación en information retrieval (success, reciprocal rank, precision, recall, average precision) y las arquitecturas de neural IR: cross-encoders, DPR, ColBERT y SPLADE, junto con sus costos de latencia e índice. La segunda mitad, a cargo de Sid, cubre la evolución del Transformer, los trucos de estabilidad del entrenamiento y las técnicas para escalar el entrenamiento en varias GPUs.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Métricas de ranking: success, reciprocal rank, precision, recall y average precision, Evaluación multidimensional: latencia, tamaño del índice y costo de hardware, Cross-encoders y negative log-likelihood del passage positivo, Dual encoders (DPR) y similitud por producto punto, ColBERT y MaxSim (late interaction), PLAID: optimización de latencia con centroides y cuantización, SPLADE: representaciones sparse sobre el vocabulario, Layer normalization y warmup del learning rate, Mixed precision y tensor cores, ZeRO redundancy y data parallelism, Gradient accumulation, Memoria de entrenamiento con Adam (aprox. 20 bytes por parámetro)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JVKtPZsiv4k) | **Métricas de ranking en information retrieval** | Se explican success, reciprocal rank, precision, recall y average precision, con ejemplos de cómo cambian con el valor de K. |
| [13:47](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=827s) | **Evaluación más allá de la accuracy** | Se discute cómo elegir la métrica según el costo de revisión y se comparan sistemas por latencia, tamaño de índice, RAM y costo, con la noción de frontera de Pareto. |
| [17:27](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=1047s) | **Cross-encoders para scoring de query y documento** | Se muestra cómo concatenar query y documento en un Transformer para obtener la máxima interacción, con su pérdida de clasificación, y su problema de escala al no poder precalcular documentos. |
| [21:08](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=1268s) | **Dense passage retriever (DPR) y dual encoders** | Se presentan encoders separados para query y documento que se comparan con producto punto, lo que permite indexar offline pero limita las interacciones entre tokens. |
| [26:27](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=1587s) | **ColBERT y late interaction con MaxSim** | Se explica cómo ColBERT compara representaciones a nivel de token con MaxSim, lo que da alineaciones semánticas intuitivas a costa de un índice grande. |
| [32:15](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=1935s) | **Optimización de ColBERT: reranking, centroides y PLAID** | Se describen las estrategias para usar ColBERT como reranker o end to end, con clustering por K-means y el framework PLAID que baja la latencia a unos 58 ms. |
| [37:28](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=2248s) | **SPLADE: representaciones sparse sobre el vocabulario** | Se explica cómo SPLADE proyecta cada término sobre todo el vocabulario para obtener vectores sparse semánticos, similares a TF-IDF pero aprendidos. |
| [40:40](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=2440s) | **Comparación de sistemas: costo, calidad y hardware** | Se revisan tablas de BM25, DPR, ColBERT y SPLADE mostrando el trade-off entre performance, latencia y precio del hardware. |
| [42:47](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=2567s) | **Datasets para IR y cierre de la parte de retrieval** | Se mencionan TREC, MS MARCO, BEIR, LoTTE y XOR TyDi para evaluación zero-shot y multilingüe, y se cierra con el traspaso a Sid. |
| [44:21](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=2661s) | **Evolución histórica hasta el bloque Transformer** | Sid recorre el paso de RNNs y CNNs (residual nets) al self-attention multi-cabeza, y explica por qué se necesita la no linealidad del MLP. |
| [46:32](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=2792s) | **Layer norm y warmup del learning rate** | Se explica que sin layer normalization las activaciones explotan, y que el warmup del learning rate, originado en el optimizador Noam, es necesario para estabilizar Adam con layer norm. |
| [53:29](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=3209s) | **Inestabilidad del entrenamiento y batches malos** | Se describe que los batches problemáticos rompen las corridas grandes, la práctica de rewind al checkpoint con otro orden de datos, y cómo se depuró mirando las normas de activación. |
| [1:00:48](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=3648s) | **Mejoras modernas: SwiGLU, RMSNorm y pre-norm** | Se listan los cambios que hoy usan modelos como LLaMA y PaLM: quitar los bias, SwiGLU como activación, pre-norm y RMSNorm, y se responde si aplican a fine-tuning. |
| [1:04:31](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=3871s) | **Entrenamiento a escala desde un solo GPU** | Sid cuenta su experiencia escalando modelos de 100 mil a 124 millones de parámetros y muestra el uso de gradient accumulation para simular batches grandes. |
| [1:08:53](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=4133s) | **Data parallelism con PyTorch y torchrun** | Se muestra un ejemplo con MNIST y DistributedSampler, DistributedDataParallel y torchrun para repartir el entrenamiento entre 8 o 16 GPUs. |
| [1:13:36](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=4416s) | **Memoria de entrenamiento y formatos float** | Se calcula la memoria estática con Adam (unos 20 bytes por parámetro) y se describen los formatos float32 y su rango y precisión. |
| [1:15:39](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=4539s) | **Mixed precision y tensor cores** | Se explica que entrenar en 16 bits reduce memoria y aprovecha los tensor cores para acelerar los matmul, manteniendo copias de 32 bits en el optimizador. |
| [1:18:45](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=4725s) | **ZeRO: particionar gradientes y estados del optimizador** | Se explica que ZeRO reparte gradientes y estados del optimizador entre dispositivos sin costo extra de comunicación, y que es clave para entrenar modelos de 1 a 10 mil millones de parámetros. |
| [1:20:18](https://www.youtube.com/watch?v=JVKtPZsiv4k&t=4818s) | **Cierre y fine-tuning eficiente con PEFT** | Sid cierra la clase recomendando la librería PEFT de Hugging Face para fine-tuning eficiente en parámetros. |
