# Information Retrieval, Part 2: Classical IR

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 16 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=D3yL63aYNMQ)

## Resumen

Segunda parte de la serie sobre recuperación de información, con un repaso de los enfoques clásicos de IR: la matriz término-documento, TF-IDF y BM25 con sus hiperparámetros. También cubre el índice invertido, extensiones como expansión de consultas, n-gramas y link analysis, y el rol de estos métodos como base escalable para re-rankers neuronales.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** term-document matrix, TF-IDF, document frequency, IDF, BM25, parámetro k (saturación de frecuencia), parámetro b (penalización de documentos largos), índice invertido, query y document expansion, n-gramas y dependencia de términos, link analysis, learning to rank, re-ranking neuronal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=D3yL63aYNMQ) | **Introducción y matriz término-documento** | Presenta el repaso de IR clásico y la term-document matrix, con términos en filas, documentos en columnas y conteos en las celdas. |
| [01:08](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=68s) | **Definición de TF, DF e IDF** | Define term frequency como frecuencia relativa dentro de cada documento, document frequency como cantidad de documentos que contienen el término, e IDF como el log del tamaño del corpus sobre DF. |
| [01:40](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=100s) | **Ejemplo trabajado de TF-IDF** | Recorre una matriz de ejemplo y muestra cómo los términos concentrados en pocos documentos obtienen valores altos de TF-IDF. |
| [02:41](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=161s) | **Casos extremos de IDF y scoring de consultas** | Explica que un término presente en todos los documentos tiene IDF 0, cómo se resuelve el caso de DF 0, que TF-IDF es máximo para términos frecuentes en pocos documentos, y que el score de una consulta multitérmino es la suma de pesos. |
| [04:46](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=286s) | **BM25: origen y estructura general** | Introduce BM25 como una versión mejorada de TF-IDF, compuesta por un IDF suavizado y un componente de scoring con los hiperparámetros k y b. |
| [06:20](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=380s) | **IDF suavizado en BM25 y el parámetro s** | Muestra que con s=0.5 el IDF de BM25 reproduce casi exactamente el IDF clásico, y que s sólo modifica el caso degenerado de términos que no aparecen en ningún documento. |
| [07:22](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=442s) | **Penalización de documentos largos en BM25** | Explica cómo BM25 reduce el score de los documentos más largos que el promedio del corpus, con la intuición de que sus términos son menos confiables como evidencia. |
| [08:58](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=538s) | **Parámetro b: control de la penalización** | Muestra que b regula cuánto se penaliza a los documentos largos y que no tiene efecto cuando la longitud del documento coincide con el promedio. |
| [10:00](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=600s) | **Parámetro k: aplanar frecuencias altas** | Describe cómo k controla la saturación de la frecuencia de término, con un comportamiento tipo indicador cuando es muy bajo y un valor estándar de 1.2. |
| [11:02](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=662s) | **Índice invertido y escalabilidad** | Muestra cómo el índice invertido, de términos a documentos y con scores e IDF precalculados, permite puntuar consultas de forma muy eficiente, clave de la escalabilidad de los métodos clásicos. |
| [11:36](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=696s) | **Expansión de consultas, n-gramas y dependencia de términos** | Menciona query y document expansion, la búsqueda por n-gramas y la necesidad de modelar dependencias entre términos, como en bigramas tipo New York. |
| [12:39](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=759s) | **Campos del documento, link analysis y learning to rank** | Señala que los términos del título pesan distinto que los del cuerpo, que los hipervínculos forman un grafo implícito que influye en la relevancia, y que learning to rank puede reemplazar funciones fijas como TF-IDF o BM25. |
| [13:43](https://www.youtube.com/watch?v=D3yL63aYNMQ&t=823s) | **Herramientas y re-ranking con modelos neuronales** | Repasa Elasticsearch, Pyserini y PrimeQA como herramientas de IR clásico, y propone usar modelos neuronales como re-rankers sobre los resultados de un sistema clásico escalable. |
