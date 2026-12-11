# Lecture 8: Agents, Prompts, and RAG

**CS230 — Deep Learning (Otoño 2025)** · Clase 7 de 9 · 1 h 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=k1njvbBmfsw)

## Resumen

Clase de CS230 sobre cómo mejorar aplicaciones con LLMs más allá del modelo base. Recorre prompt engineering (templates, few-shot, chaining, LLM judges), fine-tuning, RAG, workflows agénticos con memoria, tools y MCP, evals sobre un caso de soporte al cliente y sistemas multi-agente. Cierra con tendencias en IA como arquitecturas nuevas, multimodalidad y la velocidad del campo.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** prompt templates, few-shot prompting, chain of thought, prompt chaining, LLM as judge, RAG, HyDE, vector database, agentic workflows, MCP, memoria de trabajo y archival, evals y LLM traces, sistemas multi-agente

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k1njvbBmfsw) | **Introducción y agenda de la clase** | Se presenta el objetivo de la clase, ir más allá del modelo base con técnicas de prompting, RAG, agentes y evals, y la agenda. |
| [03:42](https://www.youtube.com/watch?v=k1njvbBmfsw&t=222s) | **Limitaciones de los LLMs base** | Se discuten falta de conocimiento de dominio, información desactualizada, dificultad de control, bajo rendimiento en tareas específicas y límites de contexto como el needle in a haystack. |
| [14:16](https://www.youtube.com/watch?v=k1njvbBmfsw&t=856s) | **Debate sobre RAG y dos ejes de mejora** | Se introduce RAG frente a contextos largos y se plantea mejorar el modelo base o la ingeniería alrededor de él. |
| [18:29](https://www.youtube.com/watch?v=k1njvbBmfsw&t=1109s) | **Estudio BCG: centauros, cyborgs y frontera irregular** | Un estudio con consultores muestra dónde la IA ayuda y dónde no, y el valor de saber promptear. |
| [21:40](https://www.youtube.com/watch?v=k1njvbBmfsw&t=1300s) | **Principios de diseño de prompts** | Se mejora un prompt con contexto, roles, reflexión, chain of thought y prompt templates personalizables. |
| [27:57](https://www.youtube.com/watch?v=k1njvbBmfsw&t=1677s) | **Zero-shot vs few-shot prompting** | Se alinea el modelo con ejemplos en el prompt para clasificar el tono de reseñas, y se habla del largo de contexto útil. |
| [32:13](https://www.youtube.com/watch?v=k1njvbBmfsw&t=1933s) | **Prompt chaining y debugging por pasos** | Dividir un prompt complejo en una cadena permite depurar y optimizar cada paso, con el costo de mayor latencia. |
| [38:00](https://www.youtube.com/watch?v=k1njvbBmfsw&t=2280s) | **Testing de prompts y LLM judges** | Se explican comparaciones manuales y automáticas con herramientas como Promptfoo, y jueces LLM por pares, con rúbrica o por puntaje. |
| [41:11](https://www.youtube.com/watch?v=k1njvbBmfsw&t=2471s) | **Fine-tuning y por qué evitarlo** | Se exponen sus costos, el riesgo de overfitting y el ejemplo del modelo ajustado con Slack que se comporta como una persona. |
| [44:47](https://www.youtube.com/watch?v=k1njvbBmfsw&t=2687s) | **RAG: arquitectura básica** | Se explica cómo embeddings, vector database, retrieval y un prompt template fundamentan las respuestas en documentos. |
| [50:26](https://www.youtube.com/watch?v=k1njvbBmfsw&t=3026s) | **Mejoras de RAG: chunking y HyDE** | Se presentan técnicas para documentos largos y para acercar la consulta del usuario a los documentos. |
| [53:36](https://www.youtube.com/watch?v=k1njvbBmfsw&t=3216s) | **Workflows agénticos y cambio de paradigma** | Se define agentic AI según Andrew Ng y se contrasta el software determinístico con el difuso, con ejemplos de Workera y McKinsey. |
| [1:06:55](https://www.youtube.com/watch?v=k1njvbBmfsw&t=4015s) | **Componentes de un agente: memoria, tools y MCP** | Se describen prompts, memoria de trabajo y archival, tools, niveles de autonomía y el Model Context Protocol frente a APIs directas. |
| [1:17:31](https://www.youtube.com/watch?v=k1njvbBmfsw&t=4651s) | **Ejemplo del agente de viajes y cómo evaluarlo** | Se recorre un workflow paso a paso y se discuten métricas objetivas y subjetivas, y jueces LLM para tono. |
| [1:25:38](https://www.youtube.com/watch?v=k1njvbBmfsw&t=5138s) | **Caso de estudio: agente de soporte al cliente** | Se descompone la tarea, se diseña el workflow y se plantean evals end to end, por componente, cuantitativas y cualitativas con traces. |
| [1:34:25](https://www.youtube.com/watch?v=k1njvbBmfsw&t=5665s) | **Sistemas multi-agente y casa inteligente** | Se discuten paralelismo, reutilización y patrones jerárquicos o planos con un ejercicio de agentes para el hogar. |
| [1:43:08](https://www.youtube.com/watch?v=k1njvbBmfsw&t=6188s) | **Tendencias en IA y cierre** | Se tratan el posible plateau de los LLMs, la búsqueda de arquitecturas, la multimodalidad, la combinación de métodos y la rapidez del campo. |
