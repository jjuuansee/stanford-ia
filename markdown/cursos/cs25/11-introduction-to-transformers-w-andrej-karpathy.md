# Introduction to Transformers w/ Andrej Karpathy

**CS25 — Transformers United** · Clase 11 de 50 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=XfpMkf4rD6E)

## Resumen

Karpathy presenta una introducción a los transformers: cómo surgieron desde la atención en traducción automática (2014) y el paper Attention Is All You Need (2017), y qué los hace tan útiles. Explica el mecanismo de self-attention como message passing sobre un grafo, recorre una implementación minimal de GPT (nanoGPT) y analiza por qué la arquitectura se volvió general para visión, audio, RL y otros dominios.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** self-attention, query, key y value, multi-head attention, cross-attention vs self-attention, cuello de botella del encoder, causal masking, positional encoding, nanoGPT y language modeling, encoder vs decoder (BERT, GPT, T5), in-context learning y meta-learning, Vision Transformer (ViT), expresividad, optimizabilidad y eficiencia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XfpMkf4rD6E) | **Presentación del curso y de los instructores** | Se presenta CS25 y sus objetivos, se hacen las presentaciones de los instructores y se describe qué se espera que aprendan los estudiantes. |
| [03:12](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=192s) | **Línea de tiempo de la atención y sus expectativas** | Se repasa la evolución desde RNNs y LSTMs hasta la explosión de los transformers en NLP, visión y biología, y se mencionan los problemas abiertos como memoria externa y secuencias largas. |
| [10:32](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=632s) | **De feature engineering a arquitecturas convergentes** | Karpathy contrasta el pipeline de visión clásico con SVMs y descriptores manuales con la llegada de las redes neuronales escaladas, que terminaron convergiendo en una misma arquitectura. |
| [15:11](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=911s) | **Modelos de lenguaje neuronales y seq2seq** | Se repasa el modelo de lenguaje de 2003 con MLP y el seq2seq de 2014 con encoder-decoder LSTM, junto con el problema del cuello de botella del encoder. |
| [18:22](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=1102s) | **Origen de la atención en traducción automática** | Se explica el paper de Bahdanau et al. (2014) que introdujo la soft attention para mirar al encoder durante la decodificación, con la anécdota del intercambio de email con Dzmitry y el origen del nombre 'attention'. |
| [20:25](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=1225s) | **Attention Is All You Need: qué se conservó** | Se describe cómo el paper de 2017 eliminó las RNNs y dejó solo atención, junto con residual connections, layer norms, multi-head attention y el factor 4x del MLP, que casi no cambiaron desde entonces. |
| [22:31](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=1351s) | **Atención como message passing sobre grafos** | Se interpreta la atención como comunicación de datos dependientes en un grafo dirigido, con queries, keys y values, y se explica la diferencia entre self-attention y cross-attention junto con preguntas de la audiencia sobre multi-head. |
| [30:58](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=1858s) | **nanoGPT: tokenización y batches de datos** | Se presenta nanoGPT, una implementación de 300 líneas que reproduce GPT-2, y se muestra cómo convertir texto en enteros y armar batches de bloques de contexto con inputs y targets desplazados. |
| [37:11](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=2231s) | **Bloques del transformer y causal self-attention** | Se recorre la clase GPT en PyTorch: embeddings de tokens y posiciones, bloques de atención causal con máscara triangular y MLP, y el LM head con cross entropy. |
| [45:36](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=2736s) | **Encoder, decoder y preguntas sobre autoregresión** | Se comparan modelos solo decoder (GPT), solo encoder (BERT) y encoder-decoder (T5), y se discuten alternativas como diffusion para texto y las graph neural networks, además de la inicialización con raíz de dimensión. |
| [52:28](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=3148s) | **Transformers aplicados a visión, audio, RL y AlphaFold** | Se muestra cómo ViT trocea imágenes en patches, Whisper usa espectrogramas, Decision Transformer trata RL como lenguaje y AlphaFold usa transformers, destacando su flexibilidad para combinar modalidades. |
| [55:33](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=3333s) | **Por qué funcionan: in-context learning y meta-learning** | Se analiza el paper de GPT-3 y la idea de que el transformer aprende dentro de sus activaciones a partir del prompt, lo que se parece a un gradient descent interno, y se presentan tres propiedades: expresividad, optimizabilidad y eficiencia. |
| [1:04:03](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=3843s) | **Multimodalidad, positional encodings y sesgos inductivos** | Se responde cómo combinar modalidades como radar o vehículo con tokens especiales y cómo los positional encodings aprendidos y los sesgos inductivos dependen de la cantidad de datos disponibles. |
| [1:08:53](https://www.youtube.com/watch?v=XfpMkf4rD6E&t=4133s) | **Memoria tipo scratch pad y cierre de la clase** | Se propone un scratch pad externo para ampliar la memoria más allá del contexto fijo, se comparan RNNs y transformers en cómputo, y se cierra con preguntas sobre nanoGPT y ChatGPT. |
