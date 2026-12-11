# Speakers

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 28 de 63 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=-s5B_7_oeiU)

## Resumen

Christopher Potts presenta la segunda parte de una serie sobre comprensión del lenguaje con grounding, enfocada en los speakers como modelos que generan lenguaje a partir de un estado del mundo. Usa como caso base la tarea de referencia de color (corpus de XKCD), describe un encoder-decoder simple con teacher forcing y propone variantes y otras tareas de generación con grounding, como image captioning y visual question answering.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** grounded language understanding, natural language generation, speakers, referencia de color, encoder-decoder, embeddings de tokens, softmax y predicción del siguiente token, teacher forcing, weight tying, señal de error y actualización de pesos, image captioning, visual question answering

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=4s) | **Introducción a los speakers y el grounding** | Potts ubica la unidad como una tarea de generación de lenguaje donde el speaker pasa del mundo no lingüístico al lenguaje. |
| [00:37](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=37s) | **Tarea de referencia de color con corpus XKCD** | Se describe el corpus de Monroe et al. y la tarea de producir descripciones de parches de color, desde palabras simples hasta descripciones complejas. |
| [01:11](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=71s) | **Arquitectura baseline encoder-decoder** | El encoder transforma una representación del color en un estado oculto y el decoder genera la secuencia token por token. |
| [01:42](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=102s) | **Predicción del decoder y señal de error** | Se explica cómo se combina el embedding del token de inicio con el estado oculto, cómo softmax predice el siguiente token y cómo la comparación con el token real produce el error. |
| [02:44](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=164s) | **Teacher forcing durante el entrenamiento** | Se muestra que en entrenamiento el decoder recibe el token correcto del dato aunque haya predicho mal, y se recorren los timesteps siguientes. |
| [03:47](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=227s) | **Decodificación en inferencia sin ground truth** | Sin la secuencia de referencia, el decoder usa sus propias predicciones como entrada del siguiente paso hasta generar el token de stop. |
| [04:19](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=259s) | **Variantes: capas, weight tying y teacher forcing** | Se mencionan encoders y decoders más profundos, el tying de embeddings con el clasificador y la posibilidad de abandonar el teacher forcing en parte del entrenamiento. |
| [05:53](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=353s) | **Recordatorio del color en cada timestep** | Se explica la modificación de Monroe et al. 2016 que agrega en cada paso la representación del color para evitar que el modelo olvide qué describe en secuencias largas. |
| [06:56](https://www.youtube.com/watch?v=-s5B_7_oeiU&t=416s) | **Generalización a otras tareas de grounding** | Se presentan image captioning, scene description, visual question answering e instruction giving como casos del mismo esquema de generación condicionada. |
