# How · Learned to Stop Worrying and Love the Transformer

**CS25 — Transformers United** · Clase 21 de 50 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=1GbDTTK3aR4)

## Resumen

La charla de Stanford CS25 recorre la historia de la IA desde la conferencia de Dartmouth (1956) hasta el transformer: cómo las redes neuronales reemplazaron los pipelines de NLP, por qué la atención permitió paralelizar el procesamiento y qué mejoras (codificaciones posicionales, atención eficiente, FlashAttention) se consolidaron. Cierra con preguntas sobre LLMs, agentes y la motivación del ponente para fundar una startup.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** self-attention, seq2seq, LSTM y cuello de botella, embeddings de palabras, multi-head attention, positional encodings, pre-LayerNorm, FlashAttention, grouped-query attention, speculative decoding, in-context learning, scaling laws

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1GbDTTK3aR4) | **Dartmouth 1956 y la visión original de la IA** | Se repasan los objetivos de la conferencia de Dartmouth, la idea de un sistema único que simule la inteligencia y por qué los enfoques basados en reglas fracasaron. |
| [03:45](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=225s) | **Pipelines de traducción y auge de redes neuronales** | Se describe cómo los sistemas de traducción de 2009 eran cadenas de muchas etapas y cómo las redes neuronales, desde los modelos de lenguaje de Bengio, empezaron a reemplazarlas. |
| [06:55](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=415s) | **Embeddings de palabras y representaciones en contexto** | Se explica el paso de word2vec a representaciones que dependen del contexto y la formulación sequence-to-sequence como marco general para tareas de lenguaje. |
| [08:30](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=510s) | **Attention y límites de LSTM y seq2seq** | Se presenta attention como forma de resumir información según su contenido y se muestran las limitaciones de los LSTM: procesamiento secuencial, cuello de botella y falta de paralelismo. |
| [12:41](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=761s) | **Convoluciones, non-local means y self-attention** | Se comparan las convoluciones con la atención para capturar interacciones de largo alcance y se muestra cómo la atención basada en contenido aparece también en visión por computadora. |
| [18:57](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1137s) | **Arquitectura del transformer: Q, K, V y multi-head** | Se explica la formulación de self-attention con queries, keys y values, el escalado del producto punto, la máscara causal, multi-head attention y la diferencia entre post-LayerNorm y pre-LayerNorm. |
| [28:21](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1701s) | **Resultados en WMT e interpretabilidad de heads** | Se muestran los resultados de WMT, donde un modelo único supera a los ensambles previos, y se discuten los heads de atención interpretables y los induction heads en relación con el in-context learning. |
| [32:28](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1948s) | **Codificaciones posicionales: sinusoides, relativas y RoPE** | Se comparan las codificaciones posicionales absolutas, las relativas y la rotary embedding, que combina información absoluta con efectos relativos en la atención. |
| [36:42](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2202s) | **Demo de Music Transformer y atención relativa** | Se escuchan ejemplos de generación musical que muestran cómo la atención relativa captura motivos repetidos a lo largo de toda la pieza, mejor que el transformer vanilla. |
| [40:06](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2406s) | **Contexto largo: atención dispersa y recuperación** | Se revisan enfoques para secuencias largas como ventanas locales, atención dispersa estructurada y no estructurada, y el uso de retrieval como herramienta, como en el memorizing transformer. |
| [46:58](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2818s) | **Memoria GPU, FlashAttention, MQA/GQA y decodificación especulativa** | Se explica el cuello de botella de movimiento de memoria entre HBM y SRAM, el cálculo online del softmax en FlashAttention, las variantes multi-query y grouped-query, y la decodificación especulativa. |
| [54:20](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3260s) | **LLMs, escalado y el futuro de la arquitectura** | Se analiza cómo el preentrenamiento autosupervisado a gran escala permite resolver tareas por prompt y por qué las scaling laws del transformer siguen siendo difíciles de superar. |
| [59:09](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3549s) | **Herramientas, agentes y cuantización a pocos bits** | Se habla del uso de herramientas externas por parte de los modelos, de cómo el cómputo en inferencia podría mejorar el razonamiento y de la reducción de precisión a INT8 y FP8. |
| [1:02:17](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3737s) | **Startup del ponente y automatización de workflows** | El ponente cuenta que cofundó una startup para automatizar workflows de datos empresariales, aprovechando el feedback de los usuarios para mejorar los modelos. |
| [1:03:52](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3832s) | **Q&A: herramientas externas y decodificación paralela** | Se discute qué debe hacer el modelo y qué debe delegarse en herramientas, y por qué falló la generación no autorregresiva, ya que aprender el orden de generación es difícil. |
| [1:08:00](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4080s) | **Q&A: world models, generalización y modularidad** | Se debate si el lenguaje alcanza para aprender un modelo del mundo, si los LLM generalizan más allá de sus datos y si la modularidad y los mixture of experts ayudan a coordinar sistemas. |
| [1:16:31](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4591s) | **Q&A: espacio latente e independencia condicional** | Se analiza si un espacio latente permite generar salidas condicionalmente independientes, con el ejemplo de la cuantización vectorial y la distilación en traducción. |
| [1:19:07](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4747s) | **Motivación personal y valor de la interacción humano-IA** | El ponente explica por qué le interesa construir productos que generen un ciclo de feedback entre personas y modelos, y cierra con sus motivaciones personales. |
