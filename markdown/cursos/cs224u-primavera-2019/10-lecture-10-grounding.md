# Lecture 10 – Grounding

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 10 de 15 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=7b2_3dDTKMc)

## Resumen

La clase arranca con los resultados del Bake-off 3 de relation extraction y anuncios logísticos sobre el Bake-off 4, la lit review y el protocolo del proyecto final. Después presenta la lectura de grounding en NLU: cómo el lenguaje depende del contexto físico y social, la pragmática, los modelos speaker/listener con encoder-decoder, la tarea de color reference y el enfoque RSA para razonar sobre otras mentes.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** grounding, pragmática, indexicalidad, speaker y listener, encoder-decoder, teacher forcing, color reference (corpus XKCD), colors in context, Deal or No Deal y dialogue rollouts, Rational Speech Acts (RSA), implicatura de Grice, Winograd schemas, SHRDLU

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7b2_3dDTKMc) | **Resultados del Bake-off 3 y feature engineering** | Se comparan los F1 de unos 100 sistemas de relation extraction y se concluye que combinar muchos featurizers pesa más que la arquitectura del modelo. |
| [05:22](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=322s) | **Bake-off 4, lit review y protocolo experimental** | Se anuncia el Bake-off 4 para el miércoles, se explican las pautas de la lit review con su cantidad de papers por grupo y se introduce el experimental protocol. |
| [11:12](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=672s) | **Motivación: grounding y el sueño del robot amigo** | Se plantea que un NLU real necesita estar anclado en entornos físicos y sociales, y se presenta la división entre speakers, listeners y chatbots. |
| [14:24](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=864s) | **HAL 2001 y el exceso de optimismo en NLU** | Se comparan las predicciones de 2001 sobre gráficos, ajedrez y diálogo con lo que pasó realmente, y se cita a Winograd sobre el lenguaje como acción. |
| [17:34](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=1054s) | **Analogía del boceto de Rembrandt (Levinson)** | Se usa el boceto para mostrar que la interpretación del lenguaje infiere mucha más información que la codificada explícitamente en las palabras. |
| [21:48](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=1308s) | **Indexicalidad y deixis en pragmática** | Se analizan pronombres y expresiones como I, we, here, local o three days ago, cuya referencia depende del contexto de enunciación. |
| [26:00](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=1560s) | **Dominios cuantificacionales, modales y perspectiva** | Se muestra cómo any, everyone, must o los términos de perspectiva dependen de restricciones de dominio y del contexto para interpretarse. |
| [30:46](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=1846s) | **SHRDLU y los Winograd schemas** | Se describe el sistema SHRDLU con su mundo de bloques y los schemas que exigen razonamiento físico y social, donde los modelos de deep learning rinden cerca del azar. |
| [34:31](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=2071s) | **Psicolingüística, grounding y preguntas sobre datos visuales** | Se sostiene que los niños aprenden lenguaje usando claves sociales y físicas, se discute si conviene agregar imágenes a los datasets y se propone usar knowledge graphs. |
| [39:44](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=2384s) | **Speakers en color reference con el corpus XKCD** | Se presenta el dataset de Munroe con millones de descripciones de parches de color y el modelo speaker básico, que codifica el color y genera la descripción palabra por palabra. |
| [41:17](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=2477s) | **Encoder-decoder, teacher forcing y generación** | Se explica cómo el decoder predice distribuciones sobre el vocabulario, cómo se calcula el error con teacher forcing y cómo se genera la descripción en inferencia. |
| [48:03](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=2883s) | **Colors in context: referencia contrastiva y listeners** | Se muestra cómo las descripciones cambian según los competidores del contexto y se describe un listener que puntúa cada color y elige el target. |
| [50:11](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=3011s) | **Image captioning contextual y visual question answering** | Se relaciona el trabajo de colores con el image captioning, donde conviene distinguir objetos similares, y con la VQA como respuesta fundamentada en la imagen. |
| [54:50](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=3290s) | **Del lenguaje a escenas estructuradas y grounding en mapas** | Se revisan trabajos que mapean lenguaje a atributos de escenas 3D y a denotaciones visuales, y se conecta el enfoque con la comunicación entre agentes. |
| [56:56](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=3416s) | **Chatbots grounded y negociación Deal or No Deal** | Se critica a los chatbots que solo imitan texto y se presenta el dataset de negociación de Facebook, con sus objetivos distintos por agente y el entrenamiento por refuerzo. |
| [1:05:26](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=3926s) | **Dialogue rollouts y mitos mediáticos sobre el lenguaje de los bots** | Se explica cómo los rollouts usan la recompensa para decidir cada movimiento y se desmiente la nota periodística sobre bots que inventaron un lenguaje propio. |
| [1:09:10](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=4150s) | **Razonamiento sobre otras mentes y RSA** | Se introduce el Rational Speech Acts Model con sus tres agentes (literal listener, pragmatic speaker y pragmatic listener) y el ejemplo de beard y glasses. |
| [1:16:02](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=4562s) | **RSA neuronal y pragmatic image captioning** | Se propone aplicar RSA sobre modelos neuronales pre-entrenados, con muestreo para aproximar el denominador, y se muestra el trabajo de captioning pragmático a nivel de caracteres. |
| [1:19:14](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=4754s) | **Sarcasmo, contexto social y juegos colaborativos** | Se plantea el sarcasmo como problema de contexto con el corpus SARC, y se describe un juego colaborativo donde los agentes aprenden a comunicar verdades. |
| [1:22:22](https://www.youtube.com/watch?v=7b2_3dDTKMc&t=4942s) | **Próximas fronteras: agentes grounded y escalabilidad** | Se anticipan la integración con dispositivos y entornos, el razonamiento sobre objetivos y las representaciones aproximadas de estado para escalar estos modelos. |
