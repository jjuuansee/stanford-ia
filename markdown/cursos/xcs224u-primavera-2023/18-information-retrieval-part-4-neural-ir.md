# Information Retrieval, Part 4: Neural IR

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 18 de 50 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=EDVqG86AT0Q)

## Resumen

El video introduce las arquitecturas neuronales de recuperación de información basadas en BERT: cross-encoders, DPR, ColBERT y SPLADE. Compara su expresividad semántica con su escalabilidad, y muestra cómo ColBERT se optimiza con reranking, búsqueda por centroides y PLAID para bajar la latencia. Cierra con un análisis de los trade-offs entre accuracy, latencia y costo.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Cross-encoder, Dual encoder (DPR), Negative log likelihood en triples query-positivo-negativos, ColBERT y late interaction, MaxSim, Reranking con BM25 en dos fases, Búsqueda por centroides, PLAID: reducción de latencia, SPLADE y representaciones sparse, Trade-off accuracy, latencia y costo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EDVqG86AT0Q) | **Introducción a la recuperación neuronal con BERT** | Se plantea la idea de partir de un BERT preentrenado y hacer fine-tuning para IR, presentando al cross-encoder como el enfoque conceptualmente más simple. |
| [00:36](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=36s) | **Cross-encoders: query y documento juntos en BERT** | Se concatenan query y documento, se usa el estado final del token CLS con una capa densa para puntuar, y se entrena con negative log likelihood; también se explica por qué no escala. |
| [02:40](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=160s) | **DPR: encoders separados y producto punto** | Query y documento se codifican por separado con BERT y se compara el CLS con un producto punto, lo que permite precalcular los documentos a costa de perder interacciones token a token. |
| [05:17](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=317s) | **Marco general: función de comparación modular** | Se muestra que la pérdida y la optimización son las mismas para ambos modelos y sólo cambia la función de comparación, lo que facilita diseñar variantes. |
| [05:49](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=349s) | **ColBERT: late interaction y MaxSim** | Se explica ColBERT como un punto intermedio que compara tokens de query y documento sobre sus salidas finales con MaxSim, con un ejemplo de matching semántico entre Transformers cartoon y animated. |
| [10:01](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=601s) | **ColBERT como reranker sobre BM25** | Se propone usar BM25 en la primera fase de búsqueda y ColBERT sólo para reordenar los top-K, lo que permite controlar el costo ajustando K. |
| [12:08](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=728s) | **Recuperación integrada por tokens sin reranking** | Se describe un índice de vectores por token que recupera documentos mediante similitudes rápidas entre tokens de la query, usando ColBERT sólo en la última etapa. |
| [13:11](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=791s) | **Ranking por centroides de tokens** | Se agrupan los vectores de token en clusters y se usan sus centroides para buscar primero, reduciendo drásticamente el espacio a comparar antes de aplicar ColBERT completo. |
| [14:46](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=886s) | **PLAID: bajar la latencia de ColBERT** | Se muestra que la latencia de ColBERT (287 ms) estaba dominada por lookups y descompresión del índice, y cómo PLAID la redujo a 58 ms. |
| [16:56](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=1016s) | **SPLADE: scores sparse sobre el vocabulario** | Se explica que SPLADE calcula un score por cada término del vocabulario, produce vectores sparse y los compara con producto punto, con una regularización que balancea los scores. |
| [19:37](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=1177s) | **Desarrollos recientes: eficiencia y multilingüismo** | Se mencionan líneas de investigación como distillation, nuevos objetivos de entrenamiento y modelos multilingües, siempre balanceando accuracy con eficiencia. |
| [20:41](https://www.youtube.com/watch?v=EDVqG86AT0Q&t=1241s) | **Trade-offs de accuracy, latencia y costo** | Se comparan experimentos de BM25, ColBERT y SPLADE en hardware de distinto costo, y se muestra por qué usar GPU no siempre se justifica frente a una pequeña mejora de latencia. |
