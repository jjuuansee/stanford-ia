# How AI Agents Work: Connectors, MCP & Agent Safety

**CS193T — Thinking with AI (Otoño 2026)** · Clase 3 de 7 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=ho00IesajkY)

## Resumen

Clase de CS193T sobre cómo funcionan los agentes de IA: qué son los connectors y el Model Context Protocol (MCP), cómo se especifica un agente y los patrones de workflow agentic como el loop analyze-act-observe y el modelo Elephant and Goldfish. Cierra con escenarios de seguridad donde se ejercita el mindset de 'what's the worst that could happen', con ejemplos de permisos excesivos, prompt injection y mitigaciones como human in the loop y least-privilege access.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** connectors, Model Context Protocol (MCP), tool calls en JSON, Connector Manager, analyze-act-observe loop, stopping condition, human in the loop, Elephant and Goldfish, detailed scope of work, least-privilege access, prompt injection, permisos overbroad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ho00IesajkY) | **Introducción y agenda de la clase** | Se presenta la agenda: connectors, patrones de workflow agentic y escenarios de seguridad con agentes. |
| [01:08](https://www.youtube.com/watch?v=ho00IesajkY&t=68s) | **Connectors disponibles para tutorial y homework** | Se describe la variedad de connectors aprobados por Stanford para Claude, ChatGPT y Gemini, desde email y calendario hasta herramientas especializadas. |
| [02:12](https://www.youtube.com/watch?v=ho00IesajkY&t=132s) | **Qué es un connector y para qué sirve** | Los connectors son permisos de acceso que permiten a la IA leer datos de otras apps y actuar en tu nombre, ilustrado con el ejemplo de revisar el tono de un email. |
| [05:24](https://www.youtube.com/watch?v=ho00IesajkY&t=324s) | **IA generativa vs. IA agentic** | Con connectors se ahorran pasos de copy-paste y se puede delegar hasta el envío, lo que marca la distinción entre generar contenido y tomar acciones. |
| [07:02](https://www.youtube.com/watch?v=ho00IesajkY&t=422s) | **Cómo funciona un connector bajo el capó** | El LLM sigue haciendo next-token prediction, pero a veces emite texto JSON estructurado que funciona como llamada a una herramienta. |
| [10:45](https://www.youtube.com/watch?v=ho00IesajkY&t=645s) | **Flujo completo: context window y Connector Manager** | Se recorre el ejemplo del clima: las instrucciones del connector se inyectan en el contexto, el Connector Manager despacha la llamada y la respuesta vuelve al contexto. |
| [17:13](https://www.youtube.com/watch?v=ho00IesajkY&t=1033s) | **MCP y MCP servers** | Se nombra el Model Context Protocol y los MCP servers con los que interactúa el Connector Manager. |
| [18:19](https://www.youtube.com/watch?v=ho00IesajkY&t=1099s) | **Anatomía de un agente bien especificado** | Un agente se define como un detailed scope of work con goal, contexto, tools, permisos, memoria, acciones y stopping conditions, ejemplificado con agendar una cena de equipo. |
| [23:41](https://www.youtube.com/watch?v=ho00IesajkY&t=1421s) | **El loop analyze-act-observe** | El núcleo de los workflows agentic es un loop donde el LLM analiza, actúa y observa si la acción funcionó, y por eso importa la stopping condition. |
| [27:57](https://www.youtube.com/watch?v=ho00IesajkY&t=1677s) | **Human in the loop** | Se discute dónde conviene informar y dar control al humano en el loop, contrastando los escenarios sin connectors, con connectors y totalmente autónomo. |
| [29:36](https://www.youtube.com/watch?v=ho00IesajkY&t=1776s) | **Elephant and Goldfish: contexto y motivación** | Se presenta la técnica profesional de Dave Resnick de Google para tareas con enorme contexto de negocio donde el scope of work debe ser impecable. |
| [33:18](https://www.youtube.com/watch?v=ho00IesajkY&t=1998s) | **El Elephant: interview me y scope of work** | El agente elefante entrevista al usuario durante 30-40 minutos para producir un documento de 4 a 6 páginas con la tarea y los criterios de aceptación. |
| [35:23](https://www.youtube.com/watch?v=ho00IesajkY&t=2123s) | **El Goldfish y el ciclo de refinamiento** | Un agente sin memoria ni contexto evalúa si el documento alcanza para ejecutar la tarea de forma autónoma, y el proceso se repite con goldfish nuevos hasta que no haya preguntas. |
| [41:44](https://www.youtube.com/watch?v=ho00IesajkY&t=2504s) | **Pregunta sobre seguridad de connectors** | Una pregunta de un estudiante sobre dar acceso a email y archivos da pie a la sección de agent safety. |
| [42:49](https://www.youtube.com/watch?v=ho00IesajkY&t=2569s) | **Tres escenarios: ¿qué es lo peor que puede pasar?** | Se presentan tres agentes (reporte de filtración en el dorm, asistente de búsqueda laboral y limpieza de disco) para analizar riesgos con mentalidad pesimista de CISO. |
| [48:13](https://www.youtube.com/watch?v=ho00IesajkY&t=2893s) | **Discusión de riesgos y mitigaciones** | Los estudiantes señalan borrado permanente, emails repetidos o abusivos y fotos sensibles, y se introduce el principio de least-privilege access. |
| [54:38](https://www.youtube.com/watch?v=ho00IesajkY&t=3278s) | **Prompt injection y cierre** | Se retoma el riesgo de prompt injection en LinkedIn y búsqueda web, y se cierra promoviendo el mindset curioso de pensar cómo puede salir mal un agente. |
