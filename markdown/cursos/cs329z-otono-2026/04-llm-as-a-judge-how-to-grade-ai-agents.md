# LLM-as-a-Judge: How to Grade AI Agents

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 4 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=J61-q-mk9y0)

## Resumen

John Yang explica cómo se usa verificación y grading en la evaluación de agentes: unit tests, anotación humana y LLM-as-a-judge. Recorre la evolución desde reemplazar BLEU/ROUGE, pasando por reward models de preferencias humanas (RLHF), hasta agentes que juzgan trayectorias, además de sesgos del judge y cómo reportar resultados con rollouts múltiples (pass@k vs pass^k).

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** LLM-as-a-judge, unit tests como verificación, pass@k, pass^k, reward model, RLHF, position bias, length bias, agent-as-a-judge, G-Eval, Chatbot Arena, nondeterminism

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=J61-q-mk9y0) | **Introducción y plan de la clase** | Se retoma el esquema de benchmarks (entorno, problema, verificación) y se anticipa el foco en la verificación y en LLM-as-a-judge. |
| [04:17](https://www.youtube.com/watch?v=J61-q-mk9y0&t=257s) | **Por qué importa la verificación** | Los unit tests son deterministas pero no cubren tareas abiertas ni cambiantes, y verificaciones defectuosas (SWE-bench, Tau-squared-bench) marcan mal soluciones correctas o incorrectas. |
| [11:16](https://www.youtube.com/watch?v=J61-q-mk9y0&t=676s) | **Nondeterminism: average, pass@k y pass^k** | Se presentan tres formas de reportar varios rollouts por tarea y por qué la elección depende de la naturaleza de la tarea. |
| [14:58](https://www.youtube.com/watch?v=J61-q-mk9y0&t=898s) | **Tipos de graders: unit tests** | Los unit tests son baratos y rápidos, y pueden subir de abstracción (ProgramBench), pero son estáticos, prescriptivos y reductivos. |
| [23:56](https://www.youtube.com/watch?v=J61-q-mk9y0&t=1436s) | **Grading con anotadores humanos** | Humanos como oráculos en GDPval o Co-Gym resuelven tareas abiertas, pero son caros y generan desacuerdo y baja reproducibilidad. |
| [27:35](https://www.youtube.com/watch?v=J61-q-mk9y0&t=1655s) | **Formas de LLM-as-a-judge** | Se distinguen el scoring con rúbrica o referencia y la comparación pairwise, y cómo el judge cubre desde checks exactos hasta preferencias abiertas. |
| [31:18](https://www.youtube.com/watch?v=J61-q-mk9y0&t=1878s) | **Judges reemplazando BLEU y ROUGE** | G-Eval y GPTScore muestran que los LLM correlacionan mejor con humanos que las métricas de n-gram overlap en summarization y diálogo. |
| [39:42](https://www.youtube.com/watch?v=J61-q-mk9y0&t=2382s) | **Fiabilidad del judge frente a expertos** | Se compara la estabilidad y alineación de LLMs con expertos en tareas abiertas, y aparece el sesgo hacia sus propias generaciones y el texto no natural. |
| [42:17](https://www.youtube.com/watch?v=J61-q-mk9y0&t=2537s) | **Reward models y preferencias humanas** | El trabajo de summarization de OpenAI e InstructGPT entrenan reward models sobre preferencias humanas, base de RLHF. |
| [52:51](https://www.youtube.com/watch?v=J61-q-mk9y0&t=3171s) | **Chatbot Arena, MT-Bench y Prometheus** | Variantes pairwise y single-answer, confianza estadística del judge, sesgo de posición y un judge open-source entrenado con rúbricas. |
| [1:00:25](https://www.youtube.com/watch?v=J61-q-mk9y0&t=3625s) | **Agent-as-a-judge: WebVoyager y trayectorias** | Agentes que navegan artefactos y juzgan trayectorias en web, GUI y coding, con resultados mixtos en el juicio de trayectorias. |
| [1:10:59](https://www.youtube.com/watch?v=J61-q-mk9y0&t=4259s) | **Sesgos de orden y longitud en judges** | Se muestran inconsistencias por orden de respuestas, sesgo por longitud en AlpacaEval y Autometrics para judges con pocas etiquetas humanas. |
| [1:15:49](https://www.youtube.com/watch?v=J61-q-mk9y0&t=4549s) | **Resumen de pass@k vs pass^k y cierre** | Se formaliza el cálculo de pass@k y pass^k con n rollouts, se compara con el promedio y se anuncian las próximas clases. |
