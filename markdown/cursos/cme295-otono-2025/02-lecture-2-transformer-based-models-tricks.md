# Lecture 2 - Transformer-Based Models & Tricks

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 2 de 9 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=yT84Y5zCnaA)

## Resumen

Segunda clase de CME295: repasa self-attention y multi-head attention, y recorre las variaciones modernas del transformer original (position embeddings, normalización, variantes de attention). Después clasifica los modelos en encoder-decoder (T5), encoder-only y decoder-only, con un deep dive en BERT y sus variantes DistilBERT y RoBERTa.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** multi-head attention, position embeddings sinusoidales, RoPE (rotary position embeddings), LayerNorm y RMSNorm (pre-norm), sliding window attention, MQA y GQA, T5 y span corruption, BERT (MLM y NSP), token CLS y fine-tuning, destilación (DistilBERT), RoBERTa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yT84Y5zCnaA) | **Logística y recap de self-attention** | Avisos sobre el audio y la fecha del examen final, y repaso de queries, keys, values y la arquitectura encoder-decoder del transformer. |
| [03:12](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=192s) | **Multi-head attention y attention maps** | Se explica qué hace cada head, con proyecciones propias que luego se concatenan, y se interpretan los attention maps del paper original. |
| [09:06](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=546s) | **Position embeddings: aprendidos vs sinusoidales** | Se motiva la necesidad de inyectar posición y se comparan embeddings aprendidos con la fórmula de seno y coseno, cuyo producto punto depende de la distancia relativa. |
| [26:19](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=1579s) | **Position bias en la capa de attention** | Se mueve la información de posición dentro del softmax con el relative position bias de T5 y ALiBi. |
| [31:01](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=1861s) | **RoPE: rotary position embeddings** | Se rotan query y key con una matriz de rotación según su posición, de modo que el score depende de la distancia relativa y decae con ella. |
| [43:22](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=2602s) | **Layer normalization: post-norm, pre-norm y RMSNorm** | Se explica para qué sirve normalizar activaciones, el cambio de posición de la norm, la variante RMSNorm y la diferencia con BatchNorm. |
| [50:23](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=3023s) | **Variantes de attention: local, MQA y GQA** | Se reduce el costo O(n²) con sliding window attention y se comparten matrices de key y value entre heads para achicar el KV cache. |
| [1:02:38](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=3758s) | **Familias de modelos: encoder-decoder y T5** | Se presentan T5, mT5 y ByT5, con la tarea de span corruption y sentinel tokens en lugar de next token prediction. |
| [1:08:00](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=4080s) | **Encoder-only y decoder-only** | Los encoder-only sirven para clasificación, y los LLMs actuales son decoder-only porque next-word prediction escala mejor. |
| [1:11:41](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=4301s) | **BERT: arquitectura, bidireccionalidad y contexto** | Se desarma el acrónimo BERT, se contrasta con GPT y ELMo, y se describe el esquema de pre-training más fine-tuning con tokens CLS y SEP. |
| [1:22:27](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=4947s) | **Input embeddings y tareas MLM y NSP** | Se detallan el tokenizer WordPiece, los segment embeddings, el masking 80/10/10 del MLM y la tarea de next-sentence prediction. |
| [1:31:15](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=5475s) | **Hiperparámetros de BERT y fine-tuning** | Se ven la notación del paper, los tamaños del modelo y cómo se hace fine-tuning para sentiment y question answering. |
| [1:34:59](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=5699s) | **Ejemplo paso a paso con BERT** | Se sigue una oración desde la tokenización hasta el embedding del CLS que alimenta una capa de clasificación. |
| [1:41:32](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=6092s) | **Limitaciones de BERT y DistilBERT** | Se discuten el contexto limitado y la latencia, y se explica la destilación con KL divergence y su uso en DistilBERT. |
| [1:46:17](https://www.youtube.com/watch?v=yT84Y5zCnaA&t=6377s) | **RoBERTa y cierre** | RoBERTa elimina NSP, usa masking dinámico y entrena con más datos, mejorando el rendimiento en los mismos benchmarks. |
