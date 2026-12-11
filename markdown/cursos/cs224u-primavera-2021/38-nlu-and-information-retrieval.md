# NLU and Information Retrieval

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 38 de 63 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=Bn6RNrwwiI0)

## Resumen

La clase introduce la recuperación de información (IR) como el campo dedicado a la búsqueda de material no estructurado a gran escala, y explica por qué se relaciona con NLU. Luego compara enfoques closed book y open book para open-domain question answering, con la arquitectura retrieve-and-read, y menciona otras tareas que combinan retrieval con NLU.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Information retrieval (IR), Information need y consultas, Vocabulary mismatch, Head queries y long tail, Precisión vs. recall, Open-domain question answering, Closed book vs. open book, Retrieve-and-read, Retriever y reader, KILT (Knowledge Intensive Language Tasks), Entity linking, Fact-checking

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Bn6RNrwwiI0) | **Objetivos y presentación de la clase** | Se presentan los dos objetivos del screencast: introducir el área de IR y mostrar cómo puede interactuar con NLU. |
| [00:36](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=36s) | **Definición de IR y búsqueda a gran escala** | Se define IR como la búsqueda de material en grandes colecciones de documentos no estructurados, según la definición de Manning et al. |
| [02:13](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=133s) | **Necesidad de información y rol del usuario** | Se explica que el objetivo del sistema es satisfacer la information need del usuario, que las consultas pueden ser ambiguas y que los sistemas deben apoyarse en el contexto de la tarea. |
| [03:16](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=196s) | **Ejemplos de tareas de IR y sus diferencias** | Se recorren búsqueda web, de papers, recomendación, patentes y compras en e-commerce, mostrando que cada tarea tiene desafíos propios. |
| [05:28](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=328s) | **Desafíos de la web search frente a otros dominios** | Se analiza por qué la web search es más tratable (head queries, documentos redundantes, estructura de links) y cómo otros dominios, como Slack, carecen de esas ventajas. |
| [07:36](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=456s) | **Comprensión de consultas y vocabulary mismatch** | Se muestra cómo consultas y documentos usan términos distintos para lo mismo, lo que motiva entender el significado más allá del matching léxico. |
| [09:43](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=583s) | **Tres aportes de la recuperación a NLU** | Se enumeran tres formas en que retrieval ayuda a NLU: crear tareas desafiantes, mejorar modelos existentes y evaluar sistemas con salidas de dominio grande. |
| [11:19](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=679s) | **De SQuAD a open-domain question answering** | Se parte de SQuAD, donde el pasaje con la respuesta es dado, y se pasa a responder preguntas sobre todo Wikipedia sin ese pasaje. |
| [12:53](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=773s) | **Enfoques closed book frente a open book** | Se contrasta un modelo seq2seq que memoriza hechos en sus parámetros con un enfoque que busca información externa, usando la analogía de examen a libro cerrado y abierto. |
| [13:56](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=836s) | **Arquitectura retrieve-and-read** | Se describe el pipeline en el que un retriever busca pasajes relevantes y un reader extrae la respuesta, reduciendo el problema a un QA estándar. |
| [15:31](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=931s) | **Ventajas y costos del enfoque open book** | Se discuten la eficiencia de modelos más chicos, la actualización del conocimiento cambiando la colección, la explicabilidad y la complejidad de coordinar retriever y reader. |
| [17:11](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=1031s) | **Otras tareas con componente de conocimiento** | Se presentan fact-checking, query-focused summarization, informative dialogue y entity linking como tareas que se benefician de una gran colección de hechos. |
| [18:47](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=1127s) | **KILT y si retrieval mejora tareas NLU clásicas** | Se presenta KILT como colección de datasets para NLP basado en retrieval y se plantea como pregunta abierta si el conocimiento externo ayuda a tareas como sentiment analysis o NLI. |
| [19:19](https://www.youtube.com/watch?v=Bn6RNrwwiI0&t=1159s) | **Hoja de ruta de la unidad** | Se anticipa el recorrido de los próximos screencasts: métodos y métricas tradicionales de IR, neural IR con BERT y open-domain question answering en profundidad. |
