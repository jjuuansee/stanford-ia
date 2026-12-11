# Lecture 14 - T5 and Large Language Models

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 14 de 23 · 1 h 35 min · [Ver en YouTube](https://www.youtube.com/watch?v=iHWkLvoSpTg)

## Resumen

Colin Raffel presenta cinco trabajos sobre grandes modelos de lenguaje, centrados en T5, que trata todas las tareas de NLP como problemas text-to-text. Repasa los resultados de comparar métodos de transfer learning en un mismo entorno, la extensión multilingüe (mT5), el conocimiento y la memorización que los modelos adquieren en el preentrenamiento, y las modificaciones de arquitectura del transformer que realmente mejoran el rendimiento.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** transfer learning, fine-tuning, text-to-text, span corruption, C4 (Colossal Clean Crawl Corpus), encoder-decoder, multi-task learning, mT5 y mC4, closed-book question answering, salient span masking, memorización en LLMs, modificaciones del transformer

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iHWkLvoSpTg) | **Presentación del orador y temario de la charla** | Se presenta a Colin Raffel, su trayectoria en Google Brain y el TEMA de la charla: cinco trabajos sobre LLMs. |
| [03:47](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=227s) | **Transfer learning y el problema de comparar métodos** | Se explica el esquema de preentrenamiento no supervisado seguido de fine-tuning y por qué es difícil comparar los muchos métodos propuestos entre 2018 y 2019. |
| [07:23](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=443s) | **Formato text-to-text para todas las tareas NLP** | Se muestra cómo clasificación, regresión (STSb) y resumen se convierten en problemas de texto a texto, con prefijos de tarea y la respuesta a preguntas sobre la regresión. |
| [13:07](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=787s) | **Construcción del dataset C4 desde Common Crawl** | Se describe cómo se limpió el texto web de Common Crawl con heurísticas (filtro de idioma, deduplicación, retiro de código y placeholders) para obtener unos 750 GB de texto. |
| [16:19](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=979s) | **Objetivo span corruption y setup experimental baseline** | Se define el objetivo de enmascarar spans con tokens sentinela y se presenta el procedimiento baseline, con las tareas downstream (GLUE, SuperGLUE, CNN/DM, SQuAD y traducción). |
| [20:30](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=1230s) | **Resultados baseline y hiperparámetros fijos** | Se leen las tablas de resultados, se compara con no preentrenar y se justifica no ajustar hiperparámetros por método, con sus limitaciones. |
| [23:40](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=1420s) | **Arquitecturas y objetivos de preentrenamiento comparados** | Se comparan encoder-decoder, language model y prefix LM, y luego variantes del objetivo de preentrenamiento (BERT-style, MASS, span corruption, drop tokens). |
| [27:47](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=1667s) | **Calidad, tamaño y repetición de los datos de preentrenamiento** | Se muestra que C4 limpio supera al texto sin filtrar, que los datasets de dominio específico ayudan en algunas tareas y que repetir datos chicos produce overfitting. |
| [31:32](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=1892s) | **Multi-task learning y estrategias de mezcla** | Se analiza cómo muestrear datos de cada tarea al entrenar en múltiples tareas a la vez, con mezcla proporcional, uniforme y con temperatura. |
| [36:16](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=2176s) | **Cerrar la brecha multitarea y escalar con más cómputo** | Se compara multitarea con preentrenamiento seguido de fine-tuning por separado y se muestra que escalar tamaño o tiempo de entrenamiento mejora el rendimiento. |
| [38:49](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=2329s) | **Decisiones de diseño de T5 y resultados finales** | Se resumen las decisiones de diseño, los tamaños de modelo (small a 11B), la respuesta sobre el clasificador multitarea y los resultados de estado del arte, con el código liberado. |
| [43:37](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=2617s) | **Preguntas sobre prefijos, back translation y traducción** | Se responde qué pasa sin prefijo de tarea, qué es back translation, cómo se eligieron las longitudes máximas y por qué la traducción no se beneficia del preentrenamiento en inglés. |
| [47:47](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=2867s) | **mT5: modelo multilingüe y dataset mC4** | Se presenta mT5 entrenado sobre 101 idiomas con mC4, el muestreo con temperatura para idiomas de bajo recurso y los escenarios zero-shot, translate-train e in-language. |
| [52:29](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=3149s) | **Conocimiento en el modelo: closed-book QA y salient span masking** | Se evalúa cuánto conocimiento factual guarda el modelo respondiendo sin contexto externo y cómo el enmascarado de entidades mejora ese resultado. |
| [57:41](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=3461s) | **Calibración, alucinaciones y overlap de conocimiento** | Se responde cómo saber si una respuesta es inventada, cómo calibrar la confianza del modelo y si el conocimiento aprendido ya estaba en los datos de fine-tuning. |
| [1:01:19](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=3679s) | **Memorización de datos de entrenamiento en GPT-2** | Se describe el ataque de extracción de datos sobre GPT-2, las métricas basadas en perplexity y zlib, y ejemplos de información privada y URLs memorizadas. |
| [1:10:42](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=4242s) | **Modificaciones de la arquitectura transformer evaluadas** | Se evalúan decenas de variantes del transformer en el mismo setting de T5 y se concluye que casi ninguna mejora de forma significativa. |
| [1:19:07](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=4747s) | **Cierre, anuncio de UNC y preguntas sobre overfitting y sesgos** | Se cierra la charla, se anuncia el posgrado en UNC y se discute si los modelos grandes hacen overfitting y cómo medir sesgos con ataques de extracción. |
| [1:26:34](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=5194s) | **Preentrenamiento adaptativo al dominio (DAPT y TAPT)** | Se responde una pregunta sobre hacer varias etapas de preentrenamiento, citando el trabajo Don't Stop Pre-training y las preguntas abiertas sobre el curriculum. |
| [1:30:17](https://www.youtube.com/watch?v=iHWkLvoSpTg&t=5417s) | **Investigar con pocos recursos y dinámica de escala** | Se dan consejos para investigar sin grandes recursos, se propone el análisis y el entrenamiento distribuido comunitario, y se habla del ciclo tick-tock de la escala. |
