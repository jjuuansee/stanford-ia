# Retrieval Augmented Language Models

**CS25 — Transformers United** · Clase 25 de 50 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=mE7IDf2SmJg)

## Resumen

Douwe Kiela, CEO de Contextual AI y profesor adjunto en Stanford, repasa la evolución de Retrieval-Augmented Generation (RAG) desde la recuperación dispersa (TF-IDF, BM25) hasta los sistemas donde retriever y generador se optimizan juntos. Explica por qué RAG ayuda con alucinaciones, actualización y atribución, y cierra con preguntas abiertas sobre escalado, evaluación, multimodalidad y la idea de RAG 2.0 como sistema completo.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Retrieval-Augmented Generation (RAG), Open-book vs. closed-book, TF-IDF y BM25, Dense retrieval y embeddings, FAISS y Maximum Inner Product Search, Hybrid search, REPLUG y pérdida KL, Fusion-in-Decoder (FiD), kNN-LM, RETRO y chunk cross-attention, REALM y Atlas, Alucinaciones y lost in the middle

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mE7IDf2SmJg) | **Logística del curso y presentación del speaker** | Se presenta a Douwe Kiela, su trayectoria y el motivo por el que elige hablar de retrieval augmentation. |
| [01:06](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=66s) | **Historia de los language models y ChatGPT** | Se repasa que los language models existen desde 1991 y que ChatGPT resolvió sobre todo la interfaz, con instruction tuning y RLHF. |
| [04:14](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=254s) | **Problemas de los LLMs: alucinaciones y desactualización** | Se enumeran las limitaciones que impiden productivizar LLMs en empresas: alucinaciones, falta de atribución, información desactualizada y cumplimiento como GDPR. |
| [05:46](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=346s) | **Qué es RAG: open-book y arquitectura básica** | Se presenta RAG como memoria externa no paramétrica (open-book) y se describen las preguntas de diseño sobre entrenamiento y test time. |
| [12:05](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=725s) | **Recuperación dispersa: TF-IDF, BM25 y DrQA** | Se explica la recuperación basada en conteo de palabras, la lógica de TF-IDF y BM25, y su uso en DrQA como primer sistema open-domain. |
| [15:12](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=912s) | **Recuperación densa, FAISS y búsqueda híbrida** | Se describe el paso a embeddings densos (DPR, ColBERT, SPLADE, DRAGON), el uso de FAISS para MIPS y por qué la búsqueda híbrida es lo común hoy, con preguntas sobre hallucination y homónimos. |
| [25:05](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1505s) | **REPLUG y reranker sobre un retriever congelado** | Se muestra cómo ajustar el retriever usando la perplejidad del generador (REPLUG) o entrenar un reranker sin tocar el language model. |
| [29:20](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1760s) | **Entrenar retriever y generador juntos** | Se presentan RAG (2020), FiD para muchos pasajes y kNN-LM como interpolación de probabilidades con memoria recuperada. |
| [34:33](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2073s) | **RETRO y preentrenamiento con retrieval** | Se describe RETRO, que con un índice de trillones de tokens supera a un modelo 25 veces más grande, y por qué su reproducción abierta sigue siendo difícil. |
| [37:43](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2263s) | **REALM y Atlas: actualizar el document encoder** | Se explica por qué actualizar el document encoder obliga a reindexar todo y se comparan estrategias de entrenamiento en Atlas, concluyendo que el query-side fine-tuning alcanza en muchos casos. |
| [46:13](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2773s) | **Arquitectura del generador y atención para RAG** | Se discute si una arquitectura como Mistral 7B, con sliding window attention, podría diseñarse específicamente para RAG, comparando con RETRO y con las CNNs. |
| [50:22](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3022s) | **Cuándo recuperar, FLARE y contexto largo** | Se analiza la frecuencia de recuperación (por token, por chunk o una sola vez), FLARE como recuperación activa y por qué RAG compite con los contextos largos. |
| [56:45](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3405s) | **SILO y el fenómeno lost in the middle** | Se presenta SILO para separar datos de entrenamiento seguros del índice de inferencia y se muestra que los modelos ignoran el contenido recuperado del medio del contexto. |
| [59:21](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3561s) | **Agentes, tool use y RL para retrieval** | Se plantea que la recuperación es solo una herramienta más, se menciona RL para aprender a recuperar y Self-RAG, y se habla de instruction tuning del sistema completo. |
| [1:03:34](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3814s) | **RAG avanzado con retriever congelado** | Se repasan técnicas de frameworks como child-parent retrieval, reciprocal rank fusion, LLM reranking y HyDE. |
| [1:04:41](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3881s) | **Escalado, memoria desacoplada y vector databases** | Se discute un modelo chico que delega todo el conocimiento a un índice grande, y si las vector databases son necesarias o terminan siendo bases de datos tradicionales. |
| [1:06:49](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=4009s) | **Datos sintéticos, evaluación y multimodalidad** | Se plantean como problemas abiertos generar datos sintéticos para entrenar RAG, medir la calidad del retrieval y extender RAG a imágenes (LENS, Flamingo). |
| [1:08:56](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=4136s) | **Cierre: RAG 2.0 y optimización end-to-end** | Se propone pasar de RAG 1.0 congelado a RAG 2.0 con optimización de todo el sistema, incluido el chunker, y el trade-off entre costo y calidad. |
| [1:10:31](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=4231s) | **Preguntas: reranking, CNNs, dominio y hardware** | La audiencia pregunta por la analogía entre sliding window y CNNs, el rol del reranker, el fine-tuning por dominio y el hardware para recuperación densa a gran escala. |
| [1:14:47](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=4487s) | **Alucinaciones: definición, control y cierre** | Se define alucinación como divergencia respecto de un ground truth, se argumenta que RAG reduce pero no elimina el problema y se cierra con temperatura y la conveniencia de controlarlo según el caso de uso. |
