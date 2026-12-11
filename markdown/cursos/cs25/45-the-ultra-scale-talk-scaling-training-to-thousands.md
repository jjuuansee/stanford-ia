# The Ultra-Scale Talk: Scaling Training to Thousands of GPUs

**CS25 — Transformers United** · Clase 45 de 50 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=I5BKi32IEa8)

## Resumen

Nouamane Tazi, de Hugging Face, explica cómo escalar el entrenamiento de modelos de gran tamaño a miles de GPUs, a partir del Ultra-Scale Playbook. Recorre los paralelismos principales (data, ZeRO/FSDP, tensor, sequence, pipeline, context y expert), con sus costos de memoria y comunicación, y cómo combinarlos en una misma malla.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Data parallelism, AllReduce y overlap con backward, ZeRO 1, 2 y 3, FSDP, Tensor parallelism, Sequence parallelism, Reduce-scatter y all-gather, Pipeline parallelism y pipeline bubble, Ring attention, Context parallelism, Expert parallelism (MoE), All-to-all y load balancing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=I5BKi32IEa8) | **Por qué escalar y límites de un solo GPU** | Se presenta la charla y la motivación de entrenar modelos de billones de parámetros, y se muestra por qué un solo GPU no alcanza en memoria ni en tiempo, introduciendo el gradient accumulation. |
| [05:55](https://www.youtube.com/watch?v=I5BKi32IEa8&t=355s) | **Data parallelism y overlap con AllReduce** | Se explica DP con AllReduce para sincronizar gradientes, cómo perfilar con torch.profiler y cómo solapar la comunicación con el cómputo usando buckets durante el backward. |
| [10:07](https://www.youtube.com/watch?v=I5BKi32IEa8&t=607s) | **ZeRO 1 y ZeRO 2: sharding de optimizer y gradientes** | Se muestra cómo shardear los estados del optimizador y luego los gradientes, reemplazando AllReduce por reduce-scatter y all-gather, y por qué optimizadores como Muon necesitan tensores completos. |
| [15:32](https://www.youtube.com/watch?v=I5BKi32IEa8&t=932s) | **ZeRO 3 y FSDP: sharding de parámetros y sus límites** | Se explica el sharding de parámetros con all-gather por capa y prefetch, las diferencias entre FSDP1 y FSDP2, y cuándo conviene HSDP o no usar más ZeRO del necesario. |
| [23:01](https://www.youtube.com/watch?v=I5BKi32IEa8&t=1381s) | **Tensor parallelism en matmuls y atención** | Se parten las matrices del MLP y de la atención por columnas, filas y cabezas, se explica el AllReduce necesario en forward y backward, y se discuten sus costos de comunicación y de sincronización de parámetros. |
| [31:54](https://www.youtube.com/watch?v=I5BKi32IEa8&t=1914s) | **Sequence parallelism y layer norms** | Se reemplaza el AllReduce de TP por reduce-scatter y all-gather a lo largo de la secuencia, lo que reduce activaciones y evita sincronizar a mano las layer norms. |
| [37:45](https://www.youtube.com/watch?v=I5BKi32IEa8&t=2265s) | **Combinar paralelismos en un mesh** | Se muestra que DP y TP son ortogonales y se arma una malla de process groups donde cada eje hace sus propias operaciones de comunicación. |
| [39:53](https://www.youtube.com/watch?v=I5BKi32IEa8&t=2393s) | **Pipeline parallelism y pipeline bubble** | Se comparan los schedules all-forward-all-backward, 1F1B y DualPipe para reducir el pipeline bubble, con el costo de guardar activaciones de varios micro-batches. |
| [45:35](https://www.youtube.com/watch?v=I5BKi32IEa8&t=2735s) | **Context parallelism y ring attention** | Se parte la secuencia entre GPUs para entrenar con contextos largos, intercambiando K y V en anillo con una idea similar al online softmax de Flash Attention. |
| [48:53](https://www.youtube.com/watch?v=I5BKi32IEa8&t=2933s) | **Expert parallelism, MoE y overlap con pipeline** | Se explica cómo distribuir expertos con all-to-all para dispatch y combine, los cuellos de botella de sincronización CPU-GPU y cómo solapar esas comunicaciones con el backward de otro batch. |
| [56:50](https://www.youtube.com/watch?v=I5BKi32IEa8&t=3410s) | **Preguntas: load balancing, convergencia y data loaders** | Se responde cómo balancear tokens entre expertos con loss auxiliar o bias sin pérdida, si los paralelismos cambian las scaling laws, cómo reducir el idle time con workers y cómo elegir la estrategia según el hardware. |
