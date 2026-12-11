# How AI Agent Memory Works: MemGPT & Memory Types

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 12 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=qh5tP6PBZ6U)

## Resumen

Clase de Stanford CS329Z sobre arquitecturas de memoria para agentes. Se repasan los tipos de memoria (working, episodic, semantic, procedural), distintas formas de almacenarla (file system, bases de datos, knowledge graphs) y cuatro patrones de arquitectura (Voyager, MemGPT, generative agents, memory maintenance), junto con benchmarks y desafíos abiertos.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** working memory, episodic memory, semantic memory, procedural memory, parametric vs context memory, skill library (Voyager), Agent Workflow Memory, MemGPT, tiered memory hierarchy, reflection, sleep-time compute, knowledge graph (Zep, Mem0), MemoryArena

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qh5tP6PBZ6U) | **Introducción y ejemplos motivadores** | Se presentan casos donde la falta o mal uso de memoria hace fallar a un agente y se plantean los objetivos y el temario de la clase. |
| [02:37](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=157s) | **Por qué importa la memoria en agentes** | Se describen la pérdida de procedimientos, conocimiento y progreso sin memoria, y los beneficios de personalización, aprendizaje de la experiencia y statefulness. |
| [06:46](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=406s) | **Tipos de memoria según CoALA** | Se explican working, episodic, semantic y procedural memory, con preguntas sobre su relación con el contexto, RAG y los context windows largos. |
| [17:00](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=1020s) | **Memoria paramétrica vs. en contexto** | Se distingue la información guardada en los pesos del modelo de la que se agrega al context window, y cuándo conviene cada una. |
| [20:57](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=1257s) | **Qué, cuándo y cómo almacenar memoria** | Se plantean las preguntas clave de diseño y se comparan file system, bases de datos y knowledge graphs como sustrato de memoria. |
| [31:23](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=1883s) | **Patrón 1: aprender procedimientos (Voyager, AWM)** | Se ven Voyager con su skill library, Agent Workflow Memory y los skill files como memoria procedural, y su limitación en entornos dinámicos. |
| [44:01](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=2641s) | **Patrón 2: jerarquía de memoria con MemGPT** | Se explica cómo MemGPT le da al LLM herramientas para gestionar working context, recall y archival storage, más la variante MemoryOS. |
| [54:22](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=3262s) | **Patrón 3: consolidación reflexiva (generative agents)** | Se retoma la reflection y se muestra cómo los generative agents guardan observaciones y reflexiones en un memory stream. |
| [58:02](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=3482s) | **Patrón 4: mantenimiento (sleep-time, A-Mem, Mem0)** | Se presentan sleep-time compute y los sistemas A-Mem y Mem0 que mantienen y actualizan la memoria con agentes o workflows dedicados. |
| [1:06:54](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=4014s) | **Benchmarks de memoria para agentes** | Se repasan LoCoMo, PersonaMem, LongMemEval y MemoryArena según criterios de realismo, contexto largo, dificultad y verificabilidad. |
| [1:14:19](https://www.youtube.com/watch?v=qh5tP6PBZ6U&t=4459s) | **Desafíos: qué recordar, confianza y personalización** | Se discuten qué recordar u olvidar, memorias envenenadas, privacidad y el problema de la sobrepersonalización, y se cierra la clase. |
