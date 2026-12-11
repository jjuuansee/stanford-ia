# Lecture 13 - Coreference Resolution

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 13 de 23 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=FFRnDRcbQQU)

## Resumen

La clase explica qué es la coreferencia, que consiste en identificar todas las menciones de un texto que refieren a la misma entidad, y por qué importa para question answering, traducción automática y diálogo. Recorre la evolución desde el algoritmo de Hobbs y los modelos de mention ranking hasta los sistemas end-to-end con BiLSTM, SpanBERT y coreference como QA, y cierra con la forma de evaluar la coreferencia y sus límites en benchmarks como OntoNotes.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Coreference resolution, Mentions y clusters, Split antecedents, Anáfora y catáfora, Bridging anaphora, Pronombres pleonásticos (dummy it), Algoritmo de Hobbs, Winograd schemas, Mention-pair vs mention ranking, CNN de caracteres, SpanBERT, OntoNotes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FFRnDRcbQQU) | **Anuncios del curso y plan de la clase** | Entregas del proyecto final, reacciones a charlas de invitados y el plan de la clase, con un aviso sobre la CNN de caracteres que no se había visto antes. |
| [05:56](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=356s) | **Coreferencia y menciones en The Star** | Definición de coreferencia y análisis de un cuento corto para identificar menciones, cadenas de correferencia y split antecedents. |
| [16:09](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=969s) | **Por qué importa la coreferencia en NLP** | Aplicaciones en question answering, traducción automática y sistemas de diálogo donde hay que resolver a qué entidad se refiere cada mención. |
| [18:22](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=1102s) | **Pipeline clásico: detección de menciones y clustering** | Los dos pasos tradicionales son detectar menciones con POS tagger, NER y parsing, y luego agruparlas, con el problema de las menciones no referenciales como el 'it' pleonástico. |
| [28:28](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=1708s) | **De pipelines a modelos neuronales end-to-end** | Los sistemas neuronales recientes consideran spans como candidatos y resuelven mención y coreferencia en un solo modelo. |
| [30:03](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=1803s) | **Coreferencia, anáfora, catáfora y bridging anaphora** | Se distinguen las menciones coreferentes, la dependencia textual de la anáfora y la catáfora, y el bridging anaphora como 'the tickets' con 'the concert'. |
| [39:42](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=2382s) | **Familias de modelos y el algoritmo de Hobbs** | Panorama de las cuatro familias de modelos de coreferencia y explicación de las reglas escritas a mano del algoritmo de Hobbs para resolver pronombres. |
| [48:14](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=2894s) | **Crítica de Hobbs y los Winograd schemas** | Argumento de que resolver pronombres exige entender el significado y el sentido común, con ejemplos como pitcher/cup y city council/women. |
| [56:12](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=3372s) | **Modelo mention-pair y clustering por transitividad** | Clasificación binaria por pares de menciones, umbral de decisión y cierre transitivo, con su sensibilidad a un solo error de enlace positivo. |
| [59:22](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=3562s) | **Mention ranking y modelo feed-forward de Kevin Clark** | Elegir un antecedente entre varias opciones con un token NA para entidades nuevas, y la red feed-forward de 2015 que puntúa pares con embeddings y features. |
| [1:03:06](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=3786s) | **CNNs 1D para texto, pooling y caracteres** | Convolución 1D sobre ventanas de palabras con padding, max pooling para representar la oración y CNN a nivel de caracteres para manejar palabras fuera de vocabulario. |
| [1:11:40](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=4300s) | **Modelo end-to-end de Lee: spans y atención** | Representación de spans con BiLSTM, head por atención y poda de candidatos en el modelo de la Universidad de Washington de 2017. |
| [1:16:28](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=4588s) | **BERT, SpanBERT y coreferencia como question answering** | Mejoras del estado del arte con modelos preentrenados que enmascaran spans, y el enfoque de tratar la coreferencia como una tarea de QA. |
| [1:18:02](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=4682s) | **Métrica de clustering y evolución de resultados** | Cómo se puntúa la coreferencia con una métrica de clustering y cómo evolucionaron los resultados desde 2010 hasta un estado del arte cercano a 83. |
| [1:20:14](https://www.youtube.com/watch?v=FFRnDRcbQQU&t=4814s) | **Límites: OntoNotes, noticias y diálogo** | La coreferencia en noticias es mucho más fácil que en diálogos de novelas, así que los números altos no significan que el problema esté resuelto. |
