# Lecture 1 - Transformers

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 1 de 8 · 1 h 44 min · [Ver en YouTube](https://www.youtube.com/watch?v=114i2Kz-LZA)

## Resumen

Primera clase del curso CME295 de Stanford: tras la logística del curso, se recorre cómo se llegó a los transformers desde las RNNs, y se explican tokenización, embeddings (Word2vec), self-attention con queries, keys y values, y la arquitectura encoder-decoder del paper 'Attention is All You Need'. Cierra con un ejemplo paso a paso de traducción automática, incluyendo dimensiones, multi-head attention, masking y cross-attention.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** tokenización, Byte Pair Encoding (BPE), tokens especiales (BOS, EOS, padding), Word2vec, RNN y LSTM, long-range dependency, self-attention, queries, keys y values, positional embeddings, encoder-decoder, multi-head attention, masked self-attention y cross-attention, residual connections y layer normalization

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=114i2Kz-LZA) | **Presentación del curso y público objetivo** | Los instructores se presentan y explican qué cubre la clase, a quién le sirve y qué conocimientos previos se esperan. |
| [03:50](https://www.youtube.com/watch?v=114i2Kz-LZA&t=230s) | **Novedades, logística, exámenes y materiales** | Se detallan horarios, formato de las dos evaluaciones (midterm y final), grabaciones, libro, cheat sheet y canales de comunicación. |
| [11:39](https://www.youtube.com/watch?v=114i2Kz-LZA&t=699s) | **De los modelos por tarea a los transformers** | Repaso histórico: de las RNNs específicas por caso de uso en los 2010s al paper 'Attention is All You Need' (2017), ChatGPT y los agentes de código. |
| [16:54](https://www.youtube.com/watch?v=114i2Kz-LZA&t=1014s) | **Tokenización: palabras, caracteres y subwords** | Se comparan los tres niveles de tokenización con sus pros y contras, y se explica BPE como método de subwords más usado. |
| [31:47](https://www.youtube.com/watch?v=114i2Kz-LZA&t=1907s) | **Tokens especiales y tamaño de vocabulario** | Se presentan los tokens unknown, BOS, EOS y padding, y se discuten vocabularios de cientos de miles de tokens y tokenización multilingüe. |
| [37:38](https://www.youtube.com/watch?v=114i2Kz-LZA&t=2258s) | **One-hot encodings y Word2vec** | Se muestra por qué one-hot no captura similitud y cómo Word2vec aprende embeddings mediante una proxy task de predicción de palabras. |
| [45:45](https://www.youtube.com/watch?v=114i2Kz-LZA&t=2745s) | **Limitaciones de Word2vec y RNNs** | Se discuten el polisemia y el orden de palabras, y cómo las RNNs y LSTM introducen un hidden state pero sufren long-range dependency y entrenamiento lento. |
| [55:01](https://www.youtube.com/watch?v=114i2Kz-LZA&t=3301s) | **La idea de attention y self-attention** | Se introduce attention como conexión directa a tokens pasados y self-attention donde cada token se expresa como función de todos los demás. |
| [1:00:16](https://www.youtube.com/watch?v=114i2Kz-LZA&t=3616s) | **Queries, keys, values y fórmula matricial** | Se explica cómo se obtienen Q, K y V con matrices de proyección y se deriva en el pizarrón la fórmula softmax(QKᵀ/√d)V. |
| [1:09:35](https://www.youtube.com/watch?v=114i2Kz-LZA&t=4175s) | **Arquitectura transformer: encoder y decoder** | Se recorre el flujo de traducción: input embeddings, positional embeddings, self-attention, feedforward, decoder autoregresivo y cross-attention. |
| [1:21:52](https://www.youtube.com/watch?v=114i2Kz-LZA&t=4912s) | **Preguntas y trucos de entrenamiento** | Se explican residual connections, layer normalization, masked self-attention, multi-head attention, dropout y label smoothing. |
| [1:27:53](https://www.youtube.com/watch?v=114i2Kz-LZA&t=5273s) | **Ejemplo completo paso a paso con dimensiones** | Se recorre un ejemplo de traducción detallando embeddings, matrices Wq/Wk/Wv, dimensiones, multi-head, feedforward y N capas apiladas. |
| [1:37:27](https://www.youtube.com/watch?v=114i2Kz-LZA&t=5847s) | **Decoder, generación y preguntas finales** | Se explica la generación token a token con masked y cross-attention, qué hace clave al transformer y el cierre sobre lo que viene en el curso. |
