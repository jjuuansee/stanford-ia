# Transformers United: DL Models that have revolutionized NLP, CV, RL

**CS25 — Transformers United** · Clase 1 de 50 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=P127jhj-8-Y)

## Resumen

Clase introductoria del curso CS25 de Stanford sobre Transformers: presenta a los instructores y los objetivos del ciclo, y repasa cómo surgió el mecanismo de atención desde RNNs y LSTMs hasta la arquitectura de 2017. Después explica self-attention, multi-head attention, positional encodings, masking y la arquitectura encoder-decoder, y cierra con GPT, BERT y sus ventajas y limitaciones.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** self-attention, multi-head attention, query, key y value, scaled dot-product, positional encodings, masking, encoder-decoder, complejidad cuadrática, in-context learning, GPT (decoder-only), BERT (encoder-only), Masked Language Modeling

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=P127jhj-8-Y) | **Presentación del curso CS25 y objetivos** | Los instructores se presentan y explican que el curso trata sobre modelos de deep learning como los Transformers, y los tres objetivos de la charla. |
| [02:44](https://www.youtube.com/watch?v=P127jhj-8-Y&t=164s) | **Historia: de RNNs y LSTMs a la atención** | Se repasa la línea de tiempo desde RNNs, LSTMs y GRUs hasta el paper Attention is All you Need de 2017, junto con sus limitaciones para contexto largo. |
| [04:17](https://www.youtube.com/watch?v=P127jhj-8-Y&t=257s) | **Aplicaciones actuales y futuro de los Transformers** | Se muestran usos en AlphaFold, offline RL, generación de texto e imágenes, y se plantean los desafíos abiertos como la memoria externa y la complejidad de la atención. |
| [05:52](https://www.youtube.com/watch?v=P127jhj-8-Y&t=352s) | **Mecanismos de atención previos: soft, hard, global y local** | Se explican las variantes de atención antes de self-attention, como soft y hard attention sobre imágenes y global y local attention sobre secuencias, con sus costos y problemas de diferenciabilidad. |
| [07:59](https://www.youtube.com/watch?v=P127jhj-8-Y&t=479s) | **Self-attention: query, key, value y multi-head** | Se presenta self-attention como un problema de búsqueda y recuperación con queries, keys y values, la similitud scaled dot-product y multi-head attention, apoyado en una animación. |
| [11:41](https://www.youtube.com/watch?v=P127jhj-8-Y&t=701s) | **Positional encodings, no linealidades y masking** | Se explica por qué hacen falta los positional encodings para recuperar el orden, las capas no lineales (MLP) para aprender mapeos complejos y el masking para evitar la fuga de información del futuro. |
| [13:18](https://www.youtube.com/watch?v=P127jhj-8-Y&t=798s) | **Arquitectura encoder-decoder del paper de 2017** | Se describen los subcomponentes del encoder (self-attention, feed-forward, layer norm y residual connections) y del decoder, que suma la atención cruzada sobre la salida del encoder. |
| [15:55](https://www.youtube.com/watch?v=P127jhj-8-Y&t=955s) | **Ventajas y desventajas de los Transformers** | Se destacan el camino de longitud constante entre posiciones y la paralelización en GPUs, frente al costo cuadrático de la atención y los modelos como Big Bird, Linformer y Reformer que intentan reducirlo. |
| [18:04](https://www.youtube.com/watch?v=P127jhj-8-Y&t=1084s) | **GPT: decoder-only y in-context learning** | Se presenta GPT como modelo solo con decoder entrenado con language modeling, y la capacidad de in-context learning de GPT-3 para resolver tareas con pocos ejemplos sin actualizar gradientes. |
| [20:15](https://www.youtube.com/watch?v=P127jhj-8-Y&t=1215s) | **BERT: encoder-only y Masked Language Modeling** | Se explica BERT como modelo solo con encoder, entrenado con Masked Language Modeling y Next Sentence Prediction, y su fine-tuning con una capa de clasificación para tareas posteriores. |
| [21:54](https://www.youtube.com/watch?v=P127jhj-8-Y&t=1314s) | **Otros modelos y cierre de la charla** | Se mencionan variantes como ELECTRA y DeBERTa y se anticipa que el resto de la serie tratará otras modalidades y aplicaciones de los Transformers. |
