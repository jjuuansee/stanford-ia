# The Advent of AGI, Div Garg

**CS25 — Transformers United** · Clase 36 de 50 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=nEHNwdrbfGA)

## Resumen

Div Garg, cofundador de AGI Incorporated y ex-MultiOn, presenta en esta clase de CS25 una visión de los agentes de IA centrados en interactuar con computadoras como lo hacen los humanos. Recorre arquitectura de agentes, evaluaciones en clones de sitios web reales, entrenamiento con MCTS y DPO (Agent Q), memoria y personalización, y protocolos de comunicación entre agentes (MCP, A2A), cerrando con los problemas de confiabilidad, loops y supervisión humana.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** AI agents, AGI, Human-like agents vs API agents, Agent Q, Monte Carlo Tree Search, DPO, Self-critic, Long-term memory y embeddings, Personalización explícita e implícita, MCP (Model Context Protocol), A2A (Agent-to-Agent protocol), Confiabilidad y looping, Niveles de autonomía L1-L5

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nEHNwdrbfGA) | **Presentación del orador y objetivos de la charla** | Se presenta a Div Garg, su trayectoria en MultiOn y AGI Incorporated, y se plantean las preguntas abiertas sobre qué es AGI y cómo se aplicará. |
| [02:09](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=129s) | **Arquitectura de agentes: memoria, tools y planificación** | Se describe un diagrama de componentes de un agente (memoria, herramientas, planificación con reflexión y acciones) y el proyecto de demo de AGI Incorporated. |
| [04:13](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=253s) | **Demo del agente que aprobó el examen del DMV** | Se muestra un agente que completó el test online del DMV de California, como ejemplo de aplicación real de agentes. |
| [05:47](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=347s) | **Líneas de trabajo: evaluación, entrenamiento y comunicación** | Se mencionan los tres frentes del lab: benchmarks de agentes, entrenamiento con RL y protocolos de comunicación entre agentes como MCP y A2A. |
| [07:21](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=441s) | **Por qué agentes: interfaz humana vs APIs** | Se argumenta que los agentes que usan teclado y mouse pueden operar el 100% de internet, frente a los agentes basados en APIs, y se comparan sus pros y contras. |
| [11:33](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=693s) | **Niveles de autonomía de agentes (L1 a L5)** | Se clasifican los agentes desde copilotos (L2) hasta sistemas totalmente autónomos (L5), con ejemplos como Cursor y Waymo. |
| [13:35](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=815s) | **Benchmark de clones de sitios web (realevals)** | Se presentan los clones de los 20 sitios más usados y los resultados de GPT-4o, Operator, Claude 3.7 y otros frameworks, con tasas de éxito bajas. |
| [17:24](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=1044s) | **Agent Q: auto-mejora con MCTS, self-critic y DPO** | Se explica Agent Q, que combina búsqueda Monte Carlo sobre trayectorias, crítica propia del modelo y DPO, y se muestran resultados en reservas de OpenTable (de ~18% a 95.4%). |
| [26:28](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=1588s) | **Memoria, personalización y analogía con la computadora** | Se compara el modelo con un procesador de lenguaje y la memoria del agente con RAM y disco, y se discuten preferencias explícitas e implícitas del usuario. |
| [38:06](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=2286s) | **Comunicación entre agentes y sistemas multiagente** | Se analizan la paralelización, especialización y la pérdida de información en la comunicación entre agentes, con jerarquías manager-worker. |
| [43:28](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=2608s) | **MCP y A2A como protocolos de comunicación** | Se describe MCP como capa estándar sobre APIs y A2A como protocolo de Google para agentes, comparándolos con HTTPS. |
| [46:06](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=2766s) | **Confiabilidad, loops y supervisión humana** | Se discuten los problemas de confiabilidad (99.9%), agentes atrapados en loops y la necesidad de monitoreo, audit trails y override humano. |
| [50:14](https://www.youtube.com/watch?v=nEHNwdrbfGA&t=3014s) | **Preguntas: captchas, automatización de agentes y SLMs** | En la sesión de preguntas se tratan captchas, identidad humana, automatizar la creación de agentes, alucinaciones, modelos chicos con razonamiento y memoria tipo disco. |
