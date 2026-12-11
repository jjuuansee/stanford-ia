# Lecture 14 – Contextual Vectors

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 14 de 15 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=lzBB7xoZ3Q8)

## Resumen

La clase arranca con el costo ambiental del hyperparameter tuning intensivo y después presenta la motivación para usar representaciones contextuales de palabras, con ejemplos de polisemia y del sesgo inductivo de distintas arquitecturas. Luego explica ELMo, el Transformer y BERT (self-attention, positional encodings, masked language modeling). Cierra con Cindy Wang, que muestra cómo representar textos largos con baselines de composición y Doc2vec.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** contextual word representations, polisemia y vectores estáticos, sesgo inductivo de las arquitecturas, atención global con producto punto, positional encodings sinusoidales, ELMo: biLM y pesos por tarea, self-attention y multi-head attention, BERT: masked language modeling y NSP, tokenización por subpalabras (WordPiece), representación de documentos largos, Doc2vec, fine-tuning de modelos preentrenados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lzBB7xoZ3Q8) | **Costo ambiental del hyperparameter tuning intensivo** | Se comentan las emisiones de CO2 del entrenamiento y del tuning de hiperparámetros, tomando como ejemplo un paper de UMass. |
| [02:40](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=160s) | **Plan de la clase y motivación lingüística** | Se presenta la agenda y se argumenta con ejemplos de break y crane que el sentido de una palabra depende de su contexto, lo que hace insuficientes los vectores estáticos. |
| [09:03](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=543s) | **Sesgo inductivo de las arquitecturas para el lenguaje** | Se compara cómo GloVe con suma, árboles sintácticos, RNN bidireccionales y atención varían en su sesgo, y se ubica a BERT como el menos sesgado. |
| [14:54](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=894s) | **Repaso de atención y modelado de subpalabras** | Se recuerda la atención global con producto punto del ejemplo de NLI y se introducen las representaciones a nivel de caracteres con filtros convolucionales y max pooling. |
| [19:07](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=1147s) | **Positional encodings y orden de las palabras** | Se explica cómo sumar codificaciones posicionales sinusoidales a los embeddings de palabras, con preguntas sobre suma frente a concatenación. |
| [23:19](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=1399s) | **ELMo: modelos de lenguaje bidireccionales** | Se describe ELMo con dos LSTM (forward y backward) entrenadas como modelos de lenguaje, la concatenación de estados, los pesos aprendidos por tarea y las highway layers. |
| [32:44](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=1964s) | **Arquitectura del Transformer: bloques y multi-head attention** | Se construye el bloque del Transformer con self-attention, conexiones residuales, layer normalization, feed-forward y multi-head attention, y se compara con el diagrama del paper. |
| [44:05](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=2645s) | **BERT: masked language modeling y fine-tuning** | Se explica BERT como encoder bidireccional entrenado con masked language modeling y next sentence prediction, con el token CLS como resumen para clasificación. |
| [53:01](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=3181s) | **Uso de representaciones contextuales en proyectos** | Se presenta el notebook para integrar ELMo y BERT en proyectos propios, con el ejemplo de sentimiento SST y una discusión sobre próximos desafíos. |
| [56:44](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=3404s) | **Representación de textos largos: motivación y tareas** | Cindy presenta tareas como clasificación de documentos, clustering, reading comprehension (NewsQA) y summarization, que requieren vectores para textos largos. |
| [59:58](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=3598s) | **Baselines para componer vectores de documentos** | Se revisan promediar o hacer max pooling de vectores de palabras, usar parsing y usar RNN, junto con sus limitaciones de orden y de vanishing gradient. |
| [1:04:17](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=3857s) | **Doc2vec: vectores de documento y de palabra** | Se explica Doc2vec como extensión de word2vec que entrena una matriz de documentos junto con la de palabras, usando el ID del documento como memoria del contexto. |
| [1:10:02](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=4202s) | **Inferencia en Doc2vec y recursos prácticos** | Se describe cómo obtener el vector de un documento nuevo fijando las palabras y reentrenando, y se recomiendan gensim y flair. |
| [1:12:41](https://www.youtube.com/watch?v=lzBB7xoZ3Q8&t=4361s) | **Transformers para documentos largos y cierre** | Se discute usar BERT para documentos largos, sus límites de 512 tokens y el costo de cómputo, y cierra la sesión con agradecimientos. |
