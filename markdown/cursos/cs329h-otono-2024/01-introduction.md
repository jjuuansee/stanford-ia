# Introduction

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 1 de 8 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ApF2OenMgfc)

## Resumen

Clase introductoria de CS329H sobre aprendizaje automático a partir de preferencias humanas. Se presentan la logística del curso (textbook, homeworks, proyecto grupal), el encuadre del campo (elicitación eficiente y efectiva de valores y preferencias) y un recorrido por aplicaciones como RLHF, recommender systems, robótica y metric elicitation. También se discuten problemas abiertos como reward models, reward hacking, sesgos de los labelers y ética.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** human preferences, RLHF, reward model, pairwise preferences, DPO, supervised fine-tuning, reward hacking, metric elicitation, dueling bandits, query efficiency, recommender systems, sesgo de los labelers

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ApF2OenMgfc) | **Presentación y estructura del curso** | Se presenta el equipo docente, el carácter nuevo del curso, el textbook y los cuatro módulos (modelado de elección humana, preference learning, optimización model-free y valores/alineación). |
| [03:49](https://www.youtube.com/watch?v=ApF2OenMgfc&t=229s) | **Homeworks, proyecto y participación** | Se explican el peso del 60% en homeworks, los proyectos en grupos de hasta cinco personas y la participación vía Ed y GitHub. |
| [07:01](https://www.youtube.com/watch?v=ApF2OenMgfc&t=421s) | **Background del instructor y definición del campo** | Se cuenta la experiencia previa en metric elicitation y se propone una definición del área centrada en elicitar valores y preferencias de forma eficiente y efectiva. |
| [11:12](https://www.youtube.com/watch?v=ApF2OenMgfc&t=672s) | **Por qué 'interactivamente' y qué es preferencia** | Se discute que todo el ML aprende de humanos de forma implícita, mientras que este curso se enfoca en señales explícitas e interactivas, incluida la inconsistencia humana. |
| [14:52](https://www.youtube.com/watch?v=ApF2OenMgfc&t=892s) | **Alcance, aplicaciones y prerrequisitos** | Se enumeran fundamentos (economía, psicología), aplicaciones (lenguaje, robótica, logística) y los prerrequisitos de ML básico. |
| [17:27](https://www.youtube.com/watch?v=ApF2OenMgfc&t=1047s) | **El humano en el loop y supuestos** | Se plantean preguntas sobre racionalidad, ruido, expertise, agregación de preferencias individuales y grupales, y comportamiento estratégico. |
| [20:33](https://www.youtube.com/watch?v=ApF2OenMgfc&t=1233s) | **Dimensión ética y representatividad** | Se discute que elegir de quién se obtienen preferencias tiene efectos downstream y cómo representar distintos grupos, más preguntas sobre pocos datos y proyectos. |
| [27:32](https://www.youtube.com/watch?v=ApF2OenMgfc&t=1652s) | **Qué queda fuera y feedback humano en ML** | Se aclara lo que no se cubre (decisiones del diseñador, inductive biases, HCI) y se muestra cómo el feedback humano atraviesa todo el pipeline de ML. |
| [32:17](https://www.youtube.com/watch?v=ApF2OenMgfc&t=1937s) | **Pipeline de RLHF y antecedentes en NLP** | Se repasan ejemplos históricos de feedback humano en lenguaje y los pasos de pre-training, supervised fine-tuning, comparison data y optimización con PPO. |
| [40:12](https://www.youtube.com/watch?v=ApF2OenMgfc&t=2412s) | **Preguntas: implementación, datos y reward models** | Se discuten el trabajo con GPUs, por qué la academia usa menos preferencias, la dificultad de reusar reward models y el rol de DPO frente a reward models explícitos. |
| [55:01](https://www.youtube.com/watch?v=ApF2OenMgfc&t=3301s) | **Motivaciones y huecos actuales** | Se muestran resultados de summarization con feedback humano, razones para usar preferencias y problemas como sesgos hacia respuestas largas, hallucination y ética del labeling. |
| [1:03:31](https://www.youtube.com/watch?v=ApF2OenMgfc&t=3811s) | **Sesgos de valores en modelos de lenguaje** | Un estudio con la encuesta Pew muestra que los modelos reflejan opiniones de grupos californianos y estadounidenses. |
| [1:06:07](https://www.youtube.com/watch?v=ApF2OenMgfc&t=3967s) | **Aplicaciones: exoesqueleto y metric elicitation** | Se presentan la calibración de un exoesqueleto con preferencias por pares, dueling bandits, metric elicitation e inverse decision theory. |
| [1:10:52](https://www.youtube.com/watch?v=ApF2OenMgfc&t=4252s) | **Recommender systems, RL y reward hacking** | Se cubren sistemas de recomendación, aprendizaje de demostraciones en RL y el ejemplo del bote que explota la función de recompensa. |
| [1:15:07](https://www.youtube.com/watch?v=ApF2OenMgfc&t=4507s) | **Supuestos de modelado y cierre** | Se resumen los supuestos de humano racional y modelos de elección discreta, el enfoque de breadth sobre depth y lo que viene en la próxima clase. |
