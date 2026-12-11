# Lecture 1 - Transformer

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 1 de 9 · 1 h 41 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ub3GoFaUcds)

## Resumen

Primera clase del curso CME295 de Stanford: presenta la logística del curso y repasa las tareas de NLP, la tokenización y las representaciones de tokens (one-hot, Word2vec). Luego recorre RNNs y LSTMs con su problema de vanishing gradient, introduce attention y detalla la arquitectura Transformer (encoder-decoder, multi-head attention, label smoothing) con un ejemplo de traducción paso a paso.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** tokenización, one-hot encoding, cosine similarity, Word2vec, RNN y LSTM, vanishing gradient, self-attention, query, key y value, multi-head attention, encoder-decoder, position embeddings, label smoothing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ub3GoFaUcds) | **Presentación de los profesores y del curso** | Los instructores cuentan su trayectoria, por qué dan la clase y qué se puede esperar de ella. |
| [03:14](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=194s) | **Prerrequisitos, evaluación y materiales** | Se detallan los prerrequisitos, el formato de exámenes (midterm y final al 50%), el libro de texto y las preguntas de logística. |
| [10:46](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=646s) | **Tipos de tareas de NLP y métricas** | Se clasifican las tareas de NLP en clasificación, multi-clasificación y generación, con sus métricas (F1, BLEU, ROUGE, perplexity). |
| [20:46](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=1246s) | **Breve historia de los LLMs** | Un repaso de hitos desde los modelos de los '80 y los LSTM hasta Word2vec, el Transformer de 2017 y el escalado actual. |
| [22:53](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=1373s) | **Tokenización: palabra, subword y carácter** | Se comparan las formas de dividir el texto en tokens, con sus pros y contras, incluyendo el problema de out-of-vocabulary. |
| [30:21](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=1821s) | **One-hot encoding y cosine similarity** | Se muestra por qué el one-hot no sirve para representar tokens y se introduce la similitud coseno. |
| [37:49](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=2269s) | **Word2vec y proxy tasks para embeddings** | Se explica cómo aprender embeddings con una tarea proxy (CBOW y skip-gram) usando una red simple y backpropagation. |
| [53:17](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=3197s) | **RNNs y LSTMs** | Se presentan las redes recurrentes para representar secuencias y su uso en cada tipo de tarea. |
| [1:00:45](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=3645s) | **Vanishing gradient y límites de las RNN** | Se explica por qué las RNN olvidan información lejana y son lentas de entrenar, y se recapitula la representación de texto. |
| [1:04:22](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=3862s) | **Idea de attention y self-attention** | Se introduce attention como conexión directa a todo el texto, el paper de 2017 y la terminología query, key y value. |
| [1:13:48](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=4428s) | **Arquitectura encoder-decoder del Transformer** | Se describe el flujo del Transformer para traducción: self-attention, cross-attention, masked attention, feedforward y position encodings. |
| [1:23:24](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=5004s) | **Multi-head attention y label smoothing** | Se aclara qué son los heads y se presenta label smoothing como truco de entrenamiento del paper original. |
| [1:29:21](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=5361s) | **Ejemplo end-to-end: inputs y encoder** | Se recorre paso a paso tokenización, embeddings con posición y el cálculo de self-attention con Q, K, V y multi-head. |
| [1:38:27](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=5907s) | **Decoder y generación del siguiente token** | Se explica la pila de decoders, el arranque con BOS, la cross-attention, la proyección lineal con softmax y el corte con EOS. |
