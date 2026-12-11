# Intro & Evolution of Natural Language Understanding, Pt. 1

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 1 de 50 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=K_Dh0Sxujuc)

## Resumen

Clase introductoria de NLU que recorre cómo cambió el campo desde 2012 hasta hoy, con ejemplos de la evolución de los modelos de lenguaje y de los benchmarks que se saturan. Luego explica el paso del preentrenamiento y el prompting al enfoque de retrieval-augmented in-context learning, y presenta la organización del curso.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** in-context learning, few-shot prompting, self-supervision, pretraining y transfer, transformer, benchmarks saturados, RLHF, chain-of-thought, retrieval-augmented generation, alucinaciones y procedencia, modelos congelados (frozen components), Demonstrate-Search-Predict

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=K_Dh0Sxujuc) | **Contexto del campo: de 2012 a 2022** | El profesor reflexiona sobre el entusiasmo por NLU en 2012 y 2022 y sobre cómo los límites del campo siguen vigentes pese al progreso. |
| [03:13](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=193s) | **Capacidades sorprendentes de modelos recientes** | Se mencionan DALL-E, la generación de código y la transformación de la búsqueda web por tecnologías de NLU. |
| [04:16](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=256s) | **Pregunta sobre negación a lo largo de la historia** | Se compara cómo Chat-80, Wolfram Alpha y la serie GPT (Ada, Babbage, Curie, Davinci) responden a 'which US states border no US states'. |
| [08:26](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=506s) | **Test de Levesque y Winograd con preguntas de sentido común** | Se muestran preguntas poco probables como si un cocodrilo podría correr una steeplechase, y las respuestas contradictorias de Davinci-2 y Davinci-3. |
| [11:03](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=663s) | **Benchmarks que se saturan cada vez más rápido** | Se analiza cómo MNIST, Switchboard, ImageNet, SQuAD, GLUE y SuperGLUE superaron el rendimiento humano en cada vez menos tiempo, junto con las emergent abilities. |
| [14:48](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=888s) | **Respuestas plausibles pero no verificables** | Se discute la respuesta de Bard sobre la regla 3.06 de MLB y por qué los links y citas generados pueden ser fabricados. |
| [16:21](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=981s) | **Historia de paradigmas en NLP** | Se recorren los enfoques simbólicos, estadísticos, de deep learning y de componentes preentrenados hasta los grandes modelos de lenguaje actuales. |
| [20:04](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=1204s) | **Transformer y aprendizaje por self-supervision** | Se presenta el transformer como arquitectura central para verlo en detalle más adelante y se explica el aprendizaje distribucional, donde el modelo sólo aprende de co-ocurrencias sin etiquetas. |
| [23:14](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=1394s) | **Pretraining a gran escala: Word2Vec, GloVe, ELMo, BERT y GPT** | Se describe cómo el preentrenamiento con datos no etiquetados y la publicación de parámetros cambiaron el campo, desde embeddings estáticos hasta representaciones contextuales. |
| [25:27](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=1527s) | **Escalado de modelos y centralización del poder** | Se muestra la evolución del tamaño de los modelos y se discute la concentración de empresas capaces de entrenarlos, junto con la aparición de modelos más chicos y abiertos. |
| [30:12](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=1812s) | **Qué aprende un modelo por co-ocurrencia** | Se explica que frases como 'every day I eat breakfast, lunch and dinner' o 'the president of the US is Joe Biden' reflejan patrones de texto y no conocimiento verificado. |
| [32:21](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=1941s) | **Verdad en los corpus e in-context learning de GPT-3** | Se plantea cómo inyectar verdad en los datos y luego se muestra que GPT-3 puede responder siguiendo ejemplos incluidos en el prompt, sin cambiar sus parámetros. |
| [34:54](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2094s) | **Few-shot in-context learning frente a supervisión clásica** | Se compara entrenar un clasificador dedicado para detectar nervous anticipation con simplemente darle ejemplos al modelo dentro del prompt. |
| [36:32](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2192s) | **RLHF y el rol del trabajo humano** | Se explica cómo anotadores escriben respuestas y rankean salidas del modelo, lo que muestra que el comportamiento de estos sistemas depende de mucha inteligencia humana. |
| [38:36](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2316s) | **Chain-of-thought y step-by-step prompting** | Se muestra con un ejemplo de negación en préstamos cómo un prompt más elaborado hace que el modelo razone correctamente y explique su razonamiento. |
| [40:40](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2440s) | **Modelos de lenguaje y ciencia cognitiva** | Se discute si los modelos pueden emular el cerebro humano y cómo podrían servir para estudiar la cognición, con sus diferencias respecto de los humanos. |
| [43:17](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2597s) | **Modularidad, modelos cerrados e interpretabilidad** | Se analiza si la modularidad surge en los modelos, por qué los modelos cerrados limitan su estudio y cómo los modelos de 8 a 10 mil millones de parámetros permiten estudiar sus representaciones. |
| [48:03](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=2883s) | **Panorama de los temas del curso** | Se presentan los temas del curso, desde transformers y sentiment multidominio hasta retrieval-augmented ICL, composicionalidad, benchmarking e introspección del modelo. |
| [51:10](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=3070s) | **Bakeoffs, proyecto final y prerrequisitos** | Se explican los bakeoffs, los quizzes, las tres etapas del proyecto final y los prerrequisitos de CS224n o CS224s. |
| [55:02](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=3302s) | **Primer tema: transformers y pretraining** | Se adelanta el contenido sobre arquitecturas, positional encoding, distillation y diffusion objectives, junto con la primera tarea de sentiment multidominio. |
| [57:08](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=3428s) | **Segundo tema: retrieval-augmented in-context learning** | Se contrasta el enfoque de usar LLMs para todo con un enfoque que recupera documentos de un índice antes de generar la respuesta. |
| [1:00:20](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=3620s) | **RAG: síntesis, eficiencia, actualización y procedencia** | Se comparan ambos enfoques en síntesis, eficiencia, actualización del conocimiento, procedencia y seguridad, y se muestra la idea de usar componentes congelados que se comunican entre sí. |
| [1:09:51](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=4191s) | **Few-shot openQA y prompt como programación** | Se muestra cómo combinar retrieval y LLM para construir prompts con demostraciones y pasajes, lo que lleva a pensar el prompting como una nueva forma de programar, como en el sistema Demonstrate-Search-Predict. |
| [1:13:01](https://www.youtube.com/watch?v=K_Dh0Sxujuc&t=4381s) | **Cierre y próxima clase** | El profesor cierra la clase, anuncia que la próxima sesión presentará otros temas del curso y luego se dedicará a transformers. |
