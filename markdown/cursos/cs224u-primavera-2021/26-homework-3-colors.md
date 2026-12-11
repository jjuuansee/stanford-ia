# Homework 3: Colors

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 26 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=6_R00t5Iyrg)

## Resumen

Christopher Potts presenta el homework y el bake-off de la unidad de comprensión del lenguaje fundamentada (grounded), centrada en el Stanford colors and context task. Explica cómo se modela un speaker que describe un color objetivo dentro de un contexto de tres colores, cómo se evalúa desde la perspectiva del listener y qué cambios puede hacer el alumno en el tokenizer, la representación de colores, los embeddings y el decoder. También describe el test set nuevo del bake-off y las expectativas para el sistema original.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Stanford colors and context task, Encoder/Decoder, Modelo speaker, Evaluación con listener, Permutaciones del contexto, Condiciones far, split y close, Tokenizer con start y end symbols, Representación de colores con Fourier, GloVe embeddings, Concatenación del embedding del target en el decoder, Toy datasets y tests, Bake-off test set

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6_R00t5Iyrg) | **Presentación del homework y del bake-off** | Se introduce la tarea de comprensión del lenguaje fundamentada y se explica que el homework funciona como un sistema integrado orientado a un proyecto original. |
| [00:37](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=37s) | **Tarea del speaker y arquitectura encoder-decoder** | Se define el input como una secuencia de tres colores con el target en la tercera posición y se explica que el modelo genera una descripción del target en ese contexto. |
| [02:11](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=131s) | **Dataset de colores y sus condiciones de dificultad** | Se muestra el corpus de unos 47.000 ejemplos, la codificación HSV de los colores y las diferencias entre las condiciones far, split y close. |
| [03:14](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=194s) | **Evaluación orientada a la tarea desde el listener** | Se explica cómo se consideran todas las permutaciones del contexto y cuándo un speaker se considera preciso según la secuencia de mayor probabilidad. |
| [04:45](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=285s) | **Pregunta 1: diseño del tokenizer** | Se indica que el tokenizer es libre, con la condición de incluir símbolos de inicio y fin, y que puede marcar una diferencia importante. |
| [05:17](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=317s) | **Pregunta 2: representación de colores con Fourier** | Se propone reemplazar los tres floats por una representación basada en transformada de Fourier, que es opcional pero muy efectiva según el paper de Monroe et al. |
| [05:49](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=349s) | **Pregunta 3: inicialización con GloVe** | Se sugiere incorporar embeddings GloVe preentrenados al modelo y se advierte que su efecto interactúa con las decisiones del tokenizer. |
| [06:20](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=380s) | **Pregunta 4: recordarle al decoder cuál es el target** | Se explica la idea de concatenar el embedding del color target con el embedding de cada token generado en el decoder, tomada de Monroe et al. |
| [06:52](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=412s) | **Cambios en las clases encoder/decoder y la interfaz** | Se describe cómo modificar la clase decoder, extraer los colores target en la clase Encoder/Decoder y adaptar la interfaz para usar las nuevas clases. |
| [07:22](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=442s) | **Desarrollo con toy datasets y tests** | Se recomienda usar datasets chicos para detectar bugs rápido y apoyarse en los tests del notebook para verificar las estructuras de datos. |
| [07:54](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=474s) | **Expectativas y extensiones del sistema original** | Se sugiere mejorar iterativamente las respuestas de las preguntas dentro del sistema original y extender las clases encoder/decoder, con la libertad de usar cualquier dato para entrenar. |
| [08:26](https://www.youtube.com/watch?v=6_R00t5Iyrg&t=506s) | **Test set del bake-off y su validación** | Se describe el test set inédito, con juegos de una sola ronda en vez de iterados, que se considera algo más fácil que el de entrenamiento y con descripciones validadas por listeners. |
