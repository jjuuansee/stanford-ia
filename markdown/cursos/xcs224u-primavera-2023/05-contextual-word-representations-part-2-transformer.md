# Contextual Word Representations, Part 2: Transformer

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 5 de 50 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=yqV_YfBBtK0)

## Resumen

La clase explica la arquitectura del transformer a partir de un ejemplo sencillo ("The Rock rules"): embeddings de tokens más embeddings posicionales, y luego el bloque básico con self-attention, suma residual, layer normalization y capas feed forward. Después muestra la versión matricial y multi-head de la atención, cómo se apilan los bloques y cómo leer el diagrama del paper original, y cierra con una inspección de BERT base usando Hugging Face.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** token embeddings, positional embeddings, self-attention, producto punto y escalado por raíz de dk, softmax sobre scores de atención, conexiones residuales, dropout, layer normalization, feed forward con ReLU, multi-head attention, masked attention en el decoder, BERT base y Hugging Face

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yqV_YfBBtK0) | **Ejemplo de entrada con embeddings posicionales** | Se suman el embedding de cada token y su embedding de posición para obtener las primeras representaciones contextuales del modelo. |
| [01:38](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=98s) | **Origen de la atención y el paper Attention is All You Need** | Se explica por qué el paper propone eliminar las conexiones recurrentes y depender solo de la atención. |
| [02:40](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=160s) | **Atención por producto punto con escalado** | Se muestran los productos punto entre representaciones, la normalización por la raíz de dk y el softmax que genera los scores de atención. |
| [04:15](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=255s) | **Cálculo de la representación de atención** | Los scores ponderan las representaciones de entrada, y las conexiones densas entre posiciones son el único punto donde interactúan las columnas. |
| [05:20](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=320s) | **Suma residual, dropout y layer normalization** | Se suman las representaciones contextuales con la atención, se aplica dropout como regularización y luego layer normalization para estabilizar los valores. |
| [06:24](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=384s) | **Capas feed forward del bloque transformer** | Se describen las dos capas densas con ReLU, que contienen gran parte de los parámetros, y la posibilidad de expandir la dimensión interna antes de volver a dk. |
| [07:57](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=477s) | **Resumen del bloque: posición, atención y feed forward** | Se recapitula el ritmo del bloque y el hecho de que estos bloques se apilan para ganar poder de representación. |
| [08:59](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=539s) | **Forma matricial de la atención y código de verificación** | Se conecta el cálculo pieza por pieza con la versión matricial que aparece en la literatura y se propone código para comprobar que son equivalentes. |
| [10:01](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=601s) | **Multi-head attention con tres cabezas** | Se explica cómo cada cabeza tiene sus propias matrices de query, key y value, y cómo las salidas se reensamblan en la representación final. |
| [12:06](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=726s) | **Apilado de bloques y diversidad de cabezas** | Se resume que los transformers apilan decenas de bloques y que la atención multi-cabeza es la capa donde interactúan todas las posiciones. |
| [13:40](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=820s) | **Encoder, decoder y masked attention en el paper** | Se interpreta el diagrama original del paper, con el encoder repetido por posición y el decoder con masked attention para no mirar hacia el futuro, y las cabezas de salida según la tarea. |
| [15:45](https://www.youtube.com/watch?v=yqV_YfBBtK0&t=945s) | **Inspección de BERT base con Hugging Face** | Se recorre la estructura de BERT base: vocabulario de unos 30.000 tokens, embeddings de dimensión 768, 512 posiciones y feed forward que pasa de 768 a 3072. |
