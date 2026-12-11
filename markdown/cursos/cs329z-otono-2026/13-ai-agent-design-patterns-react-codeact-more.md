# AI Agent Design Patterns: ReAct, CodeAct & More

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 13 de 18 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=JC_pLC5EX_w)

## Resumen

Clase de Stanford CS329Z sobre design patterns para workflows y agentes de IA. Se repasa la diferencia entre workflows y agentes, los cinco patrones de workflow de Anthropic (con ejemplos como STORM y Archon), los patrones de razonamiento y acción (ReAct, Reflexion, CodeAct, planning-then-executing), las estrategias de context management y, como caso de estudio, el harness minimalista Pi.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Workflows vs agentes, Prompt chaining, Routing, Parallelization, Orchestrator-workers, Evaluator-optimizer, STORM, ReAct, Reflexion, CodeAct, ReWOO / LLM Compiler, Context engineering, Observation masking, Progressive disclosure, Pi harness

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JC_pLC5EX_w) | **Introducción: design patterns y objetivos** | Se presentan los design patterns como guía half-baked que hay que adaptar, y se plantean los objetivos y el temario de la clase. |
| [03:18](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=198s) | **Repaso: workflows versus agentes** | Se recuerda que en un workflow el control flow está en el código y en un agente lo decide el LLM, con el trade-off entre predictibilidad y agency. |
| [06:54](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=414s) | **Taxonomía de workflows de Anthropic** | Se explican prompt chaining, routing, parallelization (sectioning y voting), orchestrator-workers y evaluator-optimizer. |
| [14:50](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=890s) | **Composición de patrones: el sistema STORM** | Se analiza cómo STORM genera artículos tipo Wikipedia combinando perspectivas, conversaciones, outline y paralelización, con preguntas y resultados. |
| [24:52](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=1492s) | **Archon: búsqueda de arquitecturas de inferencia** | Se muestra cómo Archon busca automáticamente workflows combinando generators, fusers, critics, rankers y verifiers bajo un presupuesto de tokens. |
| [33:17](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=1997s) | **Recap de workflows y paso a agentes** | Se resumen los cinco patrones y se introduce el diseño de cómo el LLM razona e interactúa con el entorno. |
| [33:49](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2029s) | **ReAct: razonar antes de actuar** | Se explica ReAct como chain of thought para agentes, el efecto del fine-tuning y la importancia de incluir thoughts antes de las acciones. |
| [37:30](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2250s) | **Reflexion y límites de la autocorrección** | Se presenta Reflexion con memoria episódica y reflexiones, y se contrasta con el paper que muestra que los LLMs no se autocorrigen bien, más CRITIC con tools. |
| [45:22](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2722s) | **CodeAct: código como forma de acción** | Se compara llamar tools con JSON o texto contra escribir código que las invoque, con mayor éxito y menos turnos. |
| [49:30](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=2970s) | **Planning then executing: ReWOO y LLM Compiler** | Se muestran planes generados por adelantado como grafos de tools ejecutables, con menos tokens y menor latencia, y su recap. |
| [55:14](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3314s) | **Context engineering y principios** | Se contrasta prompt engineering con context engineering y se plantean los principios de mantener el contexto enfocado y preservar continuidad y KV cache. |
| [58:53](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3533s) | **Persistent event log y memory offloading** | Se explica el event stream de OpenHands para reconstruir el contexto en cada llamada y el offloading a memoria al estilo MemGPT. |
| [1:03:07](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=3787s) | **Compaction y observation masking** | Se comparan resumir el contexto con compaction contra truncar observaciones, que rinde parecido y es más simple y barato. |
| [1:07:21](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4041s) | **Context isolation: sub-agents y skills** | Se explican los sub-agents con contextos aislados, el progressive disclosure con skill files, la diferencia con tools y la taxonomía de LangChain. |
| [1:12:04](https://www.youtube.com/watch?v=JC_pLC5EX_w&t=4324s) | **Caso de estudio: el harness Pi** | Se analizan las decisiones de diseño de Pi: tools mínimas, loop ReAct, árbol de contexto, compaction, sin safeguards, y cierre con preguntas. |
