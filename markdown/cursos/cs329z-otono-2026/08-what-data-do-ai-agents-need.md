# What Data Do AI Agents Need?

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 8 de 18 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=HbgZFwWj4vY)

## Resumen

John Yang explica qué datos necesitan los agentes de IA para que el propio modelo de lenguaje sea más agéntico: trajectories (demostraciones) y environments (para RL). Recorre estrategias para generar datos a escala —demostraciones humanas, minado de la web, síntesis con LLMs, tareas y entornos sintéticos— y cierra con los riesgos: reward hacking, memorización, overfitting a un harness y mode collapse.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** agentic data, trajectories, environments, rollout, SFT vs RL, ReAct loop, SWE-bench / SWE-smith, verificación (tests, LLM judge), reward hacking, overfitting a un harness, mode collapse, simulated user

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HbgZFwWj4vY) | **Presentación y mapa del curso** | John se presenta, repasa lo visto (ReAct, RAG, memoria, multi-agente, optimización) y anuncia la segunda mitad: datos, evaluación y tipos de agentes. |
| [01:39](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=99s) | **Roadmap y tesis: los datos hacen agentes** | Plantea que la mejora reciente de los agentes (de SWE-bench a terminal bench) se debe en gran parte a los datos y no solo al scaffolding. |
| [03:42](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=222s) | **Por qué los datos importan tanto** | Del modelo congelado a entrenarlo: los labs no abren sus datos, hay startups de data vending y el formato pasa a ser trajectories y environments. |
| [07:22](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=442s) | **Etapas de entrenamiento y formas de los datos** | Repasa pretraining, mid-training/fine-tuning y RL post-training, y la analogía del libro de texto frente al laboratorio para justificar los environments. |
| [10:32](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=632s) | **Selección de datos y preguntas del público** | Cómo elegir qué trajectories y environments usar con presupuesto limitado (OpenThoughts-Agent) y por qué importa la mezcla y el harness. |
| [14:43](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=883s) | **Qué son trajectories y environments** | Define una trajectory como un JSON de acción-observación-thought, y un environment como problema, entorno y verificación, con rollouts que generan trajectories. |
| [19:02](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=1142s) | **Verificación y SFT frente a RL** | Tipos de verificación (unit tests, LLM judges, rúbricas, preferencias humanas) y la diferencia entre imitation learning (SFT) y RL, con escalas de datos de DeepSeek. |
| [25:20](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=1520s) | **Estrategia 1: demostraciones humanas** | Mind2Web y OpenCUA graban a anotadores humanos en web y escritorio, con el desafío de mapear acciones crudas a un action space usable. |
| [37:40](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=2260s) | **Estrategia 2: minar artefactos de la web** | SWE-rebench automatiza tareas desde PRs de GitHub, AgentTrek convierte tutoriales de wikiHow en trajectories y se discute el uso de videos de YouTube. |
| [54:25](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=3265s) | **Estrategia 3: síntesis de trajectories con LLMs** | Instruction-first vs interaction-first: Synatra sintetiza sin ejecutar, y OS-Genesis y NNetNav exploran al azar y reconstruyen tareas con personas. |
| [1:04:47](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=3887s) | **Estrategia 4: tareas y entornos sintéticos** | SWE-smith rompe repos funcionales para generar decenas de miles de tareas, comparado con R2E-Gym y su síntesis de tests y enunciados. |
| [1:12:10](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=4330s) | **Estrategia 5: entornos y usuarios simulados** | AgentScaler simula bases de datos y web, TAU-bench agrega usuarios simulados con personas, y DreamGym usa el LLM como environment. |
| [1:15:57](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=4557s) | **Reward hacking y entornos con loopholes** | El git checkout al commit futuro en SWE-bench, tests modificados, respuestas hardcodeadas y el estudio de Anthropic sobre transferencia de misalignment. |
| [1:20:36](https://www.youtube.com/watch?v=HbgZFwWj4vY&t=4836s) | **Contaminación, harness y overfitting** | Opus 4.6 buscando respuestas de BrowseComp, memorización en SWE-bench Verified, entrenar con varios harnesses y mode collapse con demasiado SFT/RL; cierre y adelanto de filtrado de datos. |
