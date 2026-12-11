# Listeners

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 29 de 63 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=xrsc0IOLFSY)

## Resumen

Christopher Potts presenta la parte 3 de la serie sobre comprensión del lenguaje con anclaje (grounded), y explica la diferencia entre speakers, que producen lenguaje a partir de representaciones, y listeners, que interpretan el lenguaje para inferir el estado del mundo. Describe la tarea de referencia en contexto con tres colores del corpus de Stanford, la arquitectura encoder-decoder de un listener neuronal con scoring y softmax, y cómo muchas otras tareas (sentiment analysis, semantic parsing, generación de escenas y seguimiento de instrucciones) pueden verse como tareas de comunicación desde el lado del listener.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** speakers vs. listeners, grounded language understanding, Stanford colors in context corpus, tarea de referencia con distractores, descripciones contrastivas (comparativos), encoder-decoder, embeddings de colores, scoring con media y matriz de covarianza, softmax classifier, semantic parsing, generación de escenas, seguimiento de instrucciones (CerealBar)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=4s) | **Speakers y listeners: recap y alcance de la unidad** | Se recuerda que en la parte 2 los speakers generaban descripciones a partir de representaciones, mientras que los listeners reciben lenguaje e infieren el estado del mundo, y se aclara que el modelado de esta unidad se centra en speakers. |
| [01:06](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=66s) | **Corpus de colores en contexto y tarea de referencia** | Se presenta la tarea con tres colores donde el speaker conoce el target y debe describirlo para que el listener lo identifique, con ejemplos de descripciones como 'blue', 'darker blue' o 'teal' que dependen del contexto. |
| [02:38](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=158s) | **Arquitectura encoder-decoder del listener neuronal** | Un RNN u otro encoder procesa los tokens consultando embeddings y el último estado oculto pasa al decoder, que extrae estadísticas (media y covarianza) de los colores representados en un espacio de color. |
| [03:41](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=221s) | **Scoring de colores y clasificación con softmax** | Las estadísticas del encoder se usan en una función de scoring sobre los tres colores y un clasificador softmax elige cuál es el más probable como referente, planteando la decisión como clasificación en un espacio continuo. |
| [04:12](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=252s) | **Clasificadores, semantic parsers y tareas como listeners** | Se argumenta que sentiment analysis y semantic parsing son listeners que consumen lenguaje y predicen estructuras (estado de positividad, formas lógicas, bases de datos), y que pensarlos como comunicación puede aportar nuevas dimensiones. |
| [05:15](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=315s) | **Escenas visuales y mapeo a instrucciones de navegación** | Se mencionan los trabajos de Young et al. sobre denotaciones visuales y de Mei et al. (2015), un modelo sequence-to-sequence que mapea instrucciones de navegación a secuencias de acciones. |
| [05:45](https://www.youtube.com/watch?v=xrsc0IOLFSY&t=345s) | **CerealBar: ejecución de instrucciones completas en un juego** | Se presenta el dataset CerealBar como ejemplo de aprendizaje para ejecutar instrucciones complejas traduciéndolas en acciones dentro de un mundo de juego, propuesto como extensión a lo visto. |
