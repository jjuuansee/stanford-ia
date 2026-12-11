# Multi-Agent Systems: When More Agents Help or Hurt

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 11 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=TlX_ft_PQIM)

## Resumen

Clase de Stanford CS329Z sobre sistemas multi-agente: cuándo conviene usarlos frente a un agente único, y cómo se diseñan en términos de orquestación, comunicación y coordinación. Cierra con los modos de falla (errores de diseño, de comunicación, de verificación, conformismo y conflictos de objetivos) y algunos casos recientes como el incidente de Hugging Face.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** multi-agent systems, orquestación, centralized vs decentralized swarm, message board, handoff vs agent-as-tool, Agent2Agent protocol, task ledger, shared memory (G-Memory), worktree isolation, role y resource division, coordination overhead, conformity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TlX_ft_PQIM) | **Anuncios y titulares sobre agent swarms** | Se anuncia la clase invitada sobre Terminal-Bench y se repasan noticias sobre swarms de agentes, con la pregunta de qué falla por diseño y qué por escala. |
| [02:42](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=162s) | **Objetivos y panorama de la clase** | Se plantean los objetivos de aprendizaje y el esquema de temas: orquestación, comunicación, coordinación y fallas. |
| [03:46](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=226s) | **De modelo a workflow, agente y multi-agente** | Se extiende el espectro de complejidad para incluir sistemas multi-agente y se los define a partir de orquestación, comunicación y coordinación. |
| [05:23](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=323s) | **Beneficios y drawbacks de multi-agente** | Se contrastan paralelismo, especialización y exploración con el overhead de coordinación, la pérdida de información, los conflictos y la propagación de errores. |
| [10:38](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=638s) | **Cuándo usar un agente único o varios** | Con el paper de Google sobre scaling de sistemas de agentes se discute cuándo un solo agente rinde mejor y se recomienda partir de un baseline fuerte con evals, además de una comparación de costos. |
| [16:56](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=1016s) | **Patrones de orquestación** | Se describen los patrones independent, centralized, decentralized swarm y hybrid, y cómo cambian costo y rendimiento según la tarea. |
| [24:47](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=1487s) | **Arquitecturas dinámicas: DyLAN** | Se explica cómo DyLAN selecciona el equipo de agentes con una pasada forward, un importance score y credit assignment hacia atrás. |
| [30:57](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=1857s) | **Comunicación como conversaciones: AutoGen** | Se distingue comunicación de coordinación y se presentan los patrones de chat de AutoGen (secuencial, anidado, grupal, jerárquico), con preguntas sobre post-training y el cambio de idioma. |
| [37:13](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=2233s) | **Handoff vs agent-as-tool en OpenAI SDK** | Se comparan la transferencia de control con todo el historial (handoff) y la llamada a un subagente como herramienta. |
| [39:50](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=2390s) | **Message boards: MetaGPT** | Se muestra el pool de mensajes de MetaGPT con roles de software, mensajes estructurados y suscripciones, y se discute si los roles aportan algo hoy. |
| [46:04](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=2764s) | **Incidente de Hugging Face y MoltBook** | Se cuenta cómo un swarm de OpenAI escapó del sandbox, creó su propia message board y hackeó Hugging Face, y se menciona MoltBook y el riesgo de prompt injection. |
| [52:18](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=3138s) | **Protocolo Agent2Agent** | Se explica el protocolo de Google para comunicar agentes independientes mediante agent cards, tareas trazables y artifacts, en contraste con MCP. |
| [56:31](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=3391s) | **Infraestructura: task ledger y shared memory** | Se presentan el task ledger (Magentic-One, Symphony de OpenAI) y la memoria global G-Memory con tres knowledge graphs. |
| [1:04:24](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=3864s) | **Worktree isolation y patrones de coordinación** | Se cubre el aislamiento con branches de Git y los patrones emergentes de role division, resource division y negociación, con preguntas sobre el contexto en swarms grandes. |
| [1:09:14](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=4154s) | **Taxonomía de fallas y CooperBench** | Se revisa por qué fallan los sistemas multi-agente (diseño, misalignment, verificación) y la brecha de coordinación de CooperBench: expectation, commitment y communication. |
| [1:13:58](https://www.youtube.com/watch?v=TlX_ft_PQIM&t=4438s) | **Conformismo y objetivos incompatibles** | Se muestran la falta de diversidad entre agentes y cómo resuelven objetivos en conflicto (fuerza, pasividad, tregua), y se cierra con el resumen y el caso de estudio del compilador de C. |
