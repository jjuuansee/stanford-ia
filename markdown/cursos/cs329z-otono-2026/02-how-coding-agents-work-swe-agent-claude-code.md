# How Coding Agents Work: SWE-agent & Claude Code

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 2 de 18 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=kx6314HoVPI)

## Resumen

John Yang recorre la historia de los coding agents: desde la síntesis de programas y los primeros modelos neuronales para código, pasando por los benchmarks (HumanEval, InterCode, SWE-bench) y la evolución de los harnesses (SWE-agent, OpenHands, Agentless), hasta la vuelta a la simplicidad con mini-SWE-agent. Cierra con los evals actuales y futuros (Terminal-bench, PostTrainBench, ProgramBench, cybersecurity, proactividad) como espacio abierto de investigación.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Coding agent (ReAct en terminal), Program synthesis, pass@k, HumanEval, InterCode, SWE-bench, SWE-agent y harness design, Outcome vs process rewards, Workflow vs agent, mini-SWE-agent, Terminal-bench, Test-time compute

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kx6314HoVPI) | **Introducción y plan de la clase** | Se presenta la clase final sobre coding agents y cómo conecta agentes, datos y evaluación a lo largo de la historia. |
| [04:00](https://www.youtube.com/watch?v=kx6314HoVPI&t=240s) | **Qué es un coding agent** | Se define un coding agent como un loop ReAct instanciado en la terminal, con acciones bash y observaciones de stdout. |
| [07:30](https://www.youtube.com/watch?v=kx6314HoVPI&t=450s) | **Program synthesis: historia pre-neuronal** | Se repasan compiladores, síntesis deductiva e inductiva y métodos de búsqueda simbólicos para generar código desde especificaciones. |
| [13:30](https://www.youtube.com/watch?v=kx6314HoVPI&t=810s) | **Naturalness of software y primeros métodos neuronales** | Se muestra el paso a modelos neuronales para código: code2vec, NL2Bash, retrieval con embeddings, fill-in-the-middle y CodeBLEU. |
| [21:00](https://www.youtube.com/watch?v=kx6314HoVPI&t=1260s) | **Similitud de código vs. corrección** | Se argumenta que la similitud textual no mide corrección y se discute código estilo humano vs. resolver el problema. |
| [25:15](https://www.youtube.com/watch?v=kx6314HoVPI&t=1515s) | **HumanEval y la métrica pass@k** | Se explica el benchmark basado en ejecución de Codex y la métrica pass@k para medir varianza entre muestras. |
| [28:00](https://www.youtube.com/watch?v=kx6314HoVPI&t=1680s) | **InterCode: hacer el coding interactivo** | Se presenta InterCode, que agrega terminal y loop ReAct a benchmarks estáticos, mostrando mejoras con más turnos. |
| [31:00](https://www.youtube.com/watch?v=kx6314HoVPI&t=1860s) | **Preguntas: outcome vs process rewards** | Se discute cómo recompensar interacciones multi-turn, con el predominio de outcome rewards y el ejemplo de Tau-Bench. |
| [34:00](https://www.youtube.com/watch?v=kx6314HoVPI&t=2040s) | **Resultados de InterCode y test-time compute** | Se analizan las ganancias del setting interactivo y las curvas tempranas de test-time compute que inspiraron GRPO. |
| [37:45](https://www.youtube.com/watch?v=kx6314HoVPI&t=2265s) | **SWE-bench: problemas realistas y escalables** | Se explica por qué se pasó de LeetCode a issues de GitHub sobre repositorios completos y su escalabilidad natural. |
| [43:15](https://www.youtube.com/watch?v=kx6314HoVPI&t=2595s) | **Importancia de los harnesses y RSI** | Se traza la línea que va del diseño de harnesses en 2024 a la mejora recursiva de harness, post-training y pre-training. |
| [45:50](https://www.youtube.com/watch?v=kx6314HoVPI&t=2750s) | **SWE-agent: interfaces para modelos** | Se detalla el baseline RAG de SWE-bench y las intervenciones de SWE-agent: editor de archivos, linter, file viewer y manejo de memoria. |
| [56:30](https://www.youtube.com/watch?v=kx6314HoVPI&t=3390s) | **Ablaciones y análisis de trayectorias** | Se responde sobre cómo reportar resultados y ablaciones, y se muestra el valor de analizar trayectorias. |
| [1:00:15](https://www.youtube.com/watch?v=kx6314HoVPI&t=3615s) | **Agentes vs. workflows: AutoCodeRover, OpenHands, Agentless** | Se comparan sistemas basados en workflows con harnesses abiertos, y se suman SWE-search y CodeMonkeys con cómputo en inferencia. |
| [1:07:45](https://www.youtube.com/watch?v=kx6314HoVPI&t=4065s) | **Vuelta a la simplicidad: mini-SWE-agent** | Los modelos absorben el harness vía post-training con múltiples harnesses, lo que habilita harnesses mínimos y tools generadas por el propio modelo. |
| [1:13:45](https://www.youtube.com/watch?v=kx6314HoVPI&t=4425s) | **Evals actuales: SWE-bench saturado y Terminal-bench** | Se muestra la saturación de SWE-bench y la evolución de Terminal-bench hacia crear artefactos digitales con código. |
| [1:18:15](https://www.youtube.com/watch?v=kx6314HoVPI&t=4695s) | **Evals de frontera y cierre** | Se mencionan evals de investigación en IA, código desde cero, ciberseguridad competitiva y proactividad, y se cierra con una nota optimista. |
