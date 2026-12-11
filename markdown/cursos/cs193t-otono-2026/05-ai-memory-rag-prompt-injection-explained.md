# AI Memory, RAG & Prompt Injection Explained

**CS193T — Thinking with AI (Otoño 2026)** · Clase 5 de 7 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=8Ok6ZYILp2Q)

## Resumen

Clase 3 de CS193T sobre cómo gestionar la memoria y el contexto de la IA: preferencias guardadas, memorias automáticas entre chats, RAG, Skills y Gems. También se ven la retención estratégica de información y la vulnerabilidad de prompt injection cuando el modelo incorpora documentos de la web a la context window.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** context window, system prompt, memoria entre chats, preferencias personalizadas, RAG, context rot, knowledge conflicts, Skills y Gems, strategic withholding, prompt injection, red teaming, conectores y agentes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8Ok6ZYILp2Q) | **Introducción y herramientas de la clase** | Se presentan las herramientas que se usarán (ChatGPT, Claude Cowork, Gemini, Gemini notebook) y el tema de la clase: memoria y contexto. |
| [01:06](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=66s) | **Guardar preferencias en ChatGPT** | Cómo configurar la personalización en ChatGPT (tono, emoji, headers) y un campo libre que funciona como parte del system prompt. |
| [03:19](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=199s) | **System prompt de Claude e instrucciones propias** | Se analiza el pasaje del system prompt de Claude sobre formato y se muestra cómo sobrescribirlo con las instrucciones personalizadas. |
| [06:36](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=396s) | **Memoria automática entre chats** | ChatGPT, Claude y Gemini extraen información de tus chats y la inyectan en nuevos contextos; se puede inspeccionar y desactivar. |
| [09:17](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=557s) | **Importar memorias a Gemini** | El prompt de Gemini para migrar memorias desde ChatGPT es un buen ejemplo de scope of work detallado. |
| [11:27](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=687s) | **Qué hay dentro de la context window** | Se repasa el diagrama: system prompt, settings, memorias, documentos subidos y búsquedas web, todo como una única secuencia contigua de tokens. |
| [15:10](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=910s) | **Privacidad del historial de chat** | Las memorias viven en el contexto y no en los weights, pero el historial podría usarse para entrenar modelos futuros; las licencias de Stanford lo impiden. |
| [18:56](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=1136s) | **RAG como memoria externa** | Retrieval augmented generation permite usar un data store enorme y traer a la context window solo los documentos relevantes, evitando context rot. |
| [21:02](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=1262s) | **Calidad de fuentes y conflictos de conocimiento** | El paper sobre Adaptive Chameleon y Stubborn Sloth muestra que los modelos pueden confiar de más o de menos en el RAG frente a su entrenamiento. |
| [24:12](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=1452s) | **Discusión: ¿chameleon o sloth?** | Se debate cuándo cada comportamiento es deseable y quién decide qué es correcto, con el ejemplo de material antivacunas. |
| [28:25](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=1705s) | **Skills y Gems para tareas repetibles** | Claude Skills y Gemini Gems guardan prompts y contexto reutilizables; hay repositorios compartidos y ejemplos como el de identidad visual de Stanford. |
| [35:24](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=2124s) | **Cómo funcionan técnicamente los Skills** | Los Skills y Gems son solo más texto en la context window, entre el system prompt y tu prompt, sin modificar weights. |
| [36:32](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=2192s) | **Strategic withholding** | Omitir información a propósito reduce el sesgo sycophantic, permite probar si un documento se sostiene solo y preserva diversidad en brainstorming. |
| [43:00](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=2580s) | **Costo en tokens del contexto** | Se aclara que se cobran sobre todo los output tokens, pero el chain of thought que razona sobre todo el contexto infla el consumo. |
| [44:39](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=2679s) | **Sin frontera entre system prompt y prompt** | El system prompt no vive en un espacio privilegiado, así que el usuario puede sobrescribirlo y se habla de red teaming. |
| [50:31](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=3031s) | **Prompt injection desde documentos web** | Los documentos web traídos al contexto pueden contener instrucciones maliciosas que el modelo obedece como si fueran del usuario. |
| [53:44](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=3224s) | **Preguntas sobre mitigaciones y conectores** | El daño real depende de los conectores (email, archivos); se discuten texto oculto, web search desactivado por defecto y diferencias entre RAG y búsqueda web. |
| [59:06](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=3546s) | **Agentes y defensas contra prompt injection** | El riesgo crece con la IA agentic, y las empresas combaten el problema con fine-tuning y guardrails, aunque el riesgo nunca desaparece. |
| [1:02:19](https://www.youtube.com/watch?v=8Ok6ZYILp2Q&t=3739s) | **Cómo armar un RAG en la práctica** | Subir un documento al chat es un RAG rudimentario; Gemini notebook está diseñado como RAG y se usará en el tutorial. |
