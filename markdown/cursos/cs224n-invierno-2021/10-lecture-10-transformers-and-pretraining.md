# Lecture 10 - Transformers and Pretraining

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 10 de 23 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=j9AcEI98C0o)

## Resumen

Clase de CS224N sobre transformers y preentrenamiento de modelos de lenguaje. Se explican los modelos de subwords (byte-pair encoding), el paso de word embeddings a modelos preentrenados completos y las tres familias de arquitecturas: decoders (GPT), encoders (BERT) y encoder-decoders (T5). Cierra con GPT-3 y el aprendizaje en contexto.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Vocabulario fijo y token UNK, Subword models, Byte-pair encoding (BPE), Word embeddings sin contexto, Pretraining por reconstrucción de partes ocultas, Language modeling como objetivo de preentrenamiento, Paradigma pretrain-fine-tune, Masked language modeling (BERT), Next sentence prediction, Span corruption (T5), GPT-2 y generación de texto, In-context learning (GPT-3)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=j9AcEI98C0o) | **Presentación de la clase y logística del curso** | Se anuncia el temario de la clase y se recuerda que la assignment 5 sale hoy y cubre preentrenamiento y transformers. |
| [02:42](https://www.youtube.com/watch?v=j9AcEI98C0o&t=162s) | **Problema del vocabulario fijo y palabras desconocidas** | Se muestra por qué mapear palabras nuevas a UNK falla con variantes como 'taaaaasty', errores de tipeo o palabras nuevas como 'transformerify'. |
| [05:21](https://www.youtube.com/watch?v=j9AcEI98C0o&t=321s) | **Morfología y el problema de lenguas complejas** | Se explica que en lenguas con morfología rica, como el swahili, cada palabra aparece con poca frecuencia, lo que agrava el problema del vocabulario cerrado. |
| [06:31](https://www.youtube.com/watch?v=j9AcEI98C0o&t=391s) | **Byte-pair encoding y subwords** | Se describe el algoritmo greedy de BPE que parte de caracteres y fusiona pares frecuentes, con una discusión sobre la notación de los hashtags en los subwords. |
| [15:19](https://www.youtube.com/watch?v=j9AcEI98C0o&t=919s) | **Limitaciones de los word embeddings sin contexto** | Se contrasta la cita de distribucionalismo con la idea de Firth sobre el contexto y se muestra que Word2vec asigna el mismo vector a 'record' en usos distintos. |
| [17:25](https://www.youtube.com/watch?v=j9AcEI98C0o&t=1045s) | **De embeddings preentrenados a modelos completos** | Se presenta el paradigma de 2017, en el que solo los embeddings se preentrenan, y se propone preentrenar todo el modelo ocultando partes del input para reconstruirlas. |
| [22:10](https://www.youtube.com/watch?v=j9AcEI98C0o&t=1330s) | **Usos de modelos preentrenados y qué pueden aprender** | Se enumeran los tres usos de los modelos preentrenados (representaciones, inicialización de parámetros y distribuciones de probabilidad) y se ilustran con ejemplos de trivia, sintaxis, correferencia, sentimiento y razonamiento espacial. |
| [27:58](https://www.youtube.com/watch?v=j9AcEI98C0o&t=1678s) | **Preguntas sobre overfitting y escala de datos** | Se responde que los modelos grandes tienden a subajustar más que a sobreajustar, por lo que necesitan más datos y más tamaño. |
| [30:03](https://www.youtube.com/watch?v=j9AcEI98C0o&t=1803s) | **Repaso del transformer encoder-decoder** | Se revisan los componentes del transformer: embeddings de palabra y posición, multi-head attention, residuals, LayerNorm, feed-forward y la atención cruzada del decoder. |
| [33:44](https://www.youtube.com/watch?v=j9AcEI98C0o&t=2024s) | **Language modeling y paradigma pretrain-fine-tune** | Se define el language modeling como objetivo de preentrenamiento y se explica por qué inicializar con los parámetros preentrenados y afinar después funciona tan bien. |
| [40:05](https://www.youtube.com/watch?v=j9AcEI98C0o&t=2405s) | **Encoders, decoders y encoder-decoders: ventajas y límites** | Se comparan las tres familias: los decoders generan pero no ven el futuro, los encoders tienen contexto bidireccional pero no sirven para language modeling y los encoder-decoders combinan ambos. |
| [42:41](https://www.youtube.com/watch?v=j9AcEI98C0o&t=2561s) | **Fine-tuning de decoders con GPT en NLI** | Se presenta GPT, un decoder de 12 capas preentrenado en BooksCorpus, y cómo se adapta a Natural Language Inference formateando la tarea como tokens sin cambiar la arquitectura. |
| [53:40](https://www.youtube.com/watch?v=j9AcEI98C0o&t=3220s) | **GPT-2 y generación de texto a partir de decoders** | Se muestran muestras de GPT-2 (el caso de los unicornios) y se discute cómo usar el decoder como generador en tareas de diálogo o resumen. |
| [55:50](https://www.youtube.com/watch?v=j9AcEI98C0o&t=3350s) | **Masked language modeling en BERT** | Se explica cómo BERT oculta cerca del 15% de los tokens y predice las palabras faltantes, con la regla 80/10/10 para forzar representaciones de todos los tokens. |
| [1:00:59](https://www.youtube.com/watch?v=j9AcEI98C0o&t=3659s) | **Next sentence prediction como objetivo adicional** | Se describe la tarea de decidir si un segundo fragmento de texto sigue al primero, pensada para tareas como question answering, y se comenta que trabajos posteriores la cuestionan. |
| [1:03:38](https://www.youtube.com/watch?v=j9AcEI98C0o&t=3818s) | **Detalles de BERT, corpus y costo de pretraining** | Se dan tamaños de BERT-base y BERT-large, los corpus de BooksCorpus y Wikipedia, el costo en TPUs y la facilidad de hacer fine-tuning con la librería Hugging Face. |
| [1:06:50](https://www.youtube.com/watch?v=j9AcEI98C0o&t=4010s) | **Evaluación en benchmarks de comprensión del lenguaje** | Se revisan tareas como detección de paráfrasis, NLI, sentimiento, gramaticalidad y similitud semántica, y se muestra la mejora de BERT frente a GPT y ELMo. |
| [1:10:00](https://www.youtube.com/watch?v=j9AcEI98C0o&t=4200s) | **RoBERTa y SpanBERT: mejoras al preentrenamiento** | Se explica que RoBERTa muestra que BERT está subajustado y mejora entrenando más tiempo con más datos, y que SpanBERT enmascara tramos contiguos para una tarea más difícil. |
| [1:12:08](https://www.youtube.com/watch?v=j9AcEI98C0o&t=4328s) | **Encoder-decoders y span corruption en T5** | Se presenta T5 con objetivo de span corruption, que reemplaza tramos de longitud variable por marcadores únicos, y se muestra que puede responder preguntas desde sus parámetros, junto con una advertencia sobre sesgos aprendidos. |
| [1:17:18](https://www.youtube.com/watch?v=j9AcEI98C0o&t=4638s) | **GPT-3, in-context learning y cierre de la clase** | Se muestra cómo GPT-3 aprende una tarea desde ejemplos en el prompt sin hacer gradient steps, y se cierra recordando que transformers y preentrenamiento son la base de la NLP actual. |
| [1:19:24](https://www.youtube.com/watch?v=j9AcEI98C0o&t=4764s) | **Preguntas sobre cómo T5 decide qué predecir** | Se responde en la sesión de preguntas que el decoder sabe qué marcador predecir gracias a la información del encoder y al teacher forcing durante el entrenamiento. |
