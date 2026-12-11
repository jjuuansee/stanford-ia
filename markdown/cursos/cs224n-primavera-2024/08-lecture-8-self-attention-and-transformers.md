# Lecture 8 - Self-Attention and Transformers

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 8 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=LWMzyfvuehA)

## Resumen

Clase 8 del curso CS224N de Stanford (primavera 2024) sobre self-attention y Transformers. Se explica por qué las RNN/LSTM tienen problemas de distancia lineal y paralelización, cómo funciona la atención query-key-value y qué bloques hacen falta (embeddings posicionales, feed-forward, masking, residual connections y layer norm). Cierra con las variantes decoder/encoder/encoder-decoder y las limitaciones de costo cuadrático.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** self-attention, query-key-value, linear interaction distance, paralelización vs recurrencia, embeddings posicionales, masking del futuro, multi-head attention, scaled dot-product attention, residual connections, layer normalization, transformer decoder/encoder, cross-attention, complejidad cuadrática

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LWMzyfvuehA) | **Logística del curso y repaso de NLP previo** | Recordatorios sobre assignment 4, Colab, proyecto final y un repaso de bidireccionales LSTM con atención en traducción automática. |
| [03:54](https://www.youtube.com/watch?v=LWMzyfvuehA&t=234s) | **Límites de las RNN: distancia lineal y paralelización** | Se explica por qué las RNN cuestan con dependencias de largo alcance y por qué no se pueden paralelizar en el eje temporal. |
| [10:14](https://www.youtube.com/watch?v=LWMzyfvuehA&t=614s) | **Atención como lookup suave en clave-valor** | Se presenta la atención como una búsqueda difusa con query, keys y values, y se muestra el intuitivo ejemplo de 'learned'. |
| [15:03](https://www.youtube.com/watch?v=LWMzyfvuehA&t=903s) | **Self-attention matemático con Q, K y V** | Se formalizan las proyecciones Q, K y V sobre embeddings, los scores por softmax y la salida como suma ponderada de values. |
| [21:25](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1285s) | **Codificación de posiciones y limitaciones del bloque mínimo** | Se explica por qué self-attention no tiene orden, se comparan embeddings posicionales sinusoidales y aprendidos, y se suma el feed-forward para no-linealidades. |
| [33:03](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1983s) | **Masking para no mirar al futuro** | Se muestra cómo enmascarar scores con negativo infinito para modelos autorregresivos, y en qué casos no conviene usarlo (encoders). |
| [40:20](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2420s) | **Bloque mínimo de self-attention y su generalización** | Se resume la arquitectura mínima (embedding, posiciones, atención, feed-forward, masking) y se introduce el paso al Transformer completo. |
| [42:28](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2548s) | **Multi-head attention y su implementación matricial** | Se explica por qué conviene tener varias cabezas de atención, su costo equivalente y la forma vectorizada en GPU con reshape. |
| [56:48](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3408s) | **Scaled dot-product, residual connections y layer norm** | Se justifica la división por la raíz de la dimensión para estabilizar softmax y se describen residual connections y layer normalization. |
| [1:07:23](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4043s) | **Armado del Transformer decoder, encoder y encoder-decoder** | Se ensamblan los bloques, se explica el padding con masking, la diferencia entre encoder y decoder y el cross-attention. |
| [1:14:14](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4454s) | **Resultados, costo cuadrático y cierre** | Se discuten los resultados del paper original, las limitaciones de costo cuadrático y las variantes, y se anuncia la clase de pre-entrenamiento. |
