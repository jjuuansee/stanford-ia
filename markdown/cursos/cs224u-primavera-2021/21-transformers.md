# Transformers

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 21 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=Nsc0Yluf2yc)

## Resumen

Segunda parte de la serie sobre representaciones contextuales de palabras, dedicada a la arquitectura transformer. Se explica cómo se combinan embeddings de palabras y posiciones, el mecanismo de self-attention (incluido multi-head), los bloques con feed-forward, residual connections y layer normalization, y cómo se apilan los bloques y se usa la máscara en el decoder.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Transformer, Self-attention, Embeddings posicionales, Producto punto escalado, Multi-head attention, Residual connection, Layer normalization, Dropout, Feed-forward layer, Apilado de bloques, Encoder-decoder, Máscara causal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Nsc0Yluf2yc) | **Introducción y embeddings de palabras y posiciones** | Se presenta el transformer como pieza central y se muestra cómo se suman los embeddings de palabras con los posicionales para formar la entrada del modelo. |
| [01:05](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=65s) | **Self-attention con productos punto escalados** | Se explica cómo cada posición atiende a las demás mediante productos punto normalizados por la raíz de dk, softmax y suma ponderada. |
| [02:43](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=163s) | **Conexiones residuales, dropout y normalización** | Se describe cómo la salida de atención se suma a la entrada original con dropout y luego pasa por layer normalization para ayudar a la optimización. |
| [03:16](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=196s) | **Capas feed-forward dentro del bloque** | Se muestra la red densa de dos capas con no linealidad aplicada tras la normalización, seguida de otra residual connection y normalización. |
| [04:20](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=260s) | **Resumen del bloque: atención seguida de feed-forward** | Se interpreta el bloque como una secuencia de atención y feed-forward repetida, con dropout y normalización intercalados como ayuda al entrenamiento. |
| [05:25](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=325s) | **El orden de las palabras solo vía posiciones** | Se aclara que la atención es simétrica entre posiciones, por lo que el orden de la secuencia solo se conserva por los embeddings posicionales. |
| [05:56](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=356s) | **Cálculo matricial y ejemplos trabajados de atención** | Se conecta la formulación vista con la versión matricial del paper y se remite a ejemplos detallados para verificar que dan los mismos valores. |
| [07:00](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=420s) | **Multi-head attention y concatenación de cabezas** | Se introducen parámetros aprendidos por cabeza para dar diversidad, reduciendo la dimensión a un tercio de dk y concatenando los resultados. |
| [09:03](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=543s) | **Apilado de bloques y hidden states en Hugging Face** | Se explica que un modelo usa muchos bloques apilados (12, 24 o más) y que los hidden states de salida de cada bloque se pueden obtener en Hugging Face. |
| [10:05](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=605s) | **Repaso del diagrama del paper de Vaswani** | Se relaciona el diagrama original con los componentes vistos: embeddings, atención, normalización, feed-forward y repetición por posición. |
| [11:07](https://www.youtube.com/watch?v=Nsc0Yluf2yc&t=667s) | **Encoder-decoder y máscara para generación** | Se describe cómo el decoder atiende a estados del encoder y, en generación, usa una máscara que impide atender a palabras futuras. |
