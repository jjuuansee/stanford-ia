# Contextual Word Representations, Part 4: GPT

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 7 de 50 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=sNw40lEhaIQ)

## Resumen

El video introduce GPT como un modelo transformer entrenado con pérdida autorregresiva para predecir el siguiente token. Explica la máscara causal, el teacher forcing, la generación y el fine-tuning a partir del estado de salida final. Cierra con el tamaño de los modelos GPT y un panorama de alternativas abiertas como BLOOM.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Pérdida autorregresiva, Producto punto entre embedding y estado oculto, Softmax sobre el vocabulario, Máscara causal de atención, Teacher forcing, Generación autorregresiva, Decodificación greedy y beam search, Fine-tuning con el estado de salida final, Escalado de parámetros en GPT

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sNw40lEhaIQ) | **Introducción a GPT y pérdida autorregresiva** | Se presenta la serie y la función de pérdida autorregresiva usada en el modelado de lenguaje, con foco en el numerador y el producto punto entre embedding y estado oculto. |
| [01:38](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=98s) | **Ejemplo con RNN: scores y softmax** | Con la secuencia 'Rock rules' y tokens de inicio y fin, se muestra cómo una red recurrente calcula scores para predecir cada palabra y luego los normaliza con softmax. |
| [03:11](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=191s) | **Transformer apilado y máscara causal** | Se pasa del RNN a GPT como pila de bloques transformer con embeddings posicionales y se explica por qué la atención necesita una máscara que impida mirar al futuro. |
| [04:47](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=287s) | **Entrenamiento con teacher forcing** | Se detalla cómo se alinean entrada y salida desplazadas un paso, cómo se compara el score con el one-hot correcto para obtener la señal de error y qué es el teacher forcing. |
| [08:30](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=510s) | **Generación token a token y decodificación** | Se muestra cómo en generación no hay teacher forcing, el modelo elige tokens a partir de los scores y se comparan reglas de decisión como el máximo y beam search. |
| [10:37](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=637s) | **Fine-tuning sobre el estado de salida final** | Se explica que el fine-tuning usa normalmente el último estado de salida como base para parámetros específicos de la tarea, y que también podrían usarse pooling sobre todos los estados. |
| [11:40](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=700s) | **Tamaños de los modelos GPT** | Se comparan GPT-1, GPT-2 y GPT-3 según capas, dimensionalidad del modelo, dimensionalidad de la feed forward y cantidad de parámetros. |
| [12:42](https://www.youtube.com/watch?v=sNw40lEhaIQ&t=762s) | **Alternativas abiertas a GPT y BLOOM** | Se presenta un resumen de modelos open source, con BLOOM como ejemplo de un modelo grande y competitivo, aclarando que la tabla queda desactualizada rápido. |
