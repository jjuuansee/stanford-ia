# Lec. 3: Architectures, Hyperparameters

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 3 de 17 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=ptFiH_bHnJw)

## Resumen

Clase de Stanford CS336 que repasa las decisiones de arquitectura y hiperparámetros de los LLMs modernos desde un enfoque empírico, comparando lo que hicieron ~19 modelos recientes. Cubre pre-norm, RMSNorm, activaciones gated (SwiGLU), RoPE, proporciones de hiperparámetros, regularización, trucos de estabilidad (z-loss, QK norm) y variantes de attention como MQA/GQA y sliding window.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** pre-norm vs post-norm, RMSNorm, SwiGLU / gated linear units, RoPE, d_ff = 4x o 8/3 d_model, aspect ratio, weight decay y learning rate schedule, z-loss, QK norm, KV cache, MQA y GQA, sliding window attention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ptFiH_bHnJw) | **Introducción y recap del transformer** | Se presenta la lección, el transformer original frente a la variante moderna que se implementa en el assignment, y el enfoque de aprender de los ~19 modelos recientes. |
| [04:15](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=255s) | **Pre-norm vs post-norm y double norm** | Se explica por qué casi todos usan LayerNorm fuera del residual stream por estabilidad y gradientes, y la nueva variante con norm antes y después de los bloques. |
| [11:09](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=669s) | **RMSNorm y eliminación de bias** | RMSNorm reemplaza a LayerNorm por reducir memory movement aunque los flops sean pocos, y los modelos modernos omiten los términos de bias. |
| [19:29](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=1169s) | **Activaciones y unidades gated (GLU)** | Repaso de ReLU, GeLU, Swish y las variantes GeGLU/SwiGLU, con evidencia empírica de que los GLU rinden consistentemente mejor. |
| [28:50](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=1730s) | **Capas serie vs paralelas** | Se compara el bloque serial con el de attention y MLP en paralelo (GPT-J, PaLM) y se revisa la tabla de consenso entre modelos. |
| [32:27](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=1947s) | **Position embeddings y RoPE** | De sinusoidales y absolutos a RoPE, que rota queries y keys por bloques de 2 dimensiones para codificar solo posiciones relativas. |
| [40:56](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=2456s) | **Hiperparámetros: d_ff, heads y aspect ratio** | Reglas de thumb como d_ff = 4x (o 8/3x con GLU), dimensión por head constante y unos 128 hidden dims por layer, respaldadas por Kaplan et al. |
| [54:33](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=3273s) | **Tamaño de vocabulario** | Los vocabularios crecieron de 30-50k a 100-250k tokens por el uso multilingüe y en producción. |
| [56:40](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=3400s) | **Dropout y weight decay** | Se explica que el weight decay en pretraining no regulariza sino que mejora el training loss por su interacción con el learning rate schedule. |
| [1:01:25](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=3685s) | **Preguntas sobre hiperparámetros** | Se discute por qué cayó el dropout, el rol de vocabularios grandes en idiomas minoritarios y los modelos multimodales. |
| [1:05:06](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=3906s) | **Trucos de estabilidad: z-loss y QK norm** | Se estabilizan los dos softmax del transformer con z-loss en la salida y QK norm (o soft-capping) en attention. |
| [1:15:44](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=4544s) | **MQA/GQA y KV cache** | Se analiza la arithmetic intensity en inferencia con KV cache y cómo multi-query y grouped-query attention reducen el costo de memoria. |
| [1:24:09](https://www.youtube.com/watch?v=ptFiH_bHnJw&t=5049s) | **Sparse y sliding window attention** | Patrones de attention estructurados y la combinación moderna de un bloque full attention sin RoPE cada cuatro con bloques sliding window con RoPE. |
