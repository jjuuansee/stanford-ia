# RoBERTa

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 23 de 63 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=EZMOBbu_5b8)

## Resumen

Christopher Potts presenta RoBERTa como una versión de BERT con un preentrenamiento más robusto y explora sus principales diferencias: masking dinámico, formato de los ejemplos, tamaño de batch, tokenización, corpus y número de pasos. Además, muestra la evidencia empírica que respalda cada decisión de diseño y cierra con recursos para profundizar.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** RoBERTa, BERT, masked language modeling, static masking, dynamic masking, next sentence prediction, FULL-SENTENCES vs DOC-SENTENCES, tamaño de batch, WordPiece, byte-pair encoding, BooksCorpus, pseudo perplexity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=4s) | **Introducción: RoBERTa y limitaciones de BERT** | Se presenta RoBERTa como un estudio más amplio del espacio de diseño de BERT, que dejó gran parte de las opciones de optimización sin explorar. |
| [00:35](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=35s) | **Masking estático vs masking dinámico** | Se explica que BERT usaba cuatro copias fijas del dataset con distinto masking, mientras RoBERTa aplica un masking aleatorio distinto cada vez que se presenta un ejemplo. |
| [01:06](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=66s) | **Formato de los ejemplos y eliminación de NSP** | Se compara la presentación de pares de segmentos de BERT con secuencias de RoBERTa que pueden cruzar límites de documento, y se elimina la tarea de next sentence prediction. |
| [02:07](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=127s) | **Tamaño de batch y tokenización** | Se contrasta el batch de 256 ejemplos de BERT con los 2000 de RoBERTa, y el WordPiece de BERT con el byte-pair encoding a nivel de caracteres. |
| [02:39](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=159s) | **Corpus, número de pasos y longitud de secuencias** | Se muestra que RoBERTa entrena con más datos (BooksCorpus, CC-News, OpenWebText, Stories), con 500K pasos pero batches mucho más grandes, y usa secuencias de longitud completa desde el inicio. |
| [03:41](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=221s) | **Evidencia empírica del masking dinámico** | Se presentan resultados en SQuAD, MNLI y SST-2 que muestran que el masking dinámico rinde igual o mejor, con la intuición de que BERT aprovecha poco los tokens enmascarados. |
| [04:13](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=253s) | **Evidencia del formato DOC-SENTENCES vs FULL-SENTENCES** | Se explica que DOC-SENTENCES rinde algo mejor, pero se elige FULL-SENTENCES porque permite armar batches de igual tamaño y eso mejora mucho la optimización. |
| [05:17](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=317s) | **Evidencia del tamaño de batch óptimo** | Se muestra la comparación de tamaños de batch (256, 2K, 8K) según MNLI, SST-2 y pseudo perplexity, y se identifica 2K como el punto óptimo. |
| [05:50](https://www.youtube.com/watch?v=EZMOBbu_5b8&t=350s) | **Evidencia de pasos de entrenamiento y cierre** | Se concluye que más entrenamiento mejora los resultados, con 500K pasos como mejor opción, y se recomienda el paper The Primer in BERTology para profundizar. |
