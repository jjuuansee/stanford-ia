# Lecture 13: LLMs, Next-Word Prediction Loss

**CS229 — Machine Learning (Primavera 2026)** · Clase 13 de 17 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=lNTajqxxOn4)

## Resumen

Clase sobre representation learning y embeddings: cómo entrenarlos con supervised pre-training y con contrastive learning (SimCLR) sin labels, y cómo se usan en semantic search. Cierra con retrieval augmented generation (RAG) para darle a un LLM información propietaria sin hacer fine-tuning.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** embeddings, linear probe, supervised pre-training, contrastive learning, data augmentation, SimCLR loss, positive y negative pairs, hard negatives, cosine similarity, semantic search, vector database, RAG

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lNTajqxxOn4) | **Repaso de embeddings y similitud** | Se define el mapeo phi theta de un input a un vector y la idea de que inputs similares queden cerca en el espacio euclídeo, útil para similarity search. |
| [03:12](https://www.youtube.com/watch?v=lNTajqxxOn4&t=192s) | **Supervised pre-training para representaciones** | Se usa la penúltima capa de una red entrenada para clasificar (p. ej. ImageNet) como embedding, con la limitación de depender de muchos labels costosos. |
| [08:07](https://www.youtube.com/watch?v=lNTajqxxOn4&t=487s) | **Preguntas sobre labels y representaciones** | Se aclara que no existe una representación ground truth y por qué los píxeles crudos no sirven como embeddings semánticos. |
| [12:27](https://www.youtube.com/watch?v=lNTajqxxOn4&t=747s) | **Contrastive learning: augmentations y colapso** | Se generan dos augmentations de una imagen para acercarlas y se agregan imágenes distintas como negativos para evitar que todo colapse a un punto. |
| [15:38](https://www.youtube.com/watch?v=lNTajqxxOn4&t=938s) | **Discusión sobre negativos que en realidad son similares** | Se discute que tratar imágenes parecidas como negativas es un daño colateral aceptable porque la mayoría de los pares aleatorios sí son distintos. |
| [26:11](https://www.youtube.com/watch?v=lNTajqxxOn4&t=1571s) | **La loss de SimCLR y la matriz de similitud** | Se arma la matriz de similitudes con inner products entre augmentations y se formula la loss como un softmax con cross entropy que busca diagonales grandes. |
| [36:47](https://www.youtube.com/watch?v=lNTajqxxOn4&t=2207s) | **Interpretación de la loss y pares negativos** | Se analiza la monotonía de la loss, la proporción de pares negativos frente a positivos y cómo crear pares positivos imagen-texto. |
| [41:29](https://www.youtube.com/watch?v=lNTajqxxOn4&t=2489s) | **Hard negatives y costo computacional** | Se explica el negative mining, el muestreo de batches de fuentes similares y que el costo real está en los forward passes y no en la matriz B². |
| [48:21](https://www.youtube.com/watch?v=lNTajqxxOn4&t=2901s) | **Pares positivos para texto** | Para lenguaje, donde no hay augmentations, se arman pares positivos como título y headers contra el texto crudo del mismo documento. |
| [49:23](https://www.youtube.com/watch?v=lNTajqxxOn4&t=2963s) | **Semantic search y vector databases** | Se precomputan los embeddings de los documentos y se busca el vecino más cercano a la query por inner product, con fuerza bruta o con una vector database. |
| [53:04](https://www.youtube.com/watch?v=lNTajqxxOn4&t=3184s) | **RAG: retrieval augmented generation** | Se recuperan documentos relevantes del corpus propietario y se pasan en el contexto del LLM, con ventajas de modularidad, permisos y facilidad para borrar información. |
| [58:22](https://www.youtube.com/watch?v=lNTajqxxOn4&t=3502s) | **Búsqueda con regex y cierre** | Se menciona que algunos sistemas de código usan regular expressions generadas por LLMs en vez de semantic search, y que la mejor estrategia de retrieval depende de la aplicación. |
