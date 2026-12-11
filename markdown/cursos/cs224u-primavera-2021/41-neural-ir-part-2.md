# Neural IR, part 2

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 41 de 63 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=IWgjCIguAoA)

## Resumen

La clase presenta la vista funcional de neural IR y dos paradigmas para rankear documentos: la interacción entre query y documento, y el uso de BERT como ranker de alta calidad. Muestra el costo de latencia que implican estos modelos y plantea cómo reducirlo precomputando representaciones de documentos o aprendiendo term weights con BERT.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Neural IR, Re-ranking de top 1000 con BM25, Interacción query-documento, Matriz de similitud coseno, BERT ranker, Fine-tuning de BERT para ranking, MRR, Latencia por query, Precomputación de representaciones de documentos, Inverted index, DeepCT, doc2query

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IWgjCIguAoA) | **Recap de la vista funcional de neural IR** | Se recuerda que el modelo recibe una query y un documento, devuelve un score de relevancia y los documentos se ordenan por ese score para obtener el top K. |
| [00:37](https://www.youtube.com/watch?v=IWgjCIguAoA&t=37s) | **Paradigma de interacción query-documento** | Se explica cómo tokenizar, embeber con vectores estáticos, construir la matriz de similitud coseno entre palabras y reducirla a un score con capas neuronales. |
| [02:14](https://www.youtube.com/watch?v=IWgjCIguAoA&t=134s) | **Costo moderado y uso como re-ranker** | Se señala que estos modelos mejoran sobre BM25 con un aumento moderado de costo y que se usan como última etapa para re-rankear los top 1000 recuperados. |
| [02:46](https://www.youtube.com/watch?v=IWgjCIguAoA&t=166s) | **BERT como clasificador para ranking** | Se describe cómo se alimenta BERT con query y documento como dos segmentos, se usa el token [CLS] con una cabeza lineal y se hace fine-tuning antes de rankear. |
| [04:21](https://www.youtube.com/watch?v=IWgjCIguAoA&t=261s) | **Primeros resultados de BERT en MS MARCO** | Se cuenta cómo Nogueira y Cho lograron grandes mejoras en el leaderboard de MS MARCO y cómo Google y Bing adoptaron BERT en búsqueda en 2019. |
| [04:54](https://www.youtube.com/watch?v=IWgjCIguAoA&t=294s) | **Trade-off entre calidad y latencia de BERT** | Se comparan los modelos BERT con Duet y ConvKNRM: BERT sube el MRR más de 8 puntos pero lleva la latencia a varios segundos por query, y se plantea la pregunta de cómo lograr ambas cosas. |
| [05:59](https://www.youtube.com/watch?v=IWgjCIguAoA&t=359s) | **Redundancia en el cómputo de BERT rankers** | Se observa que BERT recalcula la representación de la query para cada documento y codifica cada documento en cada query, lo que es redundante. |
| [06:30](https://www.youtube.com/watch?v=IWgjCIguAoA&t=390s) | **Precomputar representaciones de documentos offline** | Se propone precalcular y cachear representaciones de documentos con modelos como BERT antes de recibir queries, como pregunta guía del resto de la clase, sin saber aún si se pierde calidad. |
| [07:37](https://www.youtube.com/watch?v=IWgjCIguAoA&t=457s) | **Aprender term weights con BERT** | Se toma la idea de BM25 de sumar pesos término-documento y se propone usar BERT con una capa lineal para predecir un peso por token del documento, guardándolo en el inverted index. |
| [08:41](https://www.youtube.com/watch?v=IWgjCIguAoA&t=521s) | **DeepCT y doc2query: ganancias y limitaciones** | Se muestra que DeepCT y doc2query superan a BM25 en MRR con latencia comparable, pero la query vuelve a ser un bag-of-words y se pierde comprensión profunda de la consulta. |
| [09:14](https://www.youtube.com/watch?v=IWgjCIguAoA&t=554s) | **Cierre y adelanto de los próximos paradigmas** | Se plantea la meta de lograr alto MRR y bajo costo a la vez y se anuncia que el próximo video verá dos paradigmas de neural IR que se acercan a ese objetivo. |
