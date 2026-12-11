# Guest Lecture: Dan Fu

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 18 de 18 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=9EEm4iMAF5s)

## Resumen

Dan Fu muestra cómo se ve un modelo de lenguaje desde el lado del inference: el recorrido de un token por un sistema de serving, con prefill, decode, KV cache y scheduling. Luego presenta dos proyectos de investigación inspirados en eso: Megakernels para acelerar el decode y Parcae, una arquitectura de loop transformer estabilizada. Cierra con preguntas sobre co-diseño de hardware y modelo.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Inference engine, Prefill vs decode, KV Cache, Continuous batching, Tensor parallelism y mixture of experts, Cache-aware prefill-decode disaggregation, Megakernels, ThunderKittens, Loop transformers, Parcae, Spectral radius, Scaling laws con recurrencia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9EEm4iMAF5s) | **Motivación: escala e inference como motor** | Se presenta el contexto de la revolución industrial de los LLMs, el crecimiento de escala y la idea de que el inference convierte electricidad en inteligencia. |
| [06:27](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=387s) | **Agenda y presentación de las organizaciones** | Se anticipa el plan de la charla: la vida de un token y dos proyectos de investigación, junto con una breve presentación de UCSD y Together. |
| [07:29](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=449s) | **Vida de un token: visión general** | Se recorre el pipeline de inference: scheduling, KV cache, paralelización entre GPUs y generación de tokens. |
| [09:38](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=578s) | **Tipos de workload y objetivos de latencia** | Se describen cómo varían las distribuciones de tokens de entrada y salida, los flujos agénticos multi-turno y los targets de tiempo según la aplicación. |
| [13:49](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=829s) | **Prefill vs decode y continuous batching** | Se explica que prefill es compute bound y decode es memory bandwidth bound, y cómo el continuous batching maneja muchos requests simultáneos. |
| [18:02](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=1082s) | **KV Cache y paralelismo del modelo** | Se cubre el prefix sharing en el KV cache, tensor parallelism, expert parallelism y la separación de prefill y decode en distintos chips como los de Groq y Cerebras. |
| [21:47](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=1307s) | **Bugs a gran escala en inference engines** | Se cuentan casos reales como NaNs en logits, tool calls mal procesados y un error off-by-one que hacía salir caracteres chinos. |
| [25:31](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=1531s) | **Jerarquía de memoria y offloading del KV cache** | Se discute el almacenamiento del KV cache en GPU, CPU DRAM y disco, su analogía con scheduling de sistemas operativos y políticas de evicción como LRU. |
| [29:45](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=1785s) | **NVL72, fault tolerance y contexto largo** | Se plantean los desafíos de repartir un modelo de un billón de parámetros en 72 GPUs, las fallas de hardware y el procesamiento de contextos de un millón de tokens. |
| [31:18](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=1878s) | **Cache-aware prefill-decode disaggregation** | Se presenta un router simple que separa requests nuevos de requests ya cacheados y logra hasta 40% más de velocidad de serving. |
| [33:54](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=2034s) | **Megakernels para acelerar el decode** | Se explica cómo fusionar todo el forward pass en un solo kernel elimina tiempos muertos de la GPU, solapa operaciones y alcanza cerca del 72% de utilización de ancho de banda con ThunderKittens. |
| [41:45](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=2505s) | **Parcae: loop transformers y su inestabilidad** | Se introduce la idea de repetir bloques del transformer para escalar flops sin sumar parámetros, y el problema de los loss spikes al entrenarlos. |
| [46:58](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=2818s) | **Estabilización con teoría de state space models** | Se modela el residual como un sistema dinámico, se identifica el spectral radius de la matriz A como causa de inestabilidad y se reparametrizan A y B para estabilizarlo. |
| [53:16](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=3196s) | **Resultados y scaling laws con recurrencia** | Parcae supera a otros loop models y a un transformer fuerte, y los scaling laws sugieren aumentar la recurrencia a medida que crece la data. |
| [59:40](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=3580s) | **Conclusión: innovación de full stack** | Se cierra remarcando que entender inference y kernels permite innovar en routing, kernels y arquitecturas. |
| [1:00:41](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=3641s) | **Preguntas: Parcae, inference y tradeoffs de Megakernels** | Se discute aplicar looping a modelos preentrenados, las ventajas de memoria en inference y el costo de ingeniería de escribir Megakernels. |
| [1:04:29](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=3869s) | **Preguntas: co-diseño de hardware y arquitectura** | Se conversa sobre cómo dimensionar modelos y cuantización según el hardware, looping vs más parámetros, y diferencias entre workloads agénticos y batch. |
| [1:10:15](https://www.youtube.com/watch?v=9EEm4iMAF5s&t=4215s) | **Preguntas: Megakernels con comunicación multi-GPU** | Se responde que se pueden fusionar llamadas NCCL y que casos como el kernel de mixture of experts de DeepSeek muestran el camino parcial. |
