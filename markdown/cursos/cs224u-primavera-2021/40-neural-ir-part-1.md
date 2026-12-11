# Neural IR, part 1

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 40 de 63 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=XfYNqwWpoGY)

## Resumen

Omar Khattab introduce la primera de las clases sobre neural IR: presenta el esquema offline/online de recuperación, compara BM25 con modelos neuronales en términos de efectividad (MRR@10) y latencia, y explica cómo entrenar un ranker neural con triples y clasificación pairwise. Cierra mostrando por qué el re-ranking sobre el top-1000 de BM25 limita el recall y anticipando la recuperación end-to-end.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** neural IR, BM25, re-ranking, MRR@10, latencia, trade-off eficiencia-efectividad, MS MARCO, Top-K, clasificación pairwise, triples query-positivo-negativo, cross-entropy loss con softmax, gradient descent, recall, recuperación end-to-end

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XfYNqwWpoGY) | **Recordatorio del setup offline y online de recuperación** | Se repasa cómo se indexa offline un corpus grande de documentos y cómo online se devuelve el Top-K de documentos más relevantes para una query. |
| [00:39](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=39s) | **BM25 frente a neural IR según presupuesto** | Se discute si conviene usar BM25 o neural IR, y se plantea que cada modelo implica un trade-off distinto entre eficiencia y efectividad. |
| [01:45](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=105s) | **Medición de efectividad y latencia en MS MARCO** | Se evalúan modelos con MRR@10 y latencia en milisegundos (escala logarítmica), ubicando BM25 en un gráfico y planteando la pregunta de cómo mejorar MRR a costa de algo de latencia. |
| [03:21](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=201s) | **Neural ranker como caja negra query-documento** | El modelo recibe una query y un documento, devuelve un score de relevancia, y se ordenan todos los documentos por ese score para obtener el Top-K. |
| [04:26](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=266s) | **Entrenamiento con triples y clasificación pairwise** | Cada ejemplo es un triple (query, positivo, negativo) y el modelo se optimiza end to end con gradient descent usando cross-entropy loss con softmax, usando documentos no marcados como positivos como negativos implícitos. |
| [05:33](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=333s) | **Inferencia y limitación de escala del ranking** | Se describe el proceso de inferencia de puntuar cada documento y ordenar, y se muestra que, con millones de documentos, hacerlo sobre toda la colección es demasiado lento. |
| [06:05](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=365s) | **Re-rankers sobre el top-1000 de BM25** | Los modelos neurales se usan como re-rankers que reordenan solo los 1000 mejores documentos de BM25, reduciendo drásticamente el trabajo computacional. |
| [06:37](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=397s) | **Techo artificial de recall en pipelines de re-ranking** | Si BM25 no recupera un documento relevante, el re-ranker neural no puede rescatarlo, lo que impone un límite artificial al recall. |
| [07:07](https://www.youtube.com/watch?v=XfYNqwWpoGY&t=427s) | **Anticipo de la recuperación end-to-end** | Se adelanta que en clases siguientes se verá un modelo neural que busca por sí mismo sobre toda la colección sin pipeline de re-ranking, y que antes se verán varios re-rankers en detalle. |
