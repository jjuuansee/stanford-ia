# Lecture 14 - Insights between NLP and Linguistics

**CS224N — NLP with Deep Learning (2023)** · Clase 14 de 23 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=NvIWF82Fw4E)

## Resumen

Isabel, estudiante de PhD del grupo de NLP de Stanford, presenta un cambio de paradigma: con los large language models la lingüística ya no es un paso intermedio obligatorio, pero sigue sirviendo para entender qué aprenden estos modelos. Recorre estructura sintáctica, significado y construcciones, y termina con la diversidad de lenguas y el NLP multilingüe.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Gramática generativa y gramaticalidad, Composicionalidad, Análisis sintáctico (parsing), Benchmark COGS, Generalización composicional, Jabberwocky y tokenización por subpalabras, Embeddings contextuales y clustering por sentido, Construcciones idiomáticas, Animacidad y definitud (differential object marking), Tipología lingüística (SVO, evidenciales, verb-framing), Modelos BERT multilingües, Sesgo de datos en corpus multilingües

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NvIWF82Fw4E) | **Presentación y logística del proyecto final** | Isabel se presenta, anuncia los temas de la clase y recuerda que los hitos del proyecto vencen la semana siguiente. |
| [01:11](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=71s) | **Cambio de paradigma: rol de la lingüística en NLP** | Se plantea que los LLMs eliminaron el paso intermedio de análisis lingüístico y la pregunta de si ese conocimiento sigue siendo relevante. |
| [03:24](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=204s) | **Primer repaso: qué es el lenguaje humano** | Se explica la productividad infinita del lenguaje, la lengua de señas nicaragüense como caso de emergencia espontánea y la existencia de reglas abstractas que se aprenden de bebés. |
| [05:29](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=329s) | **Estructura sintáctica, constituyentes y gramaticalidad** | Se muestran árboles sintácticos, pruebas de constituyentes como sustitución y formación de preguntas, y la diferencia entre gramática prescriptiva y descriptiva. |
| [16:52](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=1012s) | **Gramaticalidad, significado y composicionalidad** | Se contrasta lo gramatical sin significado (Colorless green ideas) con lo significativo pero agramatical, y se propone el lenguaje como sistema composicional de reglas y léxico. |
| [18:29](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=1109s) | **Parsing tradicional frente a modelos de lenguaje** | Se compara el pipeline clásico de sintaxis, semántica y discurso con la capacidad de los LLMs de resolver el ejemplo de análisis de sentimiento sin esa estructura explícita. |
| [22:38](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=1358s) | **Generalización de palabras nuevas y benchmark COGS** | Se usan palabras inventadas (Jabberwocky) y el benchmark COGS para medir si los modelos generalizan estructuras sintácticas a nuevos roles, con resultados de alrededor del 80%. |
| [34:18](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=2058s) | **Relación entre sintaxis y rol semántico en modelos** | Se muestra con un clasificador lineal sobre embeddings que los modelos distinguen sujeto de objeto por capas, controlando la posición. |
| [39:31](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=2371s) | **Significado, animacidad y restricciones semánticas** | Se explica cómo la animacidad, la definitud y las preferencias de los verbos influyen en la sintaxis, y que los modelos reflejan estos gradientes. |
| [45:53](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=2753s) | **Idiomatismos y construcciones no composicionales** | Se presentan expresiones fijas como 'let alone' y 'a beautiful five days in Austin', y se compara la aceptabilidad de GPT-3 con la de humanos. |
| [55:23](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=3323s) | **Sentido de las palabras según el contexto** | Se muestra con el verbo 'break' cómo sus sentidos se separan en clusters a lo largo de las capas de RoBERTa, y se discute el balance entre abstracción y especificidad. |
| [1:02:16](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=3736s) | **Diversidad lingüística y NLP multilingüe** | Se revisan evidenciales, orden de palabras, morfología, tipología de movimiento y cómo los modelos multilingües comparten estructura entre lenguas. |
| [1:18:36](https://www.youtube.com/watch?v=NvIWF82Fw4E&t=4716s) | **Ética, lenguas de bajo recurso y cierre** | Se discuten los problemas de calidad de datos y de sobrecompartir parámetros en lenguas de bajo recurso, y se cierra con la utilidad de la lingüística para analizar modelos. |
