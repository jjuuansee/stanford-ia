# Contextual Word Representations, Part 6: RoBERTa

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 9 de 50 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZIRQM-W02Cs)

## Resumen

La clase presenta RoBERTa, una versión de BERT con una exploración más sistemática de su diseño: cambios en el masking, en los datos de entrenamiento, en el tamaño de batch y en la duración del entrenamiento. Se revisa la evidencia experimental que respalda cada decisión y se cierra con los dos tamaños de modelo liberados (base y large) y una recomendación bibliográfica.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** RoBERTa, BERT, masking estático, masking dinámico, Next Sentence Prediction (NSP), tamaño de batch, byte-pair encoding, full sentences vs doc sentences, pseudo perplexity, ablation studies, BERT-base y BERT-large

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZIRQM-W02Cs) | **Introducción y motivación de RoBERTa** | Se explica que RoBERTa explora de forma más completa el diseño de BERT, aunque sigue siendo una exploración parcial por costo de cómputo. |
| [01:40](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=100s) | **Masking estático frente a masking dinámico** | Se compara el masking fijo que se repetía en las épocas con el masking aplicado dinámicamente por batch, que aporta más diversidad. |
| [02:42](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=162s) | **Entradas del modelo y eliminación de NSP** | Se contrastan las entradas formadas por segmentos de documentos en BERT con secuencias que pueden cruzar fronteras de documento en RoBERTa, que descarta el objetivo NSP. |
| [03:12](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=192s) | **Tokenizer, datos y pasos de entrenamiento** | Se describe el cambio a byte-pair encoding a nivel de caracteres, la ampliación del corpus con CC-News, OpenWebText y Stories, y la reducción de pasos compensada por batches más grandes. |
| [04:15](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=255s) | **Evidencia del masking dinámico en benchmarks** | Se analizan los resultados en SQuAD, MultiNLI y SST, donde el masking dinámico mejora en general aunque haya una leve regresión en MultiNLI. |
| [05:17](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=317s) | **Full sentences frente a doc sentences** | Se comparan las dos estrategias de presentación de ejemplos y se explica por qué se eligió full sentences por eficiencia de batching, aunque doc sentences rinde un poco mejor. |
| [06:18](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=378s) | **Batch size grande y su efecto en resultados** | Se muestra la evidencia de que un batch de 2.000 ejemplos mejora perplexity, MultiNLI y SST-2, y se discute la eficiencia de entrenamiento. |
| [06:52](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=412s) | **Escala de datos y tiempo de entrenamiento** | Se justifica entrenar durante más tiempo con más datos (hasta 160 GB) como lección de la era del deep learning, teniendo en cuenta la cantidad total de ejemplos vistos. |
| [07:53](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=473s) | **Modelos base y large de RoBERTa** | Se describen las arquitecturas de 12 capas con 125 millones de parámetros en base y 355 millones en large, comparables con BERT. |
| [08:24](https://www.youtube.com/watch?v=ZIRQM-W02Cs&t=504s) | **Cierre y recomendación bibliográfica** | Se aclara que RoBERTa es una exploración parcial del espacio de diseño y se recomienda el paper "A Primer in BERTology" de Rogers et al. |
