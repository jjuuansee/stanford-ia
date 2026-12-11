# Stanford Webinar - Building Trustworthy AI: Navigating Security in the Agentic Era

**Videos sueltos de IA** · Clase 23 de 98 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=TfAJZJTPBoY)

## Resumen

Webinar de Stanford con Neil Dwani y Vinay (Venet) Raalo, ex responsable de safeguards en Anthropic y CTO de Roost, sobre cómo construir IA confiable en la era de los agentes. Se abordan los atributos de trustworthiness, la colaboración entre equipos de seguridad y safety, evaluación previa y posterior al lanzamiento, el balance entre velocidad y riesgo, y los riesgos emergentes como prompt injection, MCP y jailbreaks.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** trustworthy AI, prompt injection, jailbreak, MCP (Model Context Protocol), agentes de IA, post-training y alineación, guardrails y clasificadores, RAG para mitigar hallucinations, model extraction, separación entre datos y control, red teaming y evaluación probabilística, vibe coding y código inseguro

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TfAJZJTPBoY) | **Presentación de los invitados y contexto** | Se presenta a Neil Dwani y Venet Raalo, su trayectoria en Google, Anthropic y Stanford, y su relación previa en la lucha contra el ad spam y el click fraud. |
| [04:50](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=290s) | **Qué significa una IA confiable** | Venet propone condiciones como robustez técnica, seguridad funcional, adecuación social, explicabilidad y privacidad; Neil complementa con el paper TrustLLM y sus ocho características como truthfulness, safety, fairness y accountability. |
| [11:33](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=693s) | **Colaboración entre equipos de safety y seguridad** | Se explica cómo los equipos de safety (a nivel transacción) y de seguridad (a nivel resultado) deben alinear políticas, procesos y detección, con la mentalidad de ser paranoico y estar preparado. |
| [19:19](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=1159s) | **Evaluación y verificación antes y después del lanzamiento** | Se describen post-training, alineación con Constitutional AI, guardrails, monitoreo y respuesta, y por qué la evaluación de sistemas no deterministas debe ser basada en muestreo. |
| [23:30](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=1410s) | **Velocidad al mercado versus riesgos de seguridad** | Se analiza el lema 'move fast and break things' de Facebook y la metáfora de la autobahn alemana para argumentar que hace falta un balance con guardrails. |
| [27:40](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=1660s) | **Riesgos de los agentes de IA y el protocolo MCP** | Se define agentic AI, se critica que MCP no tenga seguridad integrada (cifrado, autenticación, verificación) y se mencionan riesgos de exfiltración de datos y ejecución de código no confiable. |
| [35:59](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=2159s) | **Clases de ataque que más preocupan** | Venet menciona riesgos catastróficos como virus diseñados con IA, deepfakes, dependencia emocional y desigualdad; Neil destaca que el prompt injection amenaza el control del sistema. |
| [42:14](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=2534s) | **Prompt injection: qué es y cómo defenderse** | Se explica la confusión entre datos y control, con paralelos a la SQL injection, y se presentan defensas como jerarquía de instrucciones, clasificadores y el ejemplo del agente de Salesforce. |
| [50:02](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=3002s) | **Hallucinations, jailbreaks y model extraction** | Se definen estos ataques y se proponen defensas como RAG, system prompts fuertes y constitutional classifiers, con la aclaración de que siempre aparecen nuevos. |
| [56:50](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=3410s) | **Prácticas clásicas de seguridad aplicadas a IA** | Se proponen criptografía para separar instrucciones y datos, control de accesos con mínimo privilegio, desconfiar del input del usuario y hacer revisiones de diseño de seguridad. |
| [57:21](https://www.youtube.com/watch?v=TfAJZJTPBoY&t=3441s) | **Cierre, preguntas y mensaje de esperanza** | Los invitados destacan la apertura de la investigación en safety, el rol de los gobiernos y la necesidad de más profesionales en el campo, y se invita a enviar preguntas por YouTube y LinkedIn. |
