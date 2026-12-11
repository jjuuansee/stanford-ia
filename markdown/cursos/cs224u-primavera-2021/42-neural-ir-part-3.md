# Neural IR, part 3

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 42 de 63 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=KQMuiO59rGM)

## Resumen

Omar Khattab presenta el paradigma de late interaction para IR neuronal, que busca combinar la eficiencia de los modelos de representación precalculada con la interacción fina entre términos de los modelos de interacción query-documento. Explica ColBERT, cómo funciona el mecanismo MaxSim y por qué mejora el recall en recuperación end-to-end, y compara los resultados en BEIR para evaluar la generalización zero-shot.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Representation similarity, Vector único por documento, Dense Passage Retriever (DPR), Negativos in-batch, Softmax cross-entropy, Re-ranking pipeline, Late interaction, MaxSim, ColBERT, FAISS y pruning, Recall@100, BEIR y evaluación zero-shot, NDCG@10

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KQMuiO59rGM) | **Recapitulación de term weights y pregunta de eficiencia** | Se retoman DeepCT y doc2query, que mejoran sobre BM25 pero quedan lejos de BERT, y se plantea cómo lograr alto MRR con bajo costo computacional. |
| [00:39](https://www.youtube.com/watch?v=KQMuiO59rGM&t=39s) | **Paradigma representation similarity con encoders independientes** | Query y documento se codifican por separado en un vector único y la relevancia se calcula con un producto punto, lo que permite precomputar los documentos. |
| [02:15](https://www.youtube.com/watch?v=KQMuiO59rGM&t=135s) | **Modelos de similitud basados en BERT** | Se mencionan SBERT, ORQA, DPR, DE-BERT y ANCE como modelos de representación que surgieron en el último año y medio, con diferencias en tareas y supervisión. |
| [02:46](https://www.youtube.com/watch?v=KQMuiO59rGM&t=166s) | **Dense Passage Retriever y su entrenamiento** | DPR codifica pasajes y queries en vectores de 768 dimensiones y se entrena con negativos de BM25 y negativos in-batch mediante una pérdida softmax cross-entropy. |
| [04:18](https://www.youtube.com/watch?v=KQMuiO59rGM&t=258s) | **Limitaciones de los modelos de vector único** | Los modelos de representación comprimen todo en un vector de baja dimensión y pierden las interacciones finas a nivel de término que sí tienen BERT y BM25. |
| [05:21](https://www.youtube.com/watch?v=KQMuiO59rGM&t=321s) | **Comparación de paradigmas y objetivo de combinarlos** | Se repasan learned term weights, representation similarity e interacción query-documento, y se plantea la pregunta de combinar eficiencia con interacción fina. |
| [06:56](https://www.youtube.com/watch?v=KQMuiO59rGM&t=416s) | **Re-ranking frente a recuperación end-to-end** | Los modelos de interacción obligan a re-rankear el top-1000 de BM25, lo que limita el recall, mientras que los índices invertidos y FAISS con pruning permiten buscar en toda la colección. |
| [09:33](https://www.youtube.com/watch?v=KQMuiO59rGM&t=573s) | **Codificación independiente en matrices de embeddings** | Se usan dos copias de BERT para codificar query y documento por separado, conservando todos los output embeddings por token como representación de grano fino. |
| [10:37](https://www.youtube.com/watch?v=KQMuiO59rGM&t=637s) | **Mecanismo MaxSim y suma de similitudes** | Para cada embedding de la query se calcula la máxima similitud coseno con los embeddings del documento y las máximas se suman para obtener el score final, lo que permite escalar con búsqueda vectorial. |
| [12:12](https://www.youtube.com/watch?v=KQMuiO59rGM&t=732s) | **Ejemplo de matching token a token en MS MARCO** | Con un ejemplo real del dataset de desarrollo se muestra cómo ColBERT alinea términos de la query como 'when', 'transformers', 'cartoon' y 'come out' con sus equivalentes contextuales en el documento. |
| [13:15](https://www.youtube.com/watch?v=KQMuiO59rGM&t=795s) | **Documentos como matrices de vectores por token** | A diferencia del vector único, ColBERT representa cada documento como una matriz densa con un vector por token, y los operadores de máxima similitud hacen viable esa representación. |
| [13:47](https://www.youtube.com/watch?v=KQMuiO59rGM&t=827s) | **Calidad, escalabilidad y latencia de ColBERT** | ColBERT logra calidad comparable a BERT a una fracción del costo y busca sobre los 9 millones de pasajes con latencias de subsegundo gracias al pruning. |
| [14:18](https://www.youtube.com/watch?v=KQMuiO59rGM&t=858s) | **Evaluación out-of-domain con BEIR** | Se presenta BEIR, un benchmark de 17 datasets y nueve tareas de IR para probar modelos en escenario zero-shot, sin datos de entrenamiento del dominio. |
| [15:23](https://www.youtube.com/watch?v=KQMuiO59rGM&t=923s) | **Resultados en NDCG@10 sobre BEIR** | En todas las tareas el mejor modelo es uno con interacción a nivel de término (ELECTRA, ColBERT o BM25), los modelos de vector único no generalizan bien y ColBERT casi iguala a ELECTRA. |
| [16:25](https://www.youtube.com/watch?v=KQMuiO59rGM&t=985s) | **Recall@100 y conclusión sobre interacción escalable** | En recall, ColBERT logra el mejor resultado gracias a la recuperación end-to-end, lo que lleva a concluir que la interacción fina escalable es clave para un recall robusto. |
| [17:29](https://www.youtube.com/watch?v=KQMuiO59rGM&t=1049s) | **Cierre de la serie y adelanto del próximo video** | Se cierra la sección de neural IR de la serie NLU + IR y se anticipa que el próximo video tratará cómo la escalabilidad puede generar mejoras de calidad y el ajuste de modelos de IR en tareas NLU downstream. |
