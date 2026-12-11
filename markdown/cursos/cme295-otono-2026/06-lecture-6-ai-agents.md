# Lecture 6 - AI Agents

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 6 de 8 · 1 h 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=nU2a2lm6vDE)

## Resumen

Clase sobre cómo los LLMs pasan de ser modelos que solo responden a agentes que acceden a información externa y ejecutan acciones. Cubre RAG (chunking, retrieval, re-ranking, métricas), tool calling, MCP, prompt caching, el paradigma ReAct, compaction, memoria y coding agents con skills, subagentes y agent swarms.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** RAG, chunking, bi-encoder, BM25, hybrid search, re-ranking (cross-encoder), NDCG, tool calling, MCP, prompt caching, ReAct, harness, compaction, long-term memory, coding agents, skills, agent swarms

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nU2a2lm6vDE) | **De ChatGPT a los coding agents** | Se motiva la clase con la evolución de la asistencia en código, desde prompts a agentes que resuelven tareas end-to-end. |
| [02:53](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=173s) | **Limitaciones de los LLMs vanilla** | Los LLMs solo conocen su training data (knowledge cutoff) y no pueden ejecutar acciones. |
| [05:26](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=326s) | **Por qué no meter todo en el prompt** | Se discuten el límite de contexto, la degradación con inputs largos (needle in a haystack) y el costo por token. |
| [09:13](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=553s) | **Idea de RAG y armado de la knowledge base** | Se explica retrieve-augment-generate y cómo se dividen documentos en chunks con embeddings, tamaño y overlap. |
| [15:38](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=938s) | **Candidate retrieval: bi-encoder, BM25 e híbrido** | Primer paso de recuperación con similitud semántica, keyword matching con BM25 y la combinación híbrida de rankings. |
| [24:14](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=1454s) | **Mejoras: HyDE, query rewriting y contextual chunks** | Técnicas para reducir la brecha query-documento y contextualizar chunks usando prompt caching. |
| [28:34](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=1714s) | **Re-ranking con encoder conjunto** | Segundo paso que pasa query y chunk juntos por un encoder para capturar relaciones entre tokens y puntuar relevancia. |
| [35:00](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=2100s) | **Métricas de evaluación de retrieval** | Se presentan NDCG@k, reciprocal rank, precision y recall para evaluar el ranking. |
| [40:59](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=2459s) | **Grep para código y preguntas sobre RAG** | En código conviene la búsqueda por coincidencia exacta con grep, y se responden dudas sobre el uso de los k chunks y vector databases. |
| [44:43](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=2683s) | **Tool calling: motivación y flujo de tres pasos** | Para datos en tiempo real y acciones se predice la llamada a una tool, se ejecuta en el backend y se devuelve la respuesta en lenguaje natural. |
| [50:32](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=3032s) | **Implementación y tipos de tools** | Funciones en Python con documentación e I/O interpretables, y ejemplos como web search, calculadora, code execution y acciones. |
| [57:31](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=3451s) | **Cómo el modelo aprende a usar tools** | Antes se hacía con SFT; hoy es capacidad nativa y se guía con prompting y descripciones iteradas contra ejemplos. |
| [1:03:29](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=3809s) | **Conflictos entre tools y tool selection** | Muchas tools generan solapamientos y ambigüedad; se mitigan seleccionando un subconjunto según historial, perfil y preferencias, con un router liviano. |
| [1:11:56](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=4316s) | **Context rot y protocolo MCP** | Demasiadas tools degradan el desempeño; MCP estandariza tools, prompts y resources entre servers y clients. |
| [1:16:39](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=4599s) | **Prompt caching y orden del prompt** | Se muestra el ahorro del caching y por qué las partes fijas (tools, instrucciones) deben ir al comienzo del prompt. |
| [1:23:02](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=4982s) | **Harness y paradigma ReAct** | Se define el harness alrededor del modelo y el loop observe-plan-act con un ejemplo de termostato. |
| [1:28:27](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=5307s) | **Protocolo A2A, compaction y memoria** | Estrategias para manejar el contexto (borrado, sliding window, resumen) y memoria de corto y largo plazo. |
| [1:33:20](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=5600s) | **Coding agents: seguridad, AGENTS.md y skills** | Auto-approval, preferencia por grep sobre RAG, reglas persistentes con AGENTS.md, skills y harnesses minimalistas como Pi. |
| [1:38:04](https://www.youtube.com/watch?v=nU2a2lm6vDE&t=5884s) | **Computer use, subagentes y agent swarms** | Limitaciones de computer use, costo de los subagentes y colaboración multiagente con sus riesgos de seguridad. |
