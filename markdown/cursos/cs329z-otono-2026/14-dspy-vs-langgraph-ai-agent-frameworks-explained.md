# DSPy vs. LangGraph: AI Agent Frameworks Explained

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 14 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=q0Q-Hy8TTps)

## Resumen

Clase de Stanford CS329Z sobre frameworks y orquestación para ingeniar agentes de IA. Se hace una demo en vivo de DSPy (signatures, modules, optimizers) y LangGraph (state, nodes, edges), se repasan agent harnesses open source y herramientas de reliability y observabilidad como Temporal, y se cierra con buenas prácticas y limitaciones.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** DSPy signatures, DSPy modules, GEPA optimizer, LangGraph state y nodes, conditional edges, ReAct, agent harness, Temporal, observabilidad, workflow vs agente, evals y métricas, recursive language models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=q0Q-Hy8TTps) | **Intro: abstracciones y objetivos de la clase** | Se motiva el uso de frameworks con el ejemplo de PyTorch y backpropagation, y se presentan los objetivos y el repo con el código. |
| [02:46](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=166s) | **Qué significa ingeniar agentes** | Se plantean los tres pilares de un sistema de IA: el sistema, los datos y las evals/métricas. |
| [04:19](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=259s) | **Espectro de agencia y panorama de frameworks** | Se distinguen modelos, workflows y agentes según dónde reside el control flow, y se ubican los frameworks de cada nivel, además de Temporal y las herramientas de observabilidad. |
| [07:28](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=448s) | **Recap y observabilidad vs. reliability** | Se resume lo visto y se aclara la diferencia entre mostrar errores al usuario (observabilidad) y recuperarse automáticamente (reliability). |
| [09:02](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=542s) | **DSPy: signatures y tipos** | Demo en vivo de signatures con inputs y outputs estructurados, tipos como Literal y float, y cómo el adapter convierte la signature en prompt. |
| [15:48](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=948s) | **Signatures por clase y docstring como system prompt** | Se define una signature en clase para extraer detalles de eventos desde emails, con tipos complejos y el docstring como instrucción. |
| [20:02](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=1202s) | **DSPy modules y composición con Python** | Se cambia Predict por chain-of-thought y se compone un módulo propio con lógica en Python que agrega eventos al calendario. |
| [26:14](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=1574s) | **DSPy optimizers: datos, métrica y GEPA** | Con 50 emails sintéticos y una métrica de exact match, el optimizer GEPA lleva a Gemma 3 12B de 55% a 100% reescribiendo el prompt. |
| [35:42](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=2142s) | **Agentes en DSPy: ReAct y RLM** | Se construye un agente con dspy.ReAct y herramientas del calendario, y se muestra un recursive language model para contextos muy largos. |
| [38:51](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=2331s) | **Preguntas y resumen de DSPy** | Se responden dudas sobre el contexto del RLM, prompts propios y el modelo del optimizer, y se resume DSPy. |
| [42:02](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=2522s) | **LangGraph: state, nodes y edges** | Se explica el modelo de grafo con estado compartido y se arma un primer grafo de extracción con structured output. |
| [47:51](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=2871s) | **LangGraph: conditional edges y comparación con DSPy** | Se implementa routing condicional para agregar eventos al calendario y se discuten las diferencias entre LangGraph y DSPy. |
| [51:29](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3089s) | **Agentes en LangGraph y cierre del bloque** | Se crea un agente en dos líneas, se responden preguntas de uso y se recapitulan workflows y frameworks. |
| [55:38](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3338s) | **Open source agent harnesses** | Se comparan Mini SWE-Agent, OpenHands, Pi y OpenClaw, y Meta-Harness, mostrando que las decisiones de diseño del harness afectan el rendimiento. |
| [1:02:30](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3750s) | **Orquestación y telemetría: Temporal** | Se justifica la necesidad de infraestructura confiable para tareas largas y se muestra Temporal con retries e historial de ejecución. |
| [1:06:11](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=3971s) | **Herramientas de observabilidad** | Se presentan MLflow, LangSmith y Langfuse para inspeccionar trazas, tokens, latencia y costos. |
| [1:07:45](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=4065s) | **Buenas prácticas: simplicidad y fallas recuperables** | Se recomienda preferir workflows a agentes cuando alcanza, trazar todo, usar timeouts y retries, y se muestra el ejemplo de Shepherd. |
| [1:11:26](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=4286s) | **Evals y métricas propias** | Se enfatiza construir evaluaciones en el dominio propio, con casos diversos y de borde, en lugar de optimizar benchmarks genéricos. |
| [1:13:31](https://www.youtube.com/watch?v=q0Q-Hy8TTps&t=4411s) | **Limitaciones y cierre** | Se discuten los riesgos de las abstracciones, la dificultad de diagnosticar fallas y la dependencia de librerías, y se resume el ciclo build-run-evaluate-improve. |
