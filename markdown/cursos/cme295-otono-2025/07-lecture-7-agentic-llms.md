# Lecture 7 - Agentic LLMs

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 7 de 9 · 1 h 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=h-7S6HNq0Vg)

## Resumen

Clase 7 del curso CME295 sobre cómo conectar un LLM con el mundo exterior. Cubre RAG (chunking, retrieval en dos etapas, métricas de ranking), tool calling y su entrenamiento, selección de herramientas, MCP, agentes con el loop ReAct, el protocolo Agent2Agent y riesgos de seguridad.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** RAG, chunking, embeddings, bi-encoder vs cross-encoder, BM25, prompt caching, NDCG, tool calling, MCP, ReAct, Agent2Agent, data exfiltration

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=h-7S6HNq0Vg) | **Repaso: modelos de razonamiento y GRPO** | Se recuerda cómo los reasoning models generan una cadena de razonamiento, el entrenamiento con GRPO y el length bias (DAPO, GRPO Done Right). |
| [05:20](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=320s) | **Motivación: límites del conocimiento del LLM** | Se plantea que el LLM solo conoce lo visto hasta el knowledge cutoff y se presentan los dos ejes de la clase: conocimiento actualizado y acciones. |
| [07:55](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=475s) | **Por qué no meter todo en el prompt** | Se descartan el re-entrenamiento y el prompt gigante por regresiones, contexto limitado, needle in a haystack y costo por token. |
| [15:00](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=900s) | **Idea de RAG: retrieve, augment, generate** | Se presentan los tres pasos de Retrieval Augmented Generation y la importancia de la calidad del retrieval. |
| [19:20](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=1160s) | **Knowledge base: chunks y embeddings** | Se arma la base de conocimiento dividiendo documentos en chunks y eligiendo tamaño de embedding, tamaño de chunk y overlap. |
| [23:40](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=1420s) | **Candidate retrieval con bi-encoder y BM25** | Primera etapa de recuperación con similitud coseno, approximate nearest neighbor, Sentence-BERT y combinación híbrida con BM25. |
| [37:50](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=2270s) | **Mejoras: HyDE y contextual chunks** | Se ven HyDE para alinear query y documentos, y la contextualización de chunks con un LLM abaratada por prompt caching. |
| [44:50](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=2690s) | **Re-ranking con cross-encoder** | La segunda etapa puntúa query y chunk juntos en un cross-encoder para ordenar mejor los candidatos. |
| [47:40](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=2860s) | **Métricas de ranking: NDCG, MRR, precision y recall** | Se explican las métricas para evaluar un retriever y benchmarks como MTEB. |
| [59:30](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=3570s) | **Tool calling: definición y flujo** | Se define tool/function calling con el ejemplo de buscar un teddy bear y los tres pasos: predecir la llamada, ejecutarla y responder. |
| [1:11:00](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=4260s) | **Cómo entrenar el uso de herramientas** | Se describen los pares de SFT para la llamada y la respuesta final, y la alternativa de una explicación en el prompt optimizada con un reasoning model. |
| [1:20:30](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=4830s) | **Tipos de tools y problemas de escala** | Se muestran categorías de herramientas (información, cómputo, acciones) y los problemas de tener demasiadas tools en el contexto. |
| [1:26:20](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=5180s) | **Tool selection y estándar MCP** | Se propone un selector de herramientas previo y se presenta el Model Context Protocol con servers, tools, prompts y resources. |
| [1:31:55](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=5515s) | **Agentes y el loop ReAct** | Se define agente y se recorre el ciclo observe-plan-act con el ejemplo del teddy bear con frío. |
| [1:39:00](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=5940s) | **Múltiples agentes y protocolo Agent2Agent** | Se plantea la comunicación entre agentes y el estándar A2A de Google con skills, estado y cancelación. |
| [1:42:00](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=6120s) | **Seguridad en sistemas agénticos** | Se discuten riesgos como data exfiltration y mitigaciones en entrenamiento e inferencia, con el Agent Safety Bench y un caso reciente de ciberataque. |
| [1:46:20](https://www.youtube.com/watch?v=h-7S6HNq0Vg&t=6380s) | **Consejos prácticos y cierre** | Se recomienda empezar simple con el modelo más capaz, mirar los reasoning chains y usar agentes de coding sin dejar de aprender los fundamentos. |
