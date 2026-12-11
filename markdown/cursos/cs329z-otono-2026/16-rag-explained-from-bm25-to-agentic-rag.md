# RAG Explained: From BM25 to Agentic RAG

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 16 de 18 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=psLc-46GqY0)

## Resumen

Clase sobre Retrieval Augmented Generation (RAG): arranca con la guía para los proyectos del curso, explica la motivación y la arquitectura retriever-generator, y recorre en detalle indexing (chunking, contextual retrieval, RAPTOR, GraphRAG, HNSW) y retrieval (BM25, DPR, ColBERT, métricas, búsqueda híbrida). Cierra con agentic RAG (Self-RAG, CRAG, Search-R1) y los modos de falla del pipeline.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** RAG, retriever-generator, Dense Passage Retrieval (DPR), chunking, contextual retrieval, RAPTOR, GraphRAG, HNSW, BM25, ColBERT, reciprocal rank fusion, Self-RAG, Search-R1

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=psLc-46GqY0) | **Guía y criterios para el proyecto** | Se explican las expectativas del proyecto del curso: elegir un tema motivador, evaluar con rigor, ejemplos de temas y recomendaciones de datos y compute. |
| [05:59](https://www.youtube.com/watch?v=psLc-46GqY0&t=359s) | **Motivación de RAG y objetivos** | Con el ejemplo de los office hours se muestra que recuperar evidencia en el momento permite respuestas verificables y actualizables sin tocar los pesos. |
| [08:41](https://www.youtube.com/watch?v=psLc-46GqY0&t=521s) | **Marco retriever-reader y arquitectura RAG** | Se presenta el esquema clásico de open-domain QA con retriever y reader y luego la arquitectura RAG con query encoder, MIPS y generador entrenado end-to-end. |
| [12:55](https://www.youtube.com/watch?v=psLc-46GqY0&t=775s) | **Retriever, generator y entrenamiento conjunto** | Se detallan RAG sequence vs RAG token, el entrenamiento con negative log-likelihood, el DPR con dos encoders BERT y el generador seq2seq, junto con los resultados. |
| [18:42](https://www.youtube.com/watch?v=psLc-46GqY0&t=1122s) | **Evolución a RAG modular y preguntas** | Se muestra el paso de naive RAG a variantes con pre-retrieval, post-retrieval y módulos, con preguntas sobre costo, modelos frontier y vigencia de BERT. |
| [23:33](https://www.youtube.com/watch?v=psLc-46GqY0&t=1413s) | **Indexing: embeddings y unidades de recuperación** | Se repasan embeddings estáticos, contextuales, de pasaje, multimodales y de grafos, y la métrica de similitud usada para recuperar. |
| [26:14](https://www.youtube.com/watch?v=psLc-46GqY0&t=1574s) | **Estrategias de chunking** | Se comparan segmentación de tamaño fijo, con overlap, semántica, enriquecida con contexto y dinámica guiada por LLMs, con un ejemplo concreto. |
| [29:22](https://www.youtube.com/watch?v=psLc-46GqY0&t=1762s) | **Contextual retrieval y búsqueda híbrida** | Se explica la técnica de anteponer contexto generado por un LLM a cada segmento e indexarlo con embeddings y BM25, y cómo reduce los fallos de recuperación. |
| [34:40](https://www.youtube.com/watch?v=psLc-46GqY0&t=2080s) | **Late chunking** | Se embebe el documento completo antes de segmentar para que cada chunk conserve información global, con mayor mejora en chunks chicos. |
| [36:46](https://www.youtube.com/watch?v=psLc-46GqY0&t=2206s) | **Índices jerárquicos y GraphRAG** | Se presentan RAPTOR, que arma un árbol de resúmenes, y GraphRAG, que usa un grafo de conocimiento con comunidades para responder preguntas globales. |
| [40:30](https://www.youtube.com/watch?v=psLc-46GqY0&t=2430s) | **Preguntas sobre estructuras de indexing** | Se discuten las ventajas y costos de estructuras complejas, la elección de comunidades, la calidad del LLM usado y los errores en cascada. |
| [45:12](https://www.youtube.com/watch?v=psLc-46GqY0&t=2712s) | **Búsqueda vectorial aproximada y HNSW** | Se contrasta la búsqueda exacta con ANN, IVF y cuantización, y se explica el grafo jerárquico HNSW. |
| [48:52](https://www.youtube.com/watch?v=psLc-46GqY0&t=2932s) | **BM25 y su intuición** | Se desglosa el score BM25 con IDF y saturación de term frequency como baseline clásico sin entrenamiento. |
| [53:17](https://www.youtube.com/watch?v=psLc-46GqY0&t=3197s) | **DPR y loss contrastiva** | Se explica el costo offline/online del DPR y su entrenamiento con negativos in-batch y hard negatives de BM25. |
| [55:25](https://www.youtube.com/watch?v=psLc-46GqY0&t=3325s) | **Métricas de evaluación de retrieval** | Se definen hit@k, failed@k, NDCG@k, MRR y recall@k. |
| [58:29](https://www.youtube.com/watch?v=psLc-46GqY0&t=3509s) | **Resultados de DPR y búsqueda híbrida** | Se comparan DPR y BM25 con pocos datos de entrenamiento y se propone fusionar ambos con reciprocal rank fusion. |
| [1:02:15](https://www.youtube.com/watch?v=psLc-46GqY0&t=3735s) | **Bi-encoder, cross-encoder y ColBERT** | Se comparan bi-encoders, cross-encoders y late interaction con MaxSim, discutiendo el tradeoff entre precómputo y calidad. |
| [1:08:06](https://www.youtube.com/watch?v=psLc-46GqY0&t=4086s) | **Agentic RAG: Self-RAG y CRAG** | Se plantea la recuperación como acción del agente y se presentan Self-RAG con tokens de reflexión y CRAG con un evaluador entre retriever y generator. |
| [1:11:51](https://www.youtube.com/watch?v=psLc-46GqY0&t=4311s) | **Search-R1: aprender a buscar con RL** | Se entrena con RL al modelo para alternar razonamiento y búsquedas, con recompensa solo por la respuesta final. |
| [1:14:30](https://www.youtube.com/watch?v=psLc-46GqY0&t=4470s) | **Modos de falla de RAG** | Se resumen las fallas en retrieval, en el reader y en el loop, incluyendo lost in the middle, evidencia conflictiva, errores compuestos y prompt injection. |
