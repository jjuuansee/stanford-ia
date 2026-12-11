# Lecture 12 – Subword Models

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 12 de 22 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=9oTHFx0Gg3Q)

## Resumen

La clase explica por qué, desde alrededor de 2015, muchos modelos de NLP dejaron de trabajar solo con palabras y pasaron a usar caracteres o piezas de palabras (subwords). Repasa la base lingüística de esa idea, ejemplos de traducción automática a nivel de caracteres e híbridos, el algoritmo Byte Pair Encoding y sus usos en Google NMT y BERT, y cierra con embeddings tipo FastText.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Subword models, Modelos a nivel de caracteres, Byte Pair Encoding (BPE), WordPiece y SentencePiece, Vocabulario abierto y palabras desconocidas (UNK), Morfemas y n-gramas de caracteres, Modelo híbrido palabra-caracter en NMT, Embeddings a partir de caracteres (CNN, highway, LSTM), FastText y n-gramas de caracteres, Traducción neuronal (seq2seq con atención), Perplejidad y modelado de lenguaje, Sistemas de escritura (fonémicos, silábicos, ideográficos)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9oTHFx0Gg3Q) | **Logística del Assignment 5 y políticas de TAs** | Se presenta el nuevo Assignment 5, basado en el 4, con más código y sin autograder público, y se explica la política de que los TAs no depuran el código de los alumnos. |
| [04:00](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=240s) | **Motivación: modelos más allá de las palabras** | Se explica que en 2014-2015 se asumía que el NLP profundo trabajaba sobre palabras, y que en los últimos años gran parte del trabajo influyente usa piezas de palabras o caracteres. |
| [06:27](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=387s) | **Niveles de la lingüística: fonética y fonemas** | Se describe la percepción categórica de sonidos continuos, con el ejemplo de voice onset time y las diferencias dialectales entre caught y cot. |
| [12:25](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=745s) | **Morfemas, n-gramas de caracteres y antecedentes** | Se explica que el morfema es la unidad mínima con significado y que los n-gramas de caracteres capturan bastante de ese significado, con el antecedente del modelo de Rumelhart y McClelland sobre el pasado de los verbos en inglés. |
| [15:33](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=933s) | **Escritura, espacios y vocabulario abierto** | Se muestran las variaciones entre idiomas en el uso de espacios, la aglutinación de palabras y los problemas que genera un vocabulario abierto, junto con la escritura informal de redes sociales. |
| [21:28](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=1288s) | **Por qué funcionan los modelos de caracteres** | Se presentan los dos enfoques posibles (palabras con representaciones desde caracteres o modelos puramente de caracteres) y se explica que RNN y CNN pueden componer significado a partir de secuencias de letras. |
| [24:33](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=1473s) | **Fonemas, silabarios e ideogramas en la escritura** | Se compara cómo cambia la unidad de caracter según el sistema de escritura: fonémico como el español, silábico como el coreano y el inuktitut, o ideográfico como el chino. |
| [28:08](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=1688s) | **Traducción a nivel de caracteres (inglés-checo)** | Se describe el trabajo de Luong y Manning, un NMT puramente a nivel de caracteres que iguala levemente a los modelos de palabras y maneja mejor nombres y palabras largas en checo, aunque es muy lento de entrenar. |
| [35:03](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=2103s) | **Comparaciones de modelos de caracteres en NMT** | Se revisan los trabajos de Lee, Cho y Hofmann y de Cherry et al., que muestran que los modelos de caracteres ganan en lenguajes morfológicamente ricos pero son más costosos al escalar. |
| [40:29](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=2429s) | **Byte Pair Encoding: algoritmo y origen** | Se explica BPE como algoritmo de compresión adaptado a NLP, que fusiona iterativamente los pares más frecuentes de símbolos hasta alcanzar un tamaño de vocabulario fijo. |
| [47:25](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=2845s) | **Word pieces en Google NMT y BERT** | Se explican las variantes WordPiece de Google, que optimiza la perplejidad de un modelo de lenguaje, y SentencePiece, que no requiere tokenizar en palabras, además del uso de piezas en BERT y el promedio de sus vectores. |
| [52:14](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=3134s) | **Embeddings de palabras construidos desde caracteres** | Se muestran modelos que generan vectores de palabra a partir de caracteres con convoluciones o BiLSTM, entrenados end-to-end mediante el gradiente del modelo de lenguaje. |
| [54:59](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=3299s) | **CNN, highway y LSTM para modelado de lenguaje** | Se describe una arquitectura apilada que pasa de caracteres a convoluciones, max pooling, highway networks y LSTM a nivel de palabra, y se analiza qué vecinos semánticos aprende con y sin highway. |
| [1:01:59](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=3719s) | **Arquitectura híbrida palabra-caracter y beam search** | Se presenta un NMT con vocabulario de 16.000 palabras que usa un LSTM de caracteres para generar palabras UNK, incluyendo cómo se calculan las pérdidas y el beam search en dos niveles. |
| [1:07:21](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=4041s) | **Resultados WMT 2015 y ejemplos de errores** | Se comparan las traducciones del sistema híbrido, el de palabras y el de caracteres en ejemplos concretos, y se discuten fallas como copias incorrectas o nombres traducidos mal. |
| [1:11:03](https://www.youtube.com/watch?v=9oTHFx0Gg3Q&t=4263s) | **FastText: embeddings con n-gramas de caracteres** | Se explica cómo FastText extiende skip-gram sumando vectores de n-gramas de caracteres, con mejoras en lenguajes morfológicamente ricos, y cierra la clase. |
