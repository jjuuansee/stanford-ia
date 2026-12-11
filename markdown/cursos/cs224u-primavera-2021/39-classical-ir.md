# Classical IR

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 39 de 63 · 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=e8zKKDMAze8)

## Resumen

Clase de Omar Khattab sobre IR clásica: ranked retrieval con matrices término-documento, TF-IDF, BM25 e índices invertidos. También cubre cómo evaluar sistemas de búsqueda con test collections, TREC, MS MARCO, BEIR y métricas como MRR, MAP, DCG y NDCG. Cierra anticipando el IR neuronal de la clase siguiente.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** ranked retrieval, matriz término-documento, TF-IDF, BM25, índice invertido, posting list, test collection, juicios de relevancia, Precision@K y Recall@K, MRR, NDCG, MS MARCO

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=e8zKKDMAze8) | **Definición de la tarea de ranked retrieval** | Se presenta la tarea: un corpus offline, consultas online y la salida de un Top-K de documentos ordenados por relevancia. |
| [01:08](https://www.youtube.com/watch?v=e8zKKDMAze8&t=68s) | **Matriz término-documento y puntaje por suma de pesos** | Se muestra cómo la matriz término-documento permite responder consultas de un término y cómo, con varios términos, se suman los pesos por documento (bag of words). |
| [03:15](https://www.youtube.com/watch?v=e8zKKDMAze8&t=195s) | **Intuiciones para pesar pares término-documento** | Se explica por qué la frecuencia en el documento, la rareza del término y la longitud del documento son señales útiles para la relevancia. |
| [04:52](https://www.youtube.com/watch?v=e8zKKDMAze8&t=292s) | **TF-IDF: definición y componentes** | Se definen N, DF, TF con logaritmo, IDF y el producto TF-IDF sumado sobre los términos de la consulta. |
| [06:58](https://www.youtube.com/watch?v=e8zKKDMAze8&t=418s) | **BM25 y sus diferencias con TF-IDF** | BM25 satura la frecuencia del término y penaliza documentos largos, y por eso es un modelo de pesado más fuerte en la práctica. |
| [07:30](https://www.youtube.com/watch?v=e8zKKDMAze8&t=450s) | **Índice invertido frente a la matriz término-documento** | La matriz término-documento es demasiado rala; el índice invertido la representa de forma dispersa mediante posting lists. |
| [08:34](https://www.youtube.com/watch?v=e8zKKDMAze8&t=514s) | **Expansión de consultas y dependencia de términos** | Se describen técnicas para agregar términos a consultas o documentos contra el vocabulary mismatch, y modelos que relajan el supuesto bag-of-words. |
| [09:39](https://www.youtube.com/watch?v=e8zKKDMAze8&t=579s) | **Learning to rank y señales adicionales de búsqueda** | Se mencionan features como campos del documento, anchor text y PageRank, y se aclara que BM25 fue una baseline fuerte hasta el BERT-based ranking. |
| [10:45](https://www.youtube.com/watch?v=e8zKKDMAze8&t=645s) | **Eficiencia: latencia, throughput, espacio y hardware** | Se describe cómo medir la eficiencia de un sistema de búsqueda: latencia (promedio y percentil 95), throughput, espacio en disco, escalabilidad y hardware. |
| [12:18](https://www.youtube.com/watch?v=e8zKKDMAze8&t=738s) | **Efectividad y test collections reutilizables** | Se explica por qué evaluar la calidad de un ranking es más difícil que clasificación o regresión y qué componentes tiene una test collection. |
| [13:57](https://www.youtube.com/watch?v=e8zKKDMAze8&t=837s) | **Juicios de relevancia binarios y graduados** | Se explican las assessments humanas, las escalas graduadas (-1 a 3) y el supuesto de que los documentos no juzgados no son relevantes. |
| [15:32](https://www.youtube.com/watch?v=e8zKKDMAze8&t=932s) | **TREC y sus campañas de evaluación** | Se presentan las campañas anuales de TREC, con pocas consultas (unos 50) y juicios extensivos por consulta. |
| [16:41](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1001s) | **MS MARCO como benchmark masivo** | Se describe MS MARCO, con más de medio millón de consultas de Bing y pocas etiquetas por consulta, útil para entrenar y evaluar con muchas consultas. |
| [17:44](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1064s) | **Deep Learning Track y benchmarks de dominio específico** | Se comparan el passage ranking, el document ranking, el Deep Learning Track y una tabla de benchmarks específicos de dominio. |
| [18:47](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1127s) | **BEIR: evaluación zero-shot de modelos de IR** | BEIR reúne varios datasets para probar modelos entrenados sin datos de validación ni entrenamiento en los dominios downstream. |
| [19:18](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1158s) | **Comparación de sistemas con métricas promediadas** | Cada sistema produce su Top-K, se elige una métrica según la tarea y los resultados se promedian sobre todas las consultas. |
| [19:50](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1190s) | **Success@K y MRR** | Success@K vale 1 si hay un resultado relevante en el Top-K, y MRR pondera la posición del primer relevante por su recíproco. |
| [21:28](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1288s) | **Precision, recall y average precision** | Se definen Precision@K y Recall@K sobre el conjunto recuperado y el conjunto relevante, y luego la average precision por consulta. |
| [22:33](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1353s) | **DCG y NDCG para relevancia graduada** | DCG descuenta la relevancia graduada por la posición en el ranking, y NDCG la normaliza dividiendo por el DCG ideal. |
| [23:34](https://www.youtube.com/watch?v=e8zKKDMAze8&t=1414s) | **Cierre y anticipo de Neural IR** | Se cierra la clase sobre IR clásica y evaluación, y se anticipa que la próxima clase verá IR neuronal y modelos de estado del arte. |
