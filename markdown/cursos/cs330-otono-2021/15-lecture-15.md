# Lecture 15

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 15 de 18 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=Wn40DX6Ab8Y)

## Resumen

Colin Raffel explica por qué el preentrenamiento autosupervisado con modelos de lenguaje (word vectors, ELMo, BERT, T5, GPT-3) termina produciendo modelos que se adaptan rápido a muchas tareas, algo parecido a meta-learning sin usar sus mecanismos. Discute qué aprenden estos modelos (lenguaje, conocimiento del mundo, memorización y tareas) y cómo el escalado y, sobre todo, los datos de entrenamiento explican esas capacidades.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** preentrenamiento autosupervisado, transfer learning y fine-tuning, T5 y formato texto-a-texto, word vectors (skip-gram), ELMo y embeddings contextualizados, BERT y self-attention, conocimiento paramétrico en LMs, closed-book question answering, memorización en GPT-2, zero-shot y few-shot con GPT-3, T0 y multitarea supervisada con prompts, calidad e inauditabilidad de los datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Wn40DX6Ab8Y) | **Presentación del orador y objetivo de la charla** | Se presenta a Colin Raffel y se anuncia que la charla trata sobre modelos de lenguaje y por qué son relevantes para una clase de meta-learning. |
| [01:12](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=72s) | **Preentrenamiento autosupervisado y transfer learning** | Se explica el flujo de preentrenar con texto no etiquetado y luego hacer fine-tuning en tareas downstream, con el ejemplo de análisis de sentimiento y la mejora en SQuAD. |
| [04:51](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=291s) | **Escala, datos no etiquetados y mejora con el tamaño** | Se muestra que el rendimiento en GLUE mejora al aumentar el tamaño del modelo y los datos, y que el texto no etiquetado es fácil de conseguir. |
| [05:55](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=355s) | **T5 como interfaz texto-a-texto multitarea** | Se describe T5, que recibe el input y una instrucción en texto y produce la salida también como texto, aplicado a traducción, clasificación y regresión. |
| [06:57](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=417s) | **Conexión con meta-learning y pregunta central** | Se relaciona el resultado con la idea de MAML de encontrar parámetros que se adapten rápido a muchas tareas, y se plantea por qué el modelado de lenguaje logra esto sin mecanismos de meta-learning. |
| [08:30](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=510s) | **Word vectors y skip-gram: significado por contexto** | Se explica cómo skip-gram aprende vectores fijos por palabra a partir de co-ocurrencias, con ejemplos de similitud (frog, toad) y relaciones lineales entre adjetivos. |
| [15:28](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=928s) | **ELMo: representaciones contextualizadas con RNNs** | Se describe ELMo, que usa LSTMs bidireccionales para generar representaciones dependientes del contexto, con el ejemplo de la palabra play. |
| [19:41](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=1181s) | **BERT, self-attention y sintaxis aprendida** | Se presenta BERT con enmascaramiento de palabras y self-attention, y se muestra que sus patrones de atención capturan relaciones gramaticales como correferencias. |
| [23:55](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=1435s) | **Conocimiento del mundo y closed-book QA con T5** | Se argumenta que los LMs guardan hechos en sus parámetros y se evalúa T5 respondiendo preguntas sin contexto, donde el rendimiento sube con el tamaño del modelo. |
| [33:53](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=2033s) | **Salient span masking y mejora de conocimiento** | Se muestra que enmascarar entidades en el preentrenamiento adicional mejora el closed-book QA, acercando el resultado al estado del arte de open-domain. |
| [34:55](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=2095s) | **Memorización de texto específico en GPT-2** | Se muestran ejemplos de datos personales memorizados por GPT-2, el método de detección comparando perplejidad con zlib y el hallazgo de que los modelos grandes memorizan con menos repeticiones. |
| [39:09](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=2349s) | **Preguntas sobre evaluación y conocimiento en parámetros** | Se responden preguntas sobre las preguntas sin respuesta en la evaluación de T5, la anotación manual, el aprendizaje de reglas aritméticas y la localización del conocimiento en el modelo. |
| [42:50](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=2570s) | **Zero-shot con GPT-3 y multitarea accidental** | Se presenta la evaluación zero-shot con prompts, los resultados de GPT-3 en TriviaQA y NLI, y la hipótesis de que GPT-3 vio datos supervisados de muchas tareas en su preentrenamiento. |
| [49:11](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=2951s) | **T0: multitarea supervisada con prompts y templates** | Se describe T0, entrenado de forma explícita con tareas convertidas en prompts y templates creados colaborativamente, y evaluado en tareas no vistas frente a GPT-3 de 175B parámetros. |
| [53:55](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=3235s) | **Recap: datos como factor clave de las capacidades** | Se resume que conocimiento, memorización y tareas aprendidas dependen sobre todo de los datos, y se advierte que los datasets de gran escala son difíciles de auditar y tienen riesgos. |
| [59:11](https://www.youtube.com/watch?v=Wn40DX6Ab8Y&t=3551s) | **Preguntas finales: conocimiento paramétrico vs recuperación** | Se discute si guardar conocimiento en parámetros es mejor que usar recuperación explícita, el valor del grounded language learning y la transferencia entre idiomas, y se cierra la charla. |
