# Lecture 14 – Transformers and Self-Attention

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 14 de 22 · 53 min · [Ver en YouTube](https://www.youtube.com/watch?v=5vcj8kSwBCY)

## Resumen

Charla de Ashish Vaswani y Anna Huang sobre self-attention como alternativa a las RNNs y las convoluciones para aprender representaciones de datos de longitud variable. Se presenta la arquitectura Transformer, su aplicación en traducción automática, generación de imágenes y música, y el uso de relative attention. El final cubre generación no autorregresiva y el auge del transfer learning con BERT y GPT.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** self-attention, multi-head attention, query, key y value, codificación posicional, máscara causal en el decoder, complejidad cuadrática frente a dimensión, conexiones residuales, relative attention, modelado autorregresivo de imágenes, non-local means, Music Transformer, decodificación no autorregresiva

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5vcj8kSwBCY) | **Presentación de los oradores y objetivo de la charla** | Se introducen Ashish Vaswani y Anna Huang, y se plantea que la charla busca mostrar por qué self-attention tiene buenos inductive biases para los datos. |
| [01:06](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=66s) | **Límites de las RNNs y alternativas convolucionales** | Se explica que las RNNs cuestan de paralelizar y comprimen la historia en un vector fijo, mientras que las convoluciones secuenciales permiten más paralelismo pero necesitan muchas capas para dependencias largas. |
| [06:23](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=383s) | **Atención como representación y sus propiedades** | Se define self-attention como recomputar cada posición como combinación ponderada de su entorno según similitud de contenido, con camino de longitud constante entre cualquier par de posiciones. |
| [10:05](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=605s) | **Arquitectura Transformer: encoder, decoder y posiciones** | Se describe el encoder con capas de self-attention y feed-forward con residuales, el decoder con máscara causal y encoder-decoder attention, y los position embeddings que mantienen el orden. |
| [12:41](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=761s) | **Cálculo de la atención y su costo computacional** | Se detalla el cálculo con proyecciones query, key y value, softmax y escalado, y se compara su costo cuadrático en la longitud con el costo cuadrático en la dimensión de RNNs y convoluciones. |
| [15:49](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=949s) | **Multi-head attention y su relación con convoluciones** | Se explica que varias cabezas de atención pueden capturar relaciones distintas (quién, qué, a quién) en paralelo, y que en el límite pueden simular una convolución. |
| [17:59](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1079s) | **Resultados en traducción automática y expresividad frente a SGD** | Se presentan los resultados de estado del arte en inglés-alemán e inglés-francés en WMT 2014 y se argumenta que la arquitectura es favorable para el entrenamiento con SGD más que por expresividad. |
| [19:32](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1172s) | **Importancia de las conexiones residuales y de la posición** | Se muestra que, sin residuales, la atención encoder-decoder pierde su patrón diagonal, lo que evidencia que los residuales transportan información posicional a todas las capas. |
| [21:06](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1266s) | **Self-similarity en imágenes y música** | Se argumenta que imágenes y música tienen patrones que se repiten a distintas escalas y distancias, lo que motiva usar self-attention para modelarlos. |
| [22:41](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1361s) | **Image Transformer y paralelo con non-local means** | Se plantea el modelado autorregresivo de imágenes con maximum likelihood, se conecta la atención con non-local means y se reemplazan palabras por píxeles o parches. |
| [26:18](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1578s) | **Rasterización por bloques y resultados en imágenes** | Se describen las dos rasterizaciones usadas para limitar la longitud de secuencia y se muestran resultados en perplexity, super-resolución y evaluación con humanos frente a trabajos previos. |
| [30:37](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=1837s) | **Música simbólica y Music Transformer** | Anna Huang presenta la representación MIDI de la música, compara RNN, Transformer y Music Transformer con ejemplos de continuación de motivos y muestra la atención sobre las notas. |
| [37:52](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=2272s) | **Relative attention y eficiencia de memoria** | Se explica cómo sumar un término que depende de la distancia relativa entre posiciones, y el truco de skewing que evita construir un tensor 3D grande y permite secuencias de miles de tokens. |
| [44:37](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=2677s) | **Relative attention en imágenes, grafos y message passing** | Se muestra que relative attention logra translational equivariance como las convoluciones y se conecta self-attention con las redes de message passing sobre grafos. |
| [49:20](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=2960s) | **Generación no autorregresiva y decodificación más rápida** | Se explica por qué la generación secuencial es lenta por la multimodalidad de las salidas y se revisan trabajos que hacen decisiones en espacio latente o refinamiento iterativo para paralelizar. |
| [51:29](https://www.youtube.com/watch?v=5vcj8kSwBCY&t=3089s) | **Transfer learning, escalado y variantes de Transformer** | Se mencionan GPT, BERT, Mesh-TensorFlow, Universal Transformers y Transformer-XL como extensiones de la idea, y se cierra con líneas abiertas sobre self-supervision y el costo cuadrático. |
