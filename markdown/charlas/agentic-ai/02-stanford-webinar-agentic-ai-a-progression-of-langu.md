# Stanford Webinar - Agentic AI: A Progression of Language Model Usage

**Agentic AI** · Clase 2 de 2 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=kJLiOGle3Lw)

## Resumen

Charla de Inso (Stanford) que recorre la progresión del uso de language models: cómo se entrenan (preentrenamiento y posentrenamiento), las buenas prácticas de prompting y las limitaciones típicas como alucinaciones o falta de datos propios. Luego presenta RAG, tool usage y los patrones de agentic AI (reflection, planning, multi-agente), con ejemplos y una ronda de preguntas del público.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Next-token prediction, Preentrenamiento y posentrenamiento, Instruction tuning, RLHF, Prompt engineering, Chain of thought, Prompt chaining, Alucinaciones, RAG con embeddings y vector database, Tool usage / function calling, ReAct (razonamiento + acción), Patrones de reflection, planning y multi-agente, LLM as a judge

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kJLiOGle3Lw) | **Introducción y agenda del webinar** | Presentación de la charla y del recorrido: overview de LLMs, limitaciones, métodos de mejora y agentic AI. |
| [00:42](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=42s) | **Qué es un language model y cómo se entrena** | Se explica la predicción de la siguiente palabra, la probabilidad sobre el vocabulario y la etapa de preentrenamiento con corpus masivos. |
| [03:20](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=200s) | **Instruction following y RLHF** | Posentrenamiento con datasets de instrucciones (solo se calcula la pérdida sobre la respuesta) y alineación con preferencias humanas mediante reinforcement learning. |
| [04:55](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=295s) | **Uso de LLMs: aplicaciones y acceso por API** | Ejemplos de aplicaciones cotidianas (coding assistants, copilots, chatbots) y formas de usarlos: API en la nube o hosting local en modelos chicos. |
| [05:57](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=357s) | **Llamadas por API y manejo de la salida** | Cómo se arma el input en texto libre, se envía al proveedor y el software parsea la respuesta, pudiendo encadenar nuevas llamadas. |
| [07:00](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=420s) | **Buenas prácticas de prompting** | Instrucciones claras y descriptivas, ejemplos few-shot y un ejemplo de por qué el modelo no lee la mente. |
| [10:13](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=613s) | **Contexto y referencias para evitar alucinaciones** | Se muestra un template que obliga al modelo a responder solo con la referencia provista y a decir cuando no encuentra la respuesta. |
| [11:48](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=708s) | **Chain of thought y encadenamiento de prompts** | Pedir al modelo que razone o resuelva su propia solución antes de comparar, y dividir tareas complejas en prompts encadenados. |
| [14:27](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=867s) | **Trazabilidad, logging y evaluación automática** | Importancia de registrar logs desde el inicio y de evaluar con pares pregunta-respuesta de referencia, usando LLM as a judge en lugar de humanos. |
| [17:06](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1026s) | **Prompt router según tipo de consulta** | Un router detecta la intención del input y lo deriva a un prompt y un modelo adecuados, bajando costos y mejorando la respuesta. |
| [18:10](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1090s) | **Q&A: cantidad de datos para fine-tuning** | Respuesta sobre empezar con unas decenas de ejemplos, probar el comportamiento y sumar datos (incluso sintéticos) según los resultados. |
| [20:45](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1245s) | **Limitaciones de los LLMs** | Alucinaciones, knowledge cutoff, falta de atribución, privacidad de datos propios y límite de longitud de contexto con su costo y latencia. |
| [23:29](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1409s) | **RAG: embeddings, búsqueda por vecinos y Graph RAG** | Indexar documentos en chunks con embeddings, buscar los K más cercanos a la consulta e inyectarlos en el prompt; también se mencionan alternativas como knowledge graphs. |
| [27:10](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1630s) | **Tool usage y function calling** | El modelo genera llamadas a funciones o código que el software ejecuta (por ejemplo una API de clima), y devuelve el resultado al modelo. |
| [29:44](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=1784s) | **LM agéntico, ReAct y planificación** | Definición de agentic LM como sistema que interactúa con el entorno, combinando razonamiento y acción, con un ejemplo de agente de soporte que descompone la consulta de reembolso. |
| [35:33](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=2133s) | **Flujos iterativos y aplicaciones reales de agentes** | Llamadas iterativas al modelo con herramientas externas para research, asistentes de software que proponen pull requests, y por qué los agentes amplían lo que puede hacer un modelo. |
| [38:46](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=2326s) | **Patrones de diseño: planning, reflection, tools y multi-agente** | Se describen los patrones de diseño agénticos y se ejemplifica reflection con un refactor de código en dos pasos. |
| [41:57](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=2517s) | **Multi-agente, ejemplo de domótica y cierre de la progresión** | Varios agentes con distintos personajes coordinados por scaffolding (clima, luces) y resumen de que el uso agéntico extiende las prácticas simples de LLMs. |
| [45:09](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=2709s) | **Q&A: evaluación de agentes con LLM as a judge** | Se propone evaluar con un patrón de reflexión, donde una segunda llamada revisa el juicio inicial, para mejorar la evaluación de agentes. |
| [47:49](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=2869s) | **Q&A: cuándo usar agentes y cómo empezar simple** | Recomendación de probar primero un uso simple del modelo y sumar llamadas iterativas o fine-tuning solo si el caso lo requiere. |
| [50:30](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=3030s) | **Q&A: alucinaciones, ética y guardrails** | Las alucinaciones son inherentes a la generación probabilística; se mitigan con clasificadores y modelos chicos que filtran input y output. |
| [53:09](https://www.youtube.com/watch?v=kJLiOGle3Lw&t=3189s) | **Cómo empezar y recursos para seguir el campo** | Empezar en playgrounds de los proveedores, pasar luego a la API y seguir a expertos en X y YouTube, con un listado de cursos de referencia. |
