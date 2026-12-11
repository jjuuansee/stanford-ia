# Proactive AI Agents: When Should AI Act on Its Own?

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 1 de 18 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=qGPH0rxoBwE)

## Resumen

Clase final de CS329Z sobre agentes proactivos: IA que anticipa lo que el usuario necesita y actúa antes de que se lo pida. Recorre el ciclo perceive-model-predict-act, sistemas concretos (OpenClaw, Always-On Agent, GUM/GUMBO, LongNAP, Coco), cómo evaluarlos y los dilemas de privacidad y diseño.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** agente proactivo vs reactivo, mixed-initiative systems, perceive-model-predict-act, interrupt gate, Always-On Agent, general user model (GUM), next action prediction (LongNAP), dual agent: observer y execution agent, contextual integrity, on-device agents, false alarm rate, user simulator / synthetic environment

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qGPH0rxoBwE) | **Introducción a los agentes proactivos** | Se presenta la idea de agentes que ayudan antes de que se les pida y ejemplos de sistemas de 2026 como OpenClaw. |
| [01:38](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=98s) | **Por qué ahora y reactivo vs proactivo** | Mejores modelos, menor costo, tool use, MCPs y memoria habilitan agentes proactivos, que se contrastan con los reactivos usando el ejemplo del email de una reunión. |
| [05:19](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=319s) | **Historia: modelos de usuario y mixed-initiative** | Recorrido desde la cibernética, GOMS e interface agents hasta los sistemas de iniciativa mixta de Horvitz con su tabla de utilidades y principios de diseño. |
| [09:27](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=567s) | **Marco perceive-model-predict-act** | Se propone un marco de cuatro pasos y se agregan a la arquitectura clásica de agentes el trigger, el interrupt gate y el feedback. |
| [12:42](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=762s) | **OpenClaw y arquitectura Always-On** | Se explica el setup de OpenClaw (gateway, skills, schedules, wake proxy) y el ciclo evento-sesión-memoria-permisos de un Always-On Agent. |
| [17:57](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=1077s) | **General User Model y GUMBO** | El modelo genera propositions con confianza a partir de lo que ocurre en pantalla y habilita sugerencias proactivas, con ejemplos y estudio de usuarios. |
| [22:45](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=1365s) | **Cuándo interrumpir: utilidad esperada** | Se formaliza la decisión de interrumpir como un trade-off de utilidad con probabilidad, beneficio y costo, estimado hoy con el user model. |
| [25:22](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=1522s) | **Resultados del GUM y preguntas de memoria** | Evaluación con emails y usuarios reales, el caso de la mudanza a Seattle y discusión sobre propositions desactualizadas o conflictivas. |
| [30:06](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=1806s) | **Predicción de la próxima acción (LongNAP)** | Se plantea la next action prediction con retrieval, reasoning en contexto y recompensas autosupervisadas, entrenada con datos de Screenomics, y sus resultados. |
| [39:29](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=2369s) | **Preguntas: datos, privacidad y recomendadores** | Se discute el dataset, el trade-off entre utilidad y privacidad, la relación con sistemas de recomendación y el uso para simuladores de usuario. |
| [44:17](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=2657s) | **Timing y relevancia de las sugerencias** | Se plantea cuándo conviene intervenir, el costo de interrumpir mal y la ausencia de un umbral mágico. |
| [45:49](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=2749s) | **Evaluación de agentes proactivos** | Entornos sintéticos con simuladores de usuario, reward models, tasas de falsa alarma y métricas separadas de cuándo y cómo asistir. |
| [51:03](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=3063s) | **Caso Coco: observer y execution agent** | Arquitectura dual con un observer local siempre activo y un execution agent bajo demanda, que aprende de reacciones, ediciones y flujo de trabajo. |
| [54:11](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=3251s) | **Privacidad y contextual integrity** | Se analizan riesgos de exposición, datos de terceros, inferencias sensibles y desvelos de información, junto con mitigaciones posibles. |
| [58:29](https://www.youtube.com/watch?v=qGPH0rxoBwE&t=3509s) | **Agentes on-device y cierre** | Separación entre observer local y execution agent externo en hardware, recap de la clase y preguntas abiertas sobre costo, incentivos y bystanders. |
