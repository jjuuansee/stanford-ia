# Lecture 18 - Future of NLP + Deep Learning

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 18 de 23 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=2t7Q9WVUaf8)

## Resumen

Clase de Christopher Manning (CS224N, 2021) sobre el futuro del NLP con deep learning. Repasa GPT-3 y el aprendizaje in-context, las limitaciones de los modelos grandes en composicionalidad y generalización, y cómo evaluar mejor con dynamic benchmarks y language grounding. Cierra con consejos prácticos para investigar y depurar redes neuronales.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** GPT-3, in-context learning, few-shot learning, escalado de modelos, self-supervised learning, composicionalidad, systematicity, compound divergence, dynamic benchmarks, language grounding, debugging de redes neuronales, gradient clipping

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2t7Q9WVUaf8) | **Logística del curso y agenda de la clase** | Se repasan fechas de entrega de reacciones, reportes del proyecto y la agenda de la clase. |
| [01:08](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=68s) | **Receta de representation learning con datos sin etiquetar** | Se presenta la receta general de tres pasos (convertir datos a secuencias, definir la loss y entrenar con muchos datos) que sirve para casi cualquier modalidad. |
| [03:14](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=194s) | **GPT-3: escala, arquitectura y demos de in-context learning** | Se compara el tamaño de los modelos con cerebros, se describe la arquitectura de GPT-3 y se muestran ejemplos de few-shot con bash, bases de datos y blending de conceptos. |
| [11:41](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=701s) | **Limitaciones de GPT-3 en razonamiento y analogías** | Se muestra que el modelo falla en analogías copycat con repeticiones no vistas, en razonamiento lógico y matemático, y que no puede actualizarse de forma permanente. |
| [13:18](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=798s) | **Prompting, few-shot y transfer learning: preguntas** | Se aclara que in-context learning es un modelo de lenguaje que concatena ejemplos x,y en el contexto sin actualizar parámetros, a diferencia del fine-tuning. |
| [21:17](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=1277s) | **Systematicity y composicionalidad del lenguaje** | Se define systematicity y composicionalidad (el significado de una expresión depende de sus partes) y se dan ejemplos donde el lenguaje lo cumple y donde no. |
| [24:23](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=1463s) | **Medir composicionalidad y splits con compound divergence** | Se propone medir la composicionalidad comparando las representaciones con una red explícitamente composicional, y luego crear splits de train/test que prueben generalización sistemática. |
| [33:22](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=2002s) | **Dynamic benchmarks para evaluar modelos** | Se explica la idea de benchmarks que cambian en el tiempo, donde humanos crean ejemplos que el modelo no resuelve y se reentrena en un ciclo continuo. |
| [37:29](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=2249s) | **Language grounding y límites de aprender solo de texto** | Se discute si el significado puede aprenderse solo de la forma, y se propone sumar video, imágenes, entornos interactivos y mundo social según las world scopes. |
| [41:19](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=2479s) | **Consejos para investigar en NLP** | Se recomienda leer ampliamente (incluido NLP estadístico previo a 2010), estudiar matemática y lingüística, y usar herramientas como scripting, control de versiones y experiment tracking. |
| [42:54](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=2574s) | **Debugging de modelos y consejos para el proyecto final** | Se dan pautas para depurar: usar asserts, overfitting de un dataset chico, revisar gradientes, aplicar gradient clipping y usar breakpoints con pdb. |
| [46:33](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=2793s) | **CLIPS, transfer de texto a visión y cierre** | Se invita a aplicar al programa CLIPS, se resume el progreso del campo y se responde si un modelo preentrenado en texto transfiere a imágenes. |
| [50:13](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=3013s) | **Diferencias entre CS224N y CS224U** | Se explica que CS224U se enfoca en natural language understanding (semantic parsing, extracción de relaciones, grounded learning) mientras esta clase tiene más NLP general. |
| [53:57](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=3237s) | **DynaBench, crowdsourcing y contexto largo** | Se presenta DynaBench para crowdsourcing de benchmarks adversariales y se discuten transformers de contexto largo como Reformer y Transformer XL combinados con escala. |
| [56:55](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=3415s) | **Adquisición del lenguaje infantil e innatismo** | Se debate si los niños aprenden por interacción y feedback o si el lenguaje es innato según Chomsky, y se comparan con el aprendizaje de los modelos. |
| [1:09:52](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=4192s) | **Feedback, curriculum learning y temas no cubiertos** | Se discute qué falta para dar feedback tipo humano a los sistemas, el rol del curriculum learning y qué temas de NLU y generación no se vieron. |
| [1:14:35](https://www.youtube.com/watch?v=2t7Q9WVUaf8&t=4475s) | **Comunicación emergente, self-play y aspecto social del lenguaje** | Se mencionan trabajos de emergent communication con self-play y language drift, y se cierra señalando que el uso social del lenguaje es una parte clave que los asistentes virtuales no cubren. |
