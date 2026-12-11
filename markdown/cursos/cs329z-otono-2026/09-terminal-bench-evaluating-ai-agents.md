# Terminal-Bench: Evaluating AI Agents

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 9 de 18 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=7GW-9ug2nvw)

## Resumen

Charla invitada de Alex Shaw y Ryan Marten (Laude Institute) sobre Terminal-Bench y Harbor. Parten de la historia de la ingeniería de software —de lo deductivo a lo inductivo— para argumentar que la evaluación empírica se vuelve la fuente de verdad en el desarrollo de agentes. Luego explican cómo diseñar tareas, verifiers, entornos y la infraestructura de evals, cómo evitar reward hacking, y responden preguntas.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Terminal-Bench, Harbor, desarrollo deductivo vs inductivo, eval-driven development, task / trial / trajectory, verifier, reward hacking, alineación instrucción-verifier, Oracle agent, separate verifier mode, versionado de tareas, QA de tareas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7GW-9ug2nvw) | **Presentación e introducción a la charla** | Se presenta a los invitados, Terminal-Bench y Harbor, y su relación con la homework 2 sobre evals de agentes. |
| [01:07](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=67s) | **Historia del software: de código máquina a Fortran** | Recorrido desde instrucciones numéricas y assembly hasta lenguajes de alto nivel, con citas sobre programación como ciencia deductiva. |
| [05:28](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=328s) | **Del software deductivo al ML inductivo** | Se contrasta el ciclo de vida lineal de SWE con el iterativo de ML, basado en datos, evaluación y experimentos. |
| [09:06](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=546s) | **LLMs y agentes como software inductivo** | Desde scaling laws y ChatGPT hasta agentes que ejecutan programas, y la tesis de que todo el software será inductivo. |
| [13:22](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=802s) | **Los outputs como fuente de verdad** | Con el ejemplo del extractor de teléfonos, se muestra que el rol humano pasa de especificar a evaluar. |
| [17:32](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1052s) | **Por qué la terminal y qué es Terminal-Bench** | Bash como herramienta universal para LLMs, la adopción del benchmark en model cards y su comunidad de contribuidores. |
| [20:44](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1244s) | **Orígenes de Terminal-Bench y estructura de una tarea** | Del K Prize y SWE-bench a un benchmark general, con instrucción, entorno Docker y tests como componentes. |
| [24:28](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1468s) | **Harbor y eval-driven development** | Harbor como framework de evals, definiciones de task, trial, verifier y trajectory, y formato agnóstico de agente. |
| [29:44](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=1784s) | **Diseño de tareas: instrucción y entorno** | Instrucciones concisas, completas y naturales, y entornos realistas, aislados y con poca flakiness. |
| [37:10](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=2230s) | **Diseño de verifiers y reward hacking** | Verifiers como clasificadores, programáticos vs LLM judge, modo de verifier separado y soluciones tipo Oracle. |
| [43:32](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=2612s) | **Infraestructura de evaluación y rollouts** | Metas de confiabilidad, reproducibilidad, velocidad y portabilidad, y la similitud entre datos de train y test para agentes. |
| [47:12](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=2832s) | **Mantenimiento: QA, versionado y reporte** | Checks estáticos y con agentes, Oracle y red teaming, versionado semántico de tareas y publicación de resultados completos. |
| [56:41](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3401s) | **Evals offline vs online y hill climbing** | Se sitúan los evals automatizados offline frente a producción y manual, como lazo más ajustado para mejorar agentes. |
| [57:45](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3465s) | **Preguntas: simulación de usuarios y SWE-bench** | Agentes que simulan usuarios con entornos multicontainer, y relación entre SWE-bench y Terminal-Bench. |
| [1:00:56](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=3656s) | **Preguntas: realismo, cobertura y futuro** | Cómo lograr entornos realistas, qué tareas construir y la visión a futuro de benchmarks y Harbor. |
| [1:09:20](https://www.youtube.com/watch?v=7GW-9ug2nvw&t=4160s) | **Preguntas: generar evals desde observación y traces** | Crear evals desde datos online, el valor humano en el verifier y la importancia de publicar todos los traces. |
