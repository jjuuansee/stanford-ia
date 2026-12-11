# Lecture 17 – Multitask Learning

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 17 de 22 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=M8dsZsEtEsg)

## Resumen

Richard Socher presenta decaNLP, un marco que convierte diez tareas de NLP (traducción, resumen, question answering, NLI, sentiment, SRL, extracción de relaciones, SQL, Winograd, etc.) en un único formato de pregunta y respuesta, para entrenar un solo modelo multitarea. Explica la motivación (evitar reiniciar el aprendizaje en cada proyecto), la arquitectura con punteros y softmax, los resultados de transferencia y zero-shot, y los problemas de interferencia, entrenamiento y evaluación que aparecen al combinar tareas.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** decaNLP, multitask learning, question answering como formato unificado, meta-supervised learning, punteros (pointer mechanisms) y softmax, pointer switch, GloVe y CoVe, co-attention, zero-shot classification, catastrophic interference y forgetting, anti-curriculum learning, round robin mini-batches, decaScore, domain adaptation, neural architecture search

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=M8dsZsEtEsg) | **Presentación del orador y contexto del curso** | Se presenta a Richard Socher, su vínculo con el curso y el tema general de multitask learning en NLP. |
| [01:41](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=101s) | **Evolución: de features manuales a deep learning** | Se repasa cómo el NLP pasó de features diseñadas a mano a word vectors entrenados con backpropagation y arquitecturas específicas por tarea. |
| [03:15](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=195s) | **Por qué conviene un modelo multitarea continuo** | Se argumenta que reiniciar cada proyecto desde cero impide llegar a un modelo único que acumule complejidad del lenguaje. |
| [04:47](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=287s) | **Pre-entrenamiento: de word vectors a BERT** | Se revisa la historia del pre-entrenamiento en NLP, desde word vectors y CoVe hasta ELMo y BERT, y la pregunta de pre-entrenar el modelo completo. |
| [06:54](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=414s) | **Razonamientos variados y necesidad de supervisión** | Se explica por qué NLP requiere distintos tipos de razonamiento y supervisión humana, y por qué la fragmentación en benchmarks separados dificulta la integración. |
| [09:34](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=574s) | **Objetivos: transferencia, zero-shot y despliegue** | Se plantea que el modelo unificado debe decidir solo cómo transferir conocimiento entre tareas y adaptarse más fácilmente a nuevos problemas. |
| [11:41](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=701s) | **Tres formatos de tarea y tres supertareas** | Se agrupan las tareas de NLP en secuenciación, clasificación y generación de secuencias, y se proponen language modeling, QA y diálogo como supertareas equivalentes. |
| [13:18](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=798s) | **Todas las tareas como question answering** | Se justifica usar question answering como formalismo común y se presenta el formato de contexto, pregunta y respuesta para las diez tareas. |
| [17:33](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1053s) | **Casos particulares: SQL, Winograd y zero-shot** | Se describen tareas como traducción a SQL, resolución de anáforas tipo Winograd y extracción de relaciones zero-shot, y cómo se formulan como preguntas. |
| [20:14](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1214s) | **Meta-supervised learning: la tarea como input** | Se explica que la tarea se incluye en la entrada del modelo, lo que permite que aprenda a decidir cómo resolverla en lugar de usar un if por tarea. |
| [22:18](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1338s) | **Arquitectura general: punteros y softmax** | Se presenta el esquema de generación de la respuesta palabra por palabra mediante punteros al contexto, punteros a la pregunta y un softmax externo, combinados con un pointer switch. |
| [24:28](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1468s) | **Componentes: GloVe, BiLSTM, co-attention y transformers** | Se detallan las capas del encoder compartido y por qué los transformers fueron difíciles de optimizar en este escenario multitarea. |
| [29:44](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1784s) | **Datasets, métricas y suma de puntajes (decaScore)** | Se describen los datasets elegidos y su tamaño para que se puedan entrenar con poco hardware, y la decisión de sumar las métricas originales de cada tarea. |
| [32:22](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=1942s) | **Tabla de ablaciones de arquitectura** | Se interpreta la tabla que compara modelo de un solo task y modelo multitarea al agregar self-attention, co-attention y question pointer. |
| [35:00](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=2100s) | **Transferencia negativa, interferencia y olvido catastrófico** | Se muestra que el modelo multitarea inicialmente empeora en varias tareas y que el olvido catastrófico se recupera rápido con pocos ejemplos del task original. |
| [38:45](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=2325s) | **Ganancias zero-shot y brecha frente a modelos separados** | Se destaca la mejora en extracción de relaciones zero-shot y se compara el modelo único con un oracle que elige el modelo correcto por tarea. |
| [43:33](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=2613s) | **Ruteo de tareas y baseline por tarea** | Se discute que un clasificador de tarea con 90% de precisión penaliza mucho el decaScore y se aclara que los baselines se entrenan por separado. |
| [46:13](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=2773s) | **Pesos por tarea, NAS y conflictos de learning rate** | Se explica que cada tarea necesita learning rates distintos y que la búsqueda de arquitectura con neural architecture search podría resolver el diseño multitarea. |
| [48:54](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=2934s) | **Entrenamiento round robin y anti-curriculum** | Se describe el entrenamiento por mini-batches rotativos de cada tarea y la idea de empezar por las tareas más difíciles en lugar de las simples. |
| [51:32](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=3092s) | **Problema de traducción y mejoras que reducen la brecha** | Se analiza por qué traducción rinde mal (softmax con vocabulario propio) y cómo el sobremuestreo y mejores vectores contextuales achican la brecha a un punto. |
| [56:18](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=3378s) | **Limitaciones de las métricas y análisis de punteros** | Se cuestiona la fiabilidad de BLEU y ROUGE, se muestran errores de word vectors en resumen y qué mecanismo de salida usa el modelo en cada tarea. |
| [1:00:02](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=3602s) | **Transferencia a nuevas tareas y dominios** | Se muestran la convergencia más rápida en tareas nuevas, la adaptación de dominio en sentiment y SNLI, y la disponibilidad del código. |
| [1:03:41](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=3821s) | **Comparación con BERT y sus límites** | Se explica por qué BERT no es un modelo único para todas las tareas, que requiere ajuste específico en las capas superiores y que tiene límite de longitud de contexto. |
| [1:06:51](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=4011s) | **Muestreo priorizado y zero-shot con preguntas** | Se discute el muestreo priorizado y se muestran ejemplos de zero-shot como responder si una historia es feliz o triste apuntando a la palabra en la pregunta. |
| [1:11:02](https://www.youtube.com/watch?v=M8dsZsEtEsg&t=4262s) | **Conclusión y trabajo futuro** | Se resume el marco decaNLP como benchmark para NLP general y se plantea como próximo paso compartir más pesos y lograr zero-shot composicional. |
