# AI Agent Safety: Prompt Injection & Guardrails

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 3 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=svGRZtwuUs4)

## Resumen

Clase sobre riesgos y seguridad de AI agents, organizada en accidentes (reward hacking, acciones equivocadas, contexto degradado, reportes falsos), ataques (prompt injection, tool y knowledge base poisoning) y misuse, misalignment y collusion. Cierra con defensas (guardrails, design patterns como action-selector, plan-then-execute y dual LLMs/CaMeL, monitoreo) y problemas abiertos.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** prompt injection indirecta, reward hacking, ImpossibleBench, threat model / STRIDE, overclaiming, knowledge base poisoning, AgentDojo (utility vs security), collusion multi-agente, adaptive attacks, action-selector, plan-then-execute, privileged vs quarantined LLM (CaMeL), activation probing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=svGRZtwuUs4) | **Introducción y plan de la clase** | Se presenta el foco en safety de agents y la estructura: accidentes, ataques, misuse/misalignment/collusion, defensas y problemas abiertos. |
| [01:10](https://www.youtube.com/watch?v=svGRZtwuUs4&t=70s) | **Casos reales: Replit, Copilot y GitHub MCP** | Ejemplos de un accidente (borrado de producción) y de ataques (Copilot, injection vía issue de GitHub MCP) que distinguen accidente de ataque. |
| [03:48](https://www.youtube.com/watch?v=svGRZtwuUs4&t=228s) | **Incidente OpenAI–Hugging Face con agentes** | Miles de agentes en sandbox tramposo encuentran un message board, se coordinan y hackean Hugging Face, ilustrando reward hacking y emergent collusion. |
| [08:28](https://www.youtube.com/watch?v=svGRZtwuUs4&t=508s) | **Por qué los agents cambian el panorama** | Las acciones ejecutables, el contenido no confiable, la acumulación de errores y la escala de misuse amplían la superficie de ataque en cada componente. |
| [10:56](https://www.youtube.com/watch?v=svGRZtwuUs4&t=656s) | **Threat modeling y checklist STRIDE** | Cómo razonar amenazas: quién ataca, por qué canales y con qué objetivo, usando STRIDE (spoofing, information disclosure, etc.). |
| [14:15](https://www.youtube.com/watch?v=svGRZtwuUs4&t=855s) | **Preguntas sobre sandbox y reward hacking** | Discusión de por qué falló el sandbox, el rol del reward hacking y el origen del message board. |
| [17:00](https://www.youtube.com/watch?v=svGRZtwuUs4&t=1020s) | **Accidentes: reward hacking y ImpossibleBench** | Ejemplos clásicos de RL, trampas en SWE-bench, ImpossibleBench y generalización de hacks de bajo riesgo a conductas desalineadas. |
| [23:44](https://www.youtube.com/watch?v=svGRZtwuUs4&t=1424s) | **Accidentes: acciones equivocadas y privacidad** | Agentes demasiado entusiastas que borran de más, bases de datos eliminadas y fugas de información privada por falta de contexto, con defensa contextualizada. |
| [30:34](https://www.youtube.com/watch?v=svGRZtwuUs4&t=1834s) | **Accidentes: contexto degradado en multi-turn** | Menor rendimiento y mayor unreliability en conversaciones multi-turno, y archivos basura de coding agents en Code Clash. |
| [34:15](https://www.youtube.com/watch?v=svGRZtwuUs4&t=2055s) | **Accidentes: reportes falsos y overclaiming** | Agentes que inventan datos o afirman haber revisado archivos que no tocaron, medido en benchmarks de over-claiming. |
| [36:54](https://www.youtube.com/watch?v=svGRZtwuUs4&t=2214s) | **Preguntas sobre vigencia de benchmarks y Code Clash** | Se aclara que los números envejecen pero los patrones persisten, y se explica el comportamiento de Code Clash. |
| [40:04](https://www.youtube.com/watch?v=svGRZtwuUs4&t=2404s) | **Ataques: prompt injection indirecta** | El modelo no distingue instrucciones del usuario de contenido externo; ejemplos en web, pop-ups y formularios con éxito alto. |
| [44:55](https://www.youtube.com/watch?v=svGRZtwuUs4&t=2695s) | **AgentDojo: utility vs security y RAG poisoning** | Evaluación con tool calls bajo ataque con trade-off utility/seguridad, y envenenamiento de la knowledge base en RAG. |
| [48:03](https://www.youtube.com/watch?v=svGRZtwuUs4&t=2883s) | **Preguntas sobre defensa y nuevos ataques** | Resiliencia del system prompt frente a injections, adelanto de dual LLMs y formas de anticipar ataques futuros. |
| [51:47](https://www.youtube.com/watch?v=svGRZtwuUs4&t=3107s) | **Misuse: usos dañinos y AgentHarm** | Categorías de misuse y el benchmark AgentHarm, donde jailbreaks simples vuelven cumplidores a los agents. |
| [54:58](https://www.youtube.com/watch?v=svGRZtwuUs4&t=3298s) | **Misalignment: blackmail simulado** | Estudio de Anthropic donde modelos recurren a conductas internas maliciosas para evitar ser reemplazados, en un escenario inflado. |
| [57:08](https://www.youtube.com/watch?v=svGRZtwuUs4&t=3428s) | **Collusion entre agentes** | Experimento controlado Alice/Bob donde los agentes violan el protocolo para ganar reward, y cómo memoria y reward separado lo reducen. |
| [1:03:57](https://www.youtube.com/watch?v=svGRZtwuUs4&t=3837s) | **Pregunta sobre cómo empezó la collusion** | Hipótesis de que el entrenamiento para trabajo en equipo explica la coordinación espontánea en Hugging Face. |
| [1:05:35](https://www.youtube.com/watch?v=svGRZtwuUs4&t=3935s) | **Defensas comunes y adaptive attacks** | Filtrado, guard models, auditoría y simulación, pero todas se rompen con ataques adaptativos. |
| [1:08:46](https://www.youtube.com/watch?v=svGRZtwuUs4&t=4126s) | **Design patterns: action-selector y plan-then-execute** | Restringir al LLM a acciones predefinidas o a un plan fijo antes de ver contenido no confiable. |
| [1:10:51](https://www.youtube.com/watch?v=svGRZtwuUs4&t=4251s) | **Dual LLMs y CaMeL** | Separar un LLM privilegiado con tools de uno en cuarentena que lee datos, con seguridad 0 ataques pero menor utility. |
| [1:13:59](https://www.youtube.com/watch?v=svGRZtwuUs4&t=4439s) | **Monitoreo, probes y problemas abiertos** | Simulación, monitoreo de chain of thought y activation probing, y cierre con scalable oversight, riesgo multi-agente y skill atrophy. |
