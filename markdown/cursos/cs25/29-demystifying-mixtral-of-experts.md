# Demystifying Mixtral of Experts

**CS25 — Transformers United** · Clase 29 de 50 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=RcJ1YXHLv5o)

## Resumen

Albert Jiang, de Mistral AI, repasa la arquitectura densa de Mistral 7B y explica Mixtral 8x7B, un modelo Sparse Mixture of Experts que activa solo 2 de 8 expertos por token. Después desmiente mitos comunes, plantea problemas abiertos sobre balanceo de carga, compresión e interpretabilidad, y responde preguntas del público presencial y online.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Mixture of Experts (MoE), Sparse gating / router, Top-2 routing, Grouped-query attention (GQA), Sliding window attention, Rotary embeddings, Parámetros activos vs. totales, Balanceo de carga entre expertos, Especialización de expertos, Compresión de modelos MoE, Comunicación entre GPUs y nodos, Scaling laws

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RcJ1YXHLv5o) | **Presentación del speaker y agenda de la charla** | Emily presenta a Albert Jiang, de Mistral AI y Cambridge, y él anuncia el recorrido: arquitectura densa, MoE, interpretabilidad y preguntas. |
| [02:10](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=130s) | **Arquitectura densa de Mistral 7B con atención optimizada** | Se comparan multi-head, multi-query y grouped-query attention, se explica el sliding window attention y se recorre el código PyTorch de una capa transformer. |
| [07:02](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=422s) | **Capas Mixture of Experts: gating y top-2 routing** | Se explica el origen de MoE (Switch Transformers y el trabajo de 2017), cómo el router elige los dos mejores expertos con softmax y cómo se combina su salida en Mixtral 8x7B. |
| [10:14](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=614s) | **Mixtral frente a Llama 2: ganancia en conocimiento** | Se muestran benchmarks donde MoE mejora sobre todo en tareas de conocimiento como MMLU con pocos parámetros activos, y se plantea MoE-ficar también las capas de atención como pregunta abierta. |
| [13:58](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=838s) | **Mitos sobre MoE: expertos, parámetros y costo real** | Se aclara que hay 8 expertos por capa (32 en total), que el modelo tiene unos 47B parámetros con unos 13B activos, y que el costo de servir no es proporcional a los parámetros activos por la comunicación. |
| [16:40](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1000s) | **Problemas abiertos: balanceo de carga y compresión** | Se discute el desbalance de carga entre expertos en inferencia, con ideas como mixture of depth y routing dinámico, y la posibilidad de comprimir MoE por debajo de 4 GB según Tim Dettmers. |
| [18:46](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1126s) | **Interpretabilidad: ruteo por dominio, capa y token** | Se analiza qué expertos se activan según el dataset del Pile en distintas capas, la tendencia a repetir expertos en tokens consecutivos y ejemplos visuales de ruteo sobre código y aritmética. |
| [26:19](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1579s) | **Mitos de especialización y el experto 3 clave** | Se desmiente que los expertos se especialicen por dominios como medicina o código, y se cuenta el experimento de la comunidad que eliminó el experto 3 y colapsó el MMLU. |
| [28:58](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1738s) | **Conclusiones y presentación de Mistral AI** | Albert resume que MoE aporta conocimiento con buena eficiencia de inferencia, que la especialización es más compleja de lo que parece, y cierra invitando a sumarse a Mistral AI. |
| [30:00](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1800s) | **Preguntas presenciales: MoE vs. denso en edge y fine-tuning** | Se discute por qué en edge conviene un modelo denso por la memoria mientras MoE rinde en servidores con batch alto, y se responde sobre el fine-tuning de modelos abiertos frente a cerrados. |
| [36:49](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2209s) | **Eficiencia, paralelismo y comunicación entre GPUs** | Se explica de dónde viene la mejora de MoE (más capacidad sin más cómputo por token), cómo escala el costo de comunicación entre nodos y la diferencia con mixture of depths. |
| [41:31](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2491s) | **Preguntas online: adopción de MoE y modelos de dominio** | Se responde si otros modelos grandes usan MoE, si MoE puede superar a modelos especializados por dominio y si conviene variar el orden de las capas. |
| [46:55](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2815s) | **Entrenamiento de expertos y diseño pensado para inferencia** | Se aclara que los expertos se entrenan con datos similares, y se recomienda pensar la inferencia y hacer scaling laws antes de entrenar para lograr la mejor relación costo-rendimiento. |
| [50:07](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3007s) | **Memoria GPU, equivalencia densa y costos de serving** | Se estima la huella de memoria de 8x7B frente a 7B, se evalúa la regla de la media geométrica para comparar con modelos densos y se explica por qué MoE gana en throughput con batch alto pese a la comunicación. |
| [56:29](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3389s) | **Estructura de la capa, balanceo, RAG y modularidad** | Se confirma que cada capa es atención seguida de MoE, se habla del balanceo de carga en entrenamiento, de la compatibilidad de MoE con RAG y de reemplazar un experto por uno de dominio con reentrenamiento del gating. |
| [1:00:47](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3647s) | **Gradientes, costo de entrenamiento y modelos con muchos expertos** | Se explica que el ruteo es diferenciable de punta a punta, que entrenar cuesta algo similar a un modelo de 13B activos más comunicación, y que con 128 expertos el serving se vuelve mucho más difícil. |
