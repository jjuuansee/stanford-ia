# Distinct Modes of Generalization from Parameters and Context

**CS25 — Transformers United** · Clase 48 de 50 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=dJtHauhRasc)

## Resumen

Andrew Lampinen (Anthropic, ex Google DeepMind) presenta investigaciones sobre cómo los modelos de lenguaje generalizan a partir de lo que aprendieron en sus parámetros y de lo que reciben en el contexto. Muestra que el contexto generaliza mejor en relaciones como las reversiones, y propone tres caminos para cerrar esa brecha: augmentación offline, retrieval episódico y razonamiento aprendido con RL. Al final relaciona estos hallazgos con la memoria hipocampal y la neocorteza.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** in-context learning, fine-tuning, reversal curse, generalización latente, data augmentation sintética, retrieval episódico, chain of thought, RL para razonamiento, memoria paramétrica vs. contextual, data processing inequality, co-ocurrencias estadísticas, complementariedad cortex-hipocampo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dJtHauhRasc) | **Presentación del speaker y pregunta de fondo** | Se presenta a Andrew Lampinen y se plantea la pregunta de qué principios computacionales comparten la inteligencia natural y la artificial. |
| [01:09](https://www.youtube.com/watch?v=dJtHauhRasc&t=69s) | **Aprender en parámetros vs. aprender en contexto** | Se distinguen los dos modos en que un modelo de lenguaje aprende: optimizar parámetros sobre un corpus grande y usar información presente en el contexto. |
| [03:12](https://www.youtube.com/watch?v=dJtHauhRasc&t=192s) | **Reversal curse y la generalización de relaciones** | Se presenta el paper de la reversal curse, donde el fine-tuning en una dirección no permite responder la relación inversa, algo que en el chat sí funciona bien. |
| [05:18](https://www.youtube.com/watch?v=dJtHauhRasc&t=318s) | **Fine-tuning vs. contexto en reversiones y silogismos** | Se comparan modelos con fine-tuning y modelos con todo el dataset en contexto: el segundo logra 99% en reversiones y generaliza mejor en silogismos. |
| [08:25](https://www.youtube.com/watch?v=dJtHauhRasc&t=505s) | **Entrenar desde cero reproduce la brecha de generalización** | Un modelo pequeño entrenado desde cero también falla en las reversiones held-out, lo que muestra un problema más fundamental; la sesión de preguntas cubre el tamaño de los datos y el uso de lenguajes formales. |
| [15:13](https://www.youtube.com/watch?v=dJtHauhRasc&t=913s) | **Información latente en los datos de entrenamiento** | Los datos transmiten contenido explícito y también información latente; la memoria paramétrica queda atada a cómo se expresó lo explícito, mientras que el contexto es más flexible. |
| [17:48](https://www.youtube.com/watch?v=dJtHauhRasc&t=1068s) | **Co-ocurrencias estadísticas, compresión y tres caminos** | Las co-ocurrencias pueden permitir generalizaciones sin razonamiento estructurado, con sus errores, y se discute si la compresión pierde información útil antes de introducir los tres caminos para cerrar la brecha. |
| [24:33](https://www.youtube.com/watch?v=dJtHauhRasc&t=1473s) | **Augmentación de datos con ICL antes del entrenamiento** | Se usa in-context learning para generar trazas de razonamiento que completan relaciones faltantes, y luego se destila todo en el modelo mediante fine-tuning. |
| [26:08](https://www.youtube.com/watch?v=dJtHauhRasc&t=1568s) | **Datos sintéticos y el data processing inequality** | Se argumenta que la augmentación no crea información nueva sino que vuelve explícita la información latente, y se citan trabajos de Lombrozo y de Ermon. |
| [27:44](https://www.youtube.com/watch?v=dJtHauhRasc&t=1664s) | **Retrieval episódico como memoria en contexto** | Con un oráculo de memoria episódica (recall perfecto, precisión imperfecta) se traen documentos al contexto y mejora la generalización en reversiones. |
| [31:53](https://www.youtube.com/watch?v=dJtHauhRasc&t=1913s) | **RL para regenerar información en el chain of thought** | Se entrena con RL a los modelos para reconstruir en su razonamiento la información necesaria; funciona bien en silogismos pero poco en reversiones. |
| [37:08](https://www.youtube.com/watch?v=dJtHauhRasc&t=2228s) | **Costos y tradeoffs de los tres métodos** | La augmentación offline es cara en entrenamiento pero gratis en test, mientras que el retrieval y el razonamiento agregan costo de inferencia. |
| [40:45](https://www.youtube.com/watch?v=dJtHauhRasc&t=2445s) | **Conclusión y paralelo con hipocampo y neocorteza** | Se propone que la inteligencia natural combina consolidación paramétrica con memoria episódica, con evidencia de replay offline y online en el hipocampo. |
| [44:26](https://www.youtube.com/watch?v=dJtHauhRasc&t=2666s) | **Agradecimientos y apertura de preguntas** | Cierre de la charla con agradecimientos a colaboradores y comienzo de la ronda de preguntas, en línea y presencial. |
| [45:58](https://www.youtube.com/watch?v=dJtHauhRasc&t=2758s) | **Sensibilidad al tamaño de contexto y a las palabras** | Se responde sobre el efecto del largo de contexto, el reemplazo de nombres reales por palabras sin sentido y la ausencia de experimentos con sparsity. |
| [49:41](https://www.youtube.com/watch?v=dJtHauhRasc&t=2981s) | **Aprendizaje lento, memoria rápida y consolidación** | Se explica por qué la neocorteza aprende despacio para generalizar, mientras el episodio se guarda rápido y se reproduce, y por qué los modelos son demasiado sensibles al contexto. |
| [52:58](https://www.youtube.com/watch?v=dJtHauhRasc&t=3178s) | **Aprendizaje continuo y rendimiento de la augmentación** | Se responde sobre aprendizaje continuo a partir de feedback y se explica por qué la augmentación puede superar a ICL al muestrear más trazas de razonamiento. |
| [55:11](https://www.youtube.com/watch?v=dJtHauhRasc&t=3311s) | **Datos abstractos y el rol de la estadística** | Se discute si preentrenar con datos abstractos daría toda la generalización posible, y por qué la estructura estadística ayuda a acotar inferencias útiles. |
| [59:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=3564s) | **Analogía entre la atención y el hipocampo** | Se comparan la atención de transformers con la recuperación hipocampal y se señalan los límites de la analogía: la confabulación y la generación de recuerdos. |
| [1:03:35](https://www.youtube.com/watch?v=dJtHauhRasc&t=3815s) | **Constitución del modelo y consistencia del contexto** | Una pregunta sobre system prompts muestra que el contexto con información inconsistente dificulta garantizar la confiabilidad del comportamiento. |
| [1:05:40](https://www.youtube.com/watch?v=dJtHauhRasc&t=3940s) | **Tradeoffs de cómputo y leyes de escalado** | Se comenta que el balance entre cómputo de entrenamiento, cómputo de inferencia y augmentación requeriría nuevas leyes de escalado. |
| [1:07:17](https://www.youtube.com/watch?v=dJtHauhRasc&t=4037s) | **Costos, alucinaciones y prompts de augmentación** | Se analizan el costo de la augmentación (unas diez veces mayor), el efecto de las alucinaciones independientes, la regularización del fine-tuning y la dependencia de los prompts, y se cierra la sesión de preguntas. |
