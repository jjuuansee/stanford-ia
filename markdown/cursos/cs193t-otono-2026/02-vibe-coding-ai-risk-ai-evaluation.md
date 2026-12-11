# Vibe Coding, AI Risk & AI Evaluation

**CS193T — Thinking with AI (Otoño 2026)** · Clase 2 de 7 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=0Uk4uLjuEeY)

## Resumen

Clase de CS193T sobre cómo tomar control de la IA: primero cierra el proceso de vibe coding (spec, goldfish nuevo que implementa, goldfish nuevo que revisa) y luego cubre los riesgos post-deployment, el NIST AI RMF, las políticas de datos de Stanford y la evaluación de modelos. Termina con ground truth, data sets of convenience y casos reales como Citizen y el smart cropping de Twitter.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** vibe coding, agentic engineering, elephant y goldfish, distribution shift, survivorship bias, counterfactual, NIST AI RMF, map, measure, manage, LLM as judge, ground truth, data sets of convenience, evals vs product metrics

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0Uk4uLjuEeY) | **Intro y origen del vibe coding** | Se presenta el tutorial de la semana con Claude Code y Codex, y el origen del término vibe coding y su mala fama inicial. |
| [03:21](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=201s) | **Hacer que la IA se escriba fuera del proceso** | Se propone usar vibe coding para crear herramientas que reemplacen llamadas repetidas a un LLM, alineado con el uso responsable y eficiente en tokens. |
| [07:11](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=431s) | **Proceso: preparar, codear y revisar** | Se cierra el ciclo elephant-goldfish: spec detallada, goldfish nuevo que implementa con el humano en el loop y otro goldfish escéptico que revisa el código. |
| [14:09](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=849s) | **Preguntas: tests y contexto del código** | Se responde sobre unit tests dentro de la spec y cómo transmitir restricciones del código base mediante la spec y citas a documentos. |
| [16:49](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=1009s) | **Fase post-deployment y distribution shift** | Aunque se testee antes, las condiciones cambian: los usuarios adaptan su conducta, hay prompt injection (ejemplo del autograder) y modelos que actualizan pesos. |
| [24:51](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=1491s) | **Ejercicio de despidos y survivorship bias** | Un sistema que predice desempeño y despide empleados carece del counterfactual; se propone despedir solo una fracción aleatoria para medirlo. |
| [30:17](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=1817s) | **NIST AI Risk Management Framework** | Se explica qué es NIST y las funciones map, measure y manage, con la cultura de seguridad en el centro del framework. |
| [40:22](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=2422s) | **Ciclo de vida completo y decommissioning** | Se enfatiza atender todo el ciclo del producto, desde el diseño hasta el retiro, incluyendo qué pasa con los datos sobrantes. |
| [43:30](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=2610s) | **Políticas de datos de Stanford y regla de oro** | Se revisan las tres clasificaciones de datos y las herramientas de IA aprobadas, y la regla de no ingresar sobre otros lo que no querrías sobre vos. |
| [47:17](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=2837s) | **Regla de oro aplicada a casos de IA** | Lista de ejemplos provocativos (cámaras, precios personalizados, salarios, fotos editadas) para discutir en grupos. |
| [51:06](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=3066s) | **Evals, product metrics y LLM as judge** | Se distingue evaluar el modelo de medir el negocio, y se explica usar un LLM para juzgar a escala respuestas subjetivas, además de benchmarks y leaderboards. |
| [58:12](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=3492s) | **Ground truth y data sets of convenience** | Los datasets usados como verdad difieren de la realidad; el caso de la app Citizen y los registros policiales de Ruha Benjamin lo ilustra. |
| [1:04:38](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=3878s) | **Caso del smart cropping de Twitter** | La comunidad evaluó el algoritmo de recorte de imágenes y mostró un sesgo, ejemplo de falta de testing predeployment. |
| [1:08:22](https://www.youtube.com/watch?v=0Uk4uLjuEeY&t=4102s) | **Cierre: evaluaciones ciudadanas y tarea** | Se invita a pensar qué preguntas sobre los modelos se podrían estudiar de forma cuantitativa para el tutorial siguiente. |
