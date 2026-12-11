# BERT and Other Pre-trained Language Models

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 22 de 22 · 54 min · [Ver en YouTube](https://www.youtube.com/watch?v=knTc-NQSjKA)

## Resumen

La clase presenta BERT (Google, 2018) y sus antecedentes, desde los embeddings de palabras estáticos hasta ELMo, GPT-1 y el Transformer. Explica por qué el masked language model y el fine-tuning completo cambiaron el NLP, y cómo se usan estos modelos en producción con destilación. Cierra con el análisis de sus límites de costo de entrenamiento y las mejoras posteriores como RoBERTa, XLNet, ALBERT, T5 y ELECTRA.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** word embeddings, representaciones contextuales, ELMo, GPT-1, Transformer, masked language model, next sentence prediction, fine-tuning, WordPiece y embeddings de segmento, destilación de modelos, parameter sharing (ALBERT), permutation language modeling (XLNet)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=knTc-NQSjKA) | **Embeddings de palabras y sus límites** | Se explica por qué los embeddings de palabras sirven de puente entre texto discreto y redes neuronales, y por qué son estáticos ante la polisemia como el caso de bank. |
| [02:14](https://www.youtube.com/watch?v=knTc-NQSjKA&t=134s) | **Antecedentes: Dai & Le, ELMo y GPT-1** | Se repasan los primeros intentos de representaciones contextuales: pre-entrenar un LSTM como language model, ELMo con LSTMs bidireccionales concatenados y GPT-1 con un Transformer de 12 capas. |
| [06:27](https://www.youtube.com/watch?v=knTc-NQSjKA&t=387s) | **Por qué el Transformer reemplazó a los LSTM** | Se comparan las ventajas del Transformer: ausencia de sesgo de localidad, atención entre secuencias concatenadas y paralelización que aprovecha las GPUs y TPUs. |
| [09:33](https://www.youtube.com/watch?v=knTc-NQSjKA&t=573s) | **Motivación de BERT: masked language model** | Se argumenta que un modelo bidireccional necesita enmascarar palabras para no verse a sí mismo, y se introduce la tarea de predecir el 15% de tokens enmascarados junto con next sentence prediction. |
| [16:23](https://www.youtube.com/watch?v=knTc-NQSjKA&t=983s) | **Representación de entrada: WordPiece y segmentos** | Se describe cómo se arma la entrada de BERT con tokens WordPiece, embeddings de posición absolutos y embeddings de segmento para distinguir oraciones o campos. |
| [17:57](https://www.youtube.com/watch?v=knTc-NQSjKA&t=1077s) | **Pre-entrenamiento, fine-tuning y escalado** | Se detalla el corpus y tamaño de los modelos base y large, y cómo se hace fine-tuning de todo el modelo agregando muy pocos parámetros nuevos para cada tarea. |
| [21:38](https://www.youtube.com/watch?v=knTc-NQSjKA&t=1298s) | **Por qué BERT tuvo tanto impacto** | Se plantea que BERT simplificó el diseño de arquitecturas específicas por tarea, reemplazándolo por una receta única de fine-tuning que funciona en muchas tareas. |
| [23:44](https://www.youtube.com/watch?v=knTc-NQSjKA&t=1424s) | **Resultados en GLUE, SQuAD y ablations** | Se muestran los resultados en GLUE y SQuAD 2.0 frente a OpenAI GPT y se analizan ablations sobre next sentence prediction, bidireccionalidad y tamaño del modelo. |
| [31:02](https://www.youtube.com/watch?v=knTc-NQSjKA&t=1862s) | **Lecciones del release open source de BERT** | Se comparan los releases de GPT-1 y otros códigos con el de BERT, y se destaca la importancia de un código minimal, bien comentado y sin dependencias externas. |
| [33:38](https://www.youtube.com/watch?v=knTc-NQSjKA&t=2018s) | **Mejoras posteriores: RoBERTa, XLNet y ALBERT** | Se resumen RoBERTa (más entrenamiento y datos), XLNet (relative positions y permutation language modeling) y ALBERT (parameter sharing y embeddings factorizados, con menos parámetros pero no más velocidad). |
| [41:34](https://www.youtube.com/watch?v=knTc-NQSjKA&t=2494s) | **T5 y ELECTRA: escalado y discriminación** | T5 muestra que, en ablations exhaustivas, lo que más importa es el tamaño y los datos limpios, mientras que ELECTRA entrena un discriminador sobre tokens reemplazados por un generador débil, con ganancias de eficiencia limitadas. |
| [45:17](https://www.youtube.com/watch?v=knTc-NQSjKA&t=2717s) | **Serving y destilación de modelos** | Se explica cómo Google y Bing sirven BERT con baja latencia mediante destilación: un modelo maestro etiqueta millones de ejemplos no etiquetados y entrena un modelo alumno 50 a 100 veces más chico. |
| [50:32](https://www.youtube.com/watch?v=knTc-NQSjKA&t=3032s) | **Por qué funciona la destilación y conclusiones** | Se propone que el modelado de lenguaje aprende features útiles para cualquier tarea, por eso la destilación funciona, y se cierra con que entrenar estos modelos sigue siendo caro y sin solución clara. |
