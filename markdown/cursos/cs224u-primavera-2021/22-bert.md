# BERT

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 22 de 63 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=TKcSSwKNg7w)

## Resumen

La clase presenta BERT como una aplicación de la arquitectura transformer que se entrena como autoencoder mediante masked language modeling y next sentence prediction. Luego explica cómo se ajusta (fine-tuning) a tareas concretas, cómo tokeniza con word pieces y cuáles son sus limitaciones.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** masked language modeling, next sentence prediction, token CLS, token SEP, embeddings posicionales, embeddings de segmento, word pieces (WordPiece), fine-tuning, pooling de estados de salida, tying de embeddings con la capa softmax, BERT base y BERT large, límite de 512 tokens

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TKcSSwKNg7w) | **Introducción y estructura de la entrada de BERT** | Se presenta BERT como aplicación del transformer y se describen los tokens CLS y SEP que delimitan la secuencia. |
| [00:34](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=34s) | **Embeddings posicionales y de segmento** | Se explica que la representación de entrada suma embeddings de palabra, de posición y de segmento (sentencia A o B). |
| [01:36](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=96s) | **Bloques transformer y salida del modelo** | Se describe cómo las capas de transformer apiladas producen una secuencia de vectores de salida, uno por token. |
| [01:36](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=96s) | **Objetivo de entrenamiento: masked language modeling** | Se introduce MLM como objetivo central: el modelo funciona como autoencoder que reconstruye la entrada a partir de tokens enmascarados. |
| [02:07](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=127s) | **Enmascarado de tokens y reemplazo por palabra aleatoria** | Se explica que entre 10% y 15% de los tokens se reemplazan por MASK o por una palabra aleatoria, y que el error se propaga por toda la red a través de la atención. |
| [03:08](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=188s) | **Formulación matemática de la pérdida MLM** | Se escribe la función objetivo como producto punto entre el embedding del token y la salida contextual, normalizado con softmax e indicador de enmascarado. |
| [04:11](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=251s) | **Embeddings compartidos con la capa softmax** | Se justifica usar la transpuesta de los embeddings de entrada como parámetros de salida, lo que da eficiencia estadística al aprendizaje. |
| [04:41](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=281s) | **Objetivo de next sentence prediction** | Se describe la tarea binaria que decide si dos oraciones son consecutivas, usando ejemplos positivos del corpus y negativos aleatorios. |
| [05:46](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=346s) | **Fine-tuning con token CLS y pooling** | Se explica cómo ajustar BERT a una tarea usando la salida del token CLS o una agregación de todos los estados, actualizando también los parámetros preentrenados. |
| [06:48](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=408s) | **Tokenización por word pieces** | Se muestra cómo palabras como 'encode' se dividen en subpalabras y cómo el modelo aprende a tratarlas como una misma palabra en contexto. |
| [07:20](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=440s) | **Tamaños de BERT base y large y límite de 512 tokens** | Se comparan las configuraciones de capas, dimensiones, cabezas de atención y cantidad de parámetros, y se aclara que el límite de 512 viene del embedding posicional aprendido. |
| [08:24](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=504s) | **Limitaciones: mismatch con MASK e ineficiencia de datos** | Se señala que el token MASK nunca aparece en el fine-tuning y que MLM solo aprende de un porcentaje pequeño de tokens por secuencia. |
| [08:55](https://www.youtube.com/watch?v=TKcSSwKNg7w&t=535s) | **Limitación: independencia entre tokens predichos** | Se ilustra con la expresión 'out of this world' que BERT predice tokens enmascarados como independientes, perdiendo dependencias de largo alcance. |
