# Stanford CS229 I Machine Learning I Building Agents That Do the Work of Human Software Engineers

**Artificial Intelligence** · Clase 39 de 58 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=z7RBPQL0rZ4)

## Resumen

Charla de Stanford CS229 sobre cómo construir agentes que hacen el trabajo de ingenieros de software, presentando un demo de un sistema que investiga alertas de producción. Luego recorre la escalera de complejidad desde una sola llamada a un LLM hasta sistemas multiagente, con sus límites, evaluación y aprendizaje continuo.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** agentes de software, sistemas multiagente, tool use, feedback loop actor-critic, planning loop, guardrails, orquestación (scatter-gather, orchestrator loops), contexto y statefulness de agentes, ventana de contexto, evaluación end-to-end, post-training vs memoria, tokens y costo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=z7RBPQL0rZ4) | **Motivación: agentes que hacen trabajo de ingenieros** | Se presenta el objetivo de construir agentes para tareas de software engineering y el peso del mantenimiento de sistemas de producción. |
| [05:49](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=349s) | **Demo de un agente de investigación de incidentes** | Se muestra un sistema multiagente que recibe una directiva de alto nivel, consulta herramientas de observabilidad y propone la causa raíz y el fix. |
| [14:20](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=860s) | **Grado de automatización y aprendizaje de nuevas features** | Se discute cuánto del plan está hardcodeado frente a libre y si el sistema necesita reentrenamiento manual al sumar funcionalidades. |
| [16:55](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=1015s) | **Principio de simplicidad y LLM de una sola pasada** | Se plantea usar la solución más simple que funcione y se muestran los límites de una llamada única a un LLM con logs de un caso de falla de pagos. |
| [20:41](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=1241s) | **Actor-critic como primer ciclo de feedback** | Un LLM crítico evalúa las propuestas del actor y devuelve feedback, pero sigue limitado a los datos que se le pasaron y sin memoria persistente. |
| [22:46](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=1366s) | **Tools: definición, invocación y límites** | Se explica qué es una tool, cómo se describe en el prompt con nombre, descripción y schema, y cómo el LLM emite llamadas estructuradas y decide en un loop. |
| [26:27](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=1587s) | **De LLM con tools a agente con planificación** | Se define agente como LLM con tools más loop de planificación, ejecución autónoma, memoria y guardrails, y se aplica al ejemplo de pagos. |
| [31:09](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=1869s) | **Límites de un agente único** | Se enumeran los problemas de un solo agente: dilema amplitud-profundidad, fragilidad del plan, cuello de botella centralizado, propagación de errores y sobrecarga de tools. |
| [33:44](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2024s) | **Control de tool calls destructivas** | Se aclara que las restricciones deben implementarse en código dentro de la tool, no confiando en el prompt, y que operaciones riesgosas se exponen solo mediante APIs controladas. |
| [35:20](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2120s) | **Evaluación y debugging de sistemas de agentes** | Se propone evaluar cada paso del pipeline además del end-to-end, recolectar datos con hacks y usar otros LLMs para diagnosticar fallas. |
| [37:56](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2276s) | **Multiagente como sistema distribuido** | Se analogan agentes a funciones o servicios y sistemas multiagente a programas distribuidos, con motivos como especialización, contexto largo, decisiones centralizadas y errores. |
| [41:36](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2496s) | **Ejemplo y patrones de orquestación multiagente** | Se muestra el caso de pagos con un orquestador que delega en agentes de logs y dashboards, y se presentan patrones como scatter-gather y orchestrator loops. |
| [44:13](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2653s) | **Contexto compartido, statefulness y asincronía** | Se comparan estrategias para decidir qué contexto ve cada agente, desde ver todo hasta un RPC sin estado, y los desafíos de llamadas paralelas. |
| [49:26](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=2966s) | **Frameworks, especialización de agentes y pasado de contexto** | Se responde sobre frameworks de orquestación, cómo especializar agentes con prompts o fine-tuning y cómo se pasa el contexto entre ellos. |
| [53:37](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=3217s) | **Ventana de contexto, elección de modelos y agentes perpetuos** | Se analiza cómo mitigar el crecimiento del contexto con resúmenes, por qué conviene rutear modelos según tarea y costo, y si las ventanas largas harán obsoletos los multiagente. |
| [58:46](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=3526s) | **Eficiencia de tokens y memoización de resultados** | Se argumenta que gastar tokens en problemas difíciles vale la pena y se sugiere guardar resultados parciales en scratch pads o file systems para no recomputar. |
| [1:00:19](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=3619s) | **Límites de la analogía y evaluación no determinística** | Se explica que los tests son estocásticos, que es difícil atribuir fallas en sistemas complejos y que la asignación de crédito se parece al problema de RL. |
| [1:02:27](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=3747s) | **Cómo aprende un agente de sus errores** | Se plantea que los LLMs son funcionales y no aprenden solos, y que la mejora puede venir de reentrenar o de agregar memoria externa. |
| [1:04:01](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=3841s) | **Post-training frente a memoria externa** | Se comparan ventajas y desventajas de incorporar conocimiento en los pesos con fine-tuning frente a inyectarlo en el contexto desde una base de memoria. |
| [1:07:08](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=4028s) | **Preguntas abiertas: parches al modelo y prompting** | Se plantean problemas como actualizar un modelo sin olvidar lo aprendido, entender por qué un prompt funciona y lograr que el modelo reconozca su incertidumbre. |
| [1:10:14](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=4214s) | **Limitaciones actuales y herramientas pensadas para humanos** | Se señala que razonamiento, contexto y tools diseñadas para humanos limitan a los agentes, y se proyecta un futuro donde las personas fijan objetivos y criterio. |
| [1:13:57](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=4437s) | **Telemetría abierta y guardrails en producción** | Se discute si OpenTelemetry sirve para trazar agentes y cómo limitar el acceso a sistemas productivos, dando prioridad a tools de solo lectura y controles externos. |
| [1:17:03](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=4623s) | **Inglés como lenguaje de programación y diseño para agentes** | Se debate si el inglés, la voz o lenguajes formales serán la interfaz, y se recomienda diseñar APIs simples y documentadas que el LLM pueda usar bien. |
| [1:20:43](https://www.youtube.com/watch?v=z7RBPQL0rZ4&t=4843s) | **Complejidad de producción y criterio de parada** | Se cierra con la dificultad de verificar resultados y decidir cuándo detenerse al investigar logs infinitos, ya que no hay una respuesta correcta única. |
