# Information Retrieval, Part 3: IR metrics

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 17 de 50 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=9YCb-IxtbFQ)

## Resumen

El video es la tercera parte del curso de IR de Stanford XCS224U y trata sobre cómo evaluar sistemas de recuperación de información. Presenta los tipos de datos de relevancia y las métricas clásicas (Success@K, Reciprocal Rank, Precision, Recall, Average Precision), y cierra con la idea de que no hay una única respuesta sobre la calidad de un sistema, por lo que hay que considerar trade-offs de latencia, costo y accuracy.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Métricas de IR, Success@K, Reciprocal Rank y MRR, Precision@K y Recall@K, Average Precision, F1@K, Latencia y throughput, Costo de memoria y disco del índice, Juicios de relevancia parciales o binarios, Frontera de Pareto

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=4s) | **Calidad de sistemas IR más allá de accuracy** | Se introduce la evaluación holística de sistemas IR, con latencia, throughput, FLOPs, memoria y disco como dimensiones de costo además de la accuracy. |
| [03:15](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=195s) | **Tipos de datos de relevancia para IR** | Se revisan los rankings completos o parciales, los juicios binarios de relevancia (incluido el weak supervision) y las tuplas con un documento positivo y negativos. |
| [05:17](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=317s) | **Definición de rank, Success@K y RR@K** | Se define el rank como la posición del primer documento relevante y se construyen Success@K, RR@K y MRR@K a partir de él. |
| [06:50](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=410s) | **Tres rankings de ejemplo para comparar** | Se presentan tres rankings de seis documentos con relevancias distintas para discutir cuál es mejor según la perspectiva y la métrica elegida. |
| [08:27](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=507s) | **Success y RR aplicados a los ejemplos** | Se calculan Success@2 y RR@2 para los tres rankings y se muestra cómo difieren según la posición del primer documento relevante. |
| [09:33](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=573s) | **Precision y Recall en el conjunto recuperado** | Se definen el return set y el relevant set, y se explican Precision@K y Recall@K como métricas duales sobre los documentos en o sobre K. |
| [12:15](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=735s) | **Sensibilidad de Precision y Recall al valor de K** | Con K=5 cambia el orden de los rankings, lo que muestra cuánto depende la evaluación de la elección de K. |
| [13:16](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=796s) | **Average Precision como alternativa menos sensible a K** | Se explica Average Precision como el promedio de precisiones en las posiciones relevantes, y se aplica a los tres rankings. |
| [14:53](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=893s) | **Cómo elegir la métrica según el caso de uso** | Se discuten trade-offs entre costo de revisar resultados, costo de perder documentos relevantes y cantidad de relevantes por query para elegir entre Success, RR, Precision, Recall y F1@K. |
| [16:25](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=985s) | **Leaderboard sintético: accuracy frente a hardware** | Se muestra un leaderboard armado a partir de la literatura que compara MRR, latencia y recursos de hardware de sistemas como ColBERT y SPLADE. |
| [18:01](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=1081s) | **Frontera de Pareto entre costo y accuracy** | Se grafica costo contra MRR para ver qué sistemas dominan a otros, con BM25 como baseline barato pero poco preciso y BT-SPLADE como opción de gran mejora por poco costo extra. |
| [19:04](https://www.youtube.com/watch?v=9YCb-IxtbFQ&t=1144s) | **Conclusión: no existe una única calidad** | Se cierra recordando que la calidad de un sistema depende de muchas dimensiones y trade-offs, por lo que la decisión debe ser holística. |
