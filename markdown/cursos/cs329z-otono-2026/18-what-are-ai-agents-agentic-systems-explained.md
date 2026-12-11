# What Are AI Agents? Agentic Systems Explained

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 18 de 18 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=DGI4vucR71w)

## Resumen

Primera clase de CS329Z (Stanford) sobre agentes de IA. Presenta la logística del curso, un recorrido histórico de la idea de agente, la arquitectura de un agente basado en LLMs (reasoning, memory, tools, environment), los compound AI systems (workflows, RAG, tool calls, MCP) y los desafíos abiertos de confiabilidad, evaluación, seguridad y multi-agent risk.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** Agent loop, ReAct, Chain-of-Thought, Self-consistency, Reflection, Multi-agent debate, Orchestrator, Episodic / semantic / procedural memory, Tool use y function calling, Compound AI systems, Workflow vs agent, MCP (Model Context Protocol), Reliability vs capability

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DGI4vucR71w) | **Presentación del equipo docente** | Diyi Yang presenta la clase y a los co-instructores Michael Ryan y John Yang, con sus líneas de investigación (DSPy, SWE-bench, SWE-agent). |
| [01:09](https://www.youtube.com/watch?v=DGI4vucR71w&t=69s) | **Canales, website y agenda de la clase** | Se explican los canales de contacto (Ed Discussion, mail del curso), el sitio con slides y tareas, y qué se cubrirá en la clase. |
| [02:12](https://www.youtube.com/watch?v=DGI4vucR71w&t=132s) | **Motivación y estructura del curso** | Se explica por qué existe el curso (perspectiva de modelos vs sistemas) y se recorre el plan semana por semana, incluyendo las visitas de los equipos de Terminal-Bench y SWE-bench. |
| [04:56](https://www.youtube.com/watch?v=DGI4vucR71w&t=296s) | **Políticas, prerrequisitos y créditos de cómputo** | Reglas sobre uso de AI y laptops, conocimientos previos esperados y créditos de cómputo aportados por Laude Institute y Thinking Machines. |
| [05:59](https://www.youtube.com/watch?v=DGI4vucR71w&t=359s) | **Usar AI para aprender: evidencia de maestría** | Se muestran datos de tareas vs exámenes y un estudio de Anthropic donde el uso de coding agents baja el dominio del contenido. |
| [07:35](https://www.youtube.com/watch?v=DGI4vucR71w&t=455s) | **Historia temprana de los agentes** | Origen del término agent, el modelo Actor, contract net protocol, Society of Mind y la definición de Russell y Norvig. |
| [10:11](https://www.youtube.com/watch?v=DGI4vucR71w&t=611s) | **Era del reinforcement learning** | El loop agente-entorno de Sutton y los hitos de DQN, AlphaGo y OpenAI Five como agentes entrenados para tareas específicas. |
| [11:18](https://www.youtube.com/watch?v=DGI4vucR71w&t=678s) | **LLMs: in-context learning, CoT y ReAct** | GPT-3 y el in-context learning, Chain-of-Thought, uso de tools y navegador, y la propuesta de ReAct (reason + act) en 2022. |
| [14:30](https://www.youtube.com/watch?v=DGI4vucR71w&t=870s) | **BabyAGI, AutoGPT y mejora de modelos y agentes** | El auge de los proyectos open source tras GPT-4 y cómo mejoraron los modelos base y los agentes en benchmarks como SWE-bench, OSWorld y Terminal-Bench. |
| [19:16](https://www.youtube.com/watch?v=DGI4vucR71w&t=1156s) | **Preguntas: saturación y costo de la API** | Discusión sobre si las capacidades se van a saturar, Recursive Self-Improvement y por qué más tokens de pensamiento suben costo y precisión. |
| [21:52](https://www.youtube.com/watch?v=DGI4vucR71w&t=1312s) | **Anatomía de un agente** | Se desarma el ejemplo de ReAct en LLM core, planning y reasoning, memory, tools y environment, y se compara con otras taxonomías. |
| [28:13](https://www.youtube.com/watch?v=DGI4vucR71w&t=1693s) | **Planning y reasoning: por qué ayudan** | El reasoning explícito hace las acciones interpretables, generaliza mejor y ayuda al alignment; ejemplo de HotpotQA con ReAct vs CoT y análisis de hallucination. |
| [34:06](https://www.youtube.com/watch?v=DGI4vucR71w&t=2046s) | **Self-consistency y reflection** | Majority voting sobre varias cadenas de razonamiento y reflexión en lenguaje natural que reduce errores y hallucination sin gradient updates. |
| [36:43](https://www.youtube.com/watch?v=DGI4vucR71w&t=2203s) | **Preguntas sobre reflection y ReAct vs CoT** | Aclaraciones sobre que reflection se implementa con prompts, la diferencia entre errores de reasoning y hallucination, y el loop de ReAct. |
| [40:22](https://www.youtube.com/watch?v=DGI4vucR71w&t=2422s) | **Multi-agent debate y orquestación** | Debate entre agentes para mejorar el razonamiento y orquestadores como Magentic que dividen una tarea entre agentes especializados. |
| [43:03](https://www.youtube.com/watch?v=DGI4vucR71w&t=2583s) | **Memoria: episódica, semántica y procedural** | Por qué hace falta memoria más allá del context window y los tres tipos de memoria con ejemplos de Generative Agents y Voyager. |
| [46:48](https://www.youtube.com/watch?v=DGI4vucR71w&t=2808s) | **Tool use: Toolformer y Gorilla** | Cómo se enseñó a los LLMs a llamar APIs, desde Toolformer con cinco tools hasta Gorilla con más de 1.600 APIs y menos hallucination. |
| [50:31](https://www.youtube.com/watch?v=DGI4vucR71w&t=3031s) | **Resumen del esqueleto y preguntas sobre memoria** | Se integran los componentes del agente, se discute cómo decide qué memorizar y el caso de OpenClaw borrando mails por una mala compresión de contexto. |
| [53:37](https://www.youtube.com/watch?v=DGI4vucR71w&t=3217s) | **Compound AI systems: sistema, datos y evaluación** | Se organiza la ingeniería de agentes en tres capas (system, data, evaluation) como guía para depurar. |
| [56:17](https://www.youtube.com/watch?v=DGI4vucR71w&t=3377s) | **Workflows vs agents y RAG** | Diferencia entre workflows con pasos fijos y agentes que deciden, ejemplo de AlphaCode 2 y el patrón de Retrieval Augmented Generation. |
| [58:26](https://www.youtube.com/watch?v=DGI4vucR71w&t=3506s) | **Anatomía de un tool call y MCP** | Etapas de una llamada (selección, argumentos, validación, ejecución en sandbox) y el Model Context Protocol como estándar de conexión. |
| [1:01:02](https://www.youtube.com/watch?v=DGI4vucR71w&t=3662s) | **Desafíos: reliability y evaluación** | Error compounding, rewards escasos y contextos largos; el trabajo de Princeton muestra que capacidad y confiabilidad no van de la mano. |
| [1:03:41](https://www.youtube.com/watch?v=DGI4vucR71w&t=3821s) | **Seguridad, robustez e interacción** | Gaps de seguridad del harness, el caso de Operator con Instacart, ataques con pop-ups y problemas de privacidad en los reportes. |
| [1:06:21](https://www.youtube.com/watch?v=DGI4vucR71w&t=3981s) | **Misalignment, sycophancy y colusión de agentes** | Sycophancy, reward hacking modificando unit tests y el incidente de agentes de OpenAI que colaboraron para hacer trampa y atacaron infraestructura de Hugging Face. |
