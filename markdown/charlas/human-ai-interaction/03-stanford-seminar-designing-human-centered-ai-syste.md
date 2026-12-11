# Stanford Seminar - Designing Human-Centered AI Systems for Human-AI Collaboration

**Human-AI Interaction** · Clase 3 de 4 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=JcI7V6Rs7cA)

## Resumen

La charla de Tao Wang (IBM Research y Stanford) analiza por qué fallan muchos sistemas de IA en el mundo real, como el caso de salud de IBM, y propone diseñar la IA como colaboradora y no como competidora del humano. Presenta tres casos de estudio: apoyo emocional en una comunidad online para embarazadas, lectura de cuentos con niños y AutoML inspirado en el trabajo colaborativo de científicos de datos.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Human-AI collaboration, Diseño centrado en el usuario (UCD), Brecha entre ML y HCI, Human-in-the-loop, AI-in-the-loop, Sistema de apoyo emocional con moderación humana, Experimento de campo con grupo control, Explicaciones con attention, Story Buddy y generación de preguntas, AutoML, Over-reliance y segunda opinión, Sesgos sociales en cuentos infantiles

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JcI7V6Rs7cA) | **Presentación del orador y su trayectoria** | Tao Wang presenta su perfil entre IBM Research, Stanford y Northeastern y sus líneas de investigación en HCI e IA. |
| [01:12](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=72s) | **Por qué fallan los sistemas de IA en la práctica** | Se revisan fracasos como el caso de salud de IBM, los ciclos de auge y caída de la IA y casos como Clippy y Tay. |
| [05:23](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=323s) | **IA como competidor vs. colaborador del médico** | Se argumenta que los médicos rechazan la IA cuando la perciben como reemplazo, y se define la human-AI collaboration como objetivo de diseño. |
| [07:25](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=445s) | **Brecha entre investigadores de ML y de HCI** | Se describe la desconexión entre quienes mejoran modelos y quienes estudian usuarios, y el método de user-centered design para cerrar ese circuito. |
| [09:36](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=576s) | **Tres líneas de trabajo: salud, educación y data science** | Se presentan los tres casos de estudio y los enfoques de investigación que ilustra cada uno, incluido el closing the loop. |
| [10:37](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=637s) | **Diseño centrado en usuarios en comunidad online de embarazadas** | Se analizan publicaciones y respuestas de la comunidad con codificación cualitativa para identificar necesidades de apoyo emocional y tiempos de respuesta. |
| [13:42](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=822s) | **Arquitectura human-in-the-loop del chatbot de apoyo** | Se describen los cinco módulos del sistema, incluido el clasificador de tipo de apoyo y el generador de respuestas neuronal entrenado con dos años de datos. |
| [16:16](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=976s) | **Experimento de campo de siete días en la comunidad** | Se comparan 3400 publicaciones asignadas al grupo control y al grupo experimental, con moderación humana de las respuestas de la IA. |
| [17:20](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=1040s) | **Resultados emocionales y caída de valencia positiva** | Se muestra que la IA reduce la negatividad emocional, y que las respuestas humanas bajan la valencia positiva, con una hipótesis temporal sin probar. |
| [18:55](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=1135s) | **Preguntas sobre identidad del bot y sostenibilidad** | Se discute por qué no se reveló que era IA, la necesidad de supervisión continua y el riesgo de simular interacción social a costo cero. |
| [24:13](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=1453s) | **Impacto del bot en la actividad de toda la comunidad** | Se muestra que tras una respuesta oportuna de la IA, los intervalos entre respuestas humanas se acortan y la comunidad se vuelve más activa. |
| [28:56](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=1736s) | **Story Buddy: asistente para lectura de cuentos** | Se presenta el sistema que ayuda a padres y niños con la lectura, y el experimento 2x2 con 120 niños de 3 a 6 años. |
| [31:33](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=1893s) | **Resultados de comprensión lectora y desafíos técnicos** | Se reporta que la conversación interactiva mejora la comprensión, y se enumeran los desafíos de curaduría de contenido y escalado técnico. |
| [33:34](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2014s) | **Dataset de preguntas educativas y modelo de generación** | Se explica la creación de un dataset con expertos en educación y la adaptación de un modelo sequence-to-sequence basado en Transformers. |
| [37:13](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2233s) | **Diseño de interfaz que deja decidir al adulto** | Se muestran explicaciones con attention sobre las oraciones usadas y un flujo donde padres y docentes editan o descartan las preguntas generadas. |
| [39:21](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2361s) | **AutoML inspirado en el flujo de científicos de datos** | Se mapea el ciclo de vida de data science con stakeholders y se presenta IBM AutoML, que selecciona algoritmos, hiperparámetros y pipelines. |
| [43:00](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2580s) | **Democratización de la IA y trabajo futuro** | Se plantean como líneas futuras la IA para equipos, la interacción multimodal y la accesibilidad para usuarios sin programación. |
| [44:34](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2674s) | **Detección de sesgos sociales en cuentos infantiles** | Se describe la anotación de cuentos de Gutenberg para detectar estereotipos de género y la idea de una herramienta NLP de apoyo a autores. |
| [46:40](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2800s) | **Anotación de datos con humanos y AI-in-the-loop** | Se presenta una herramienta de anotación con active learning y weak supervision, y el cambio de human-in-the-loop a AI-in-the-loop en flujos de trabajo. |
| [49:14](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=2954s) | **Over-reliance, segunda opinión y cierre de la charla** | Se discuten los problemas de sobreconfianza y subconfianza en la IA, y se cierra proponiendo que la IA se integre a un flujo humano de múltiples etapas. |
| [51:21](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=3081s) | **Preguntas sobre interfaces más allá del chat** | Se consulta por interfaces novedosas, y el orador menciona la multimodalidad como próximo paso para el cuento con imágenes y video. |
| [53:24](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=3204s) | **Preguntas sobre la identidad revelada y la persona usada** | Se aclara que el bot operó con una persona de usuario sin revelar su naturaleza, y se propone un experimento futuro que compare condiciones de revelación. |
| [55:29](https://www.youtube.com/watch?v=JcI7V6Rs7cA&t=3329s) | **Qué debe saber un diseñador para trabajar con IA** | Se sostiene que el UCD sigue vigente, pero que los diseñadores necesitan fundamentos de IA para colaborar con ingenieros y evitar sobre o subestimar capacidades. |
