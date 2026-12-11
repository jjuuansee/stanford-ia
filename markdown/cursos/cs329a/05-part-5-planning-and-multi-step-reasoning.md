# Part 5 · Planning and Multi-Step Reasoning

**CS329A — Self-Improving AI Agents** · Clase 5 de 9 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ml_fp9XkB8Y)

## Resumen

Clase de CS329A sobre planificación y razonamiento multi-step en agentes de lenguaje. Se revisan tres papers: LATs (Monte Carlo tree search aplicado a LLMs con acciones y reflexión), SPRINT (planificación y ejecución en paralelo del razonamiento) y SWiRL (RL multi-step con datos sintéticos y tool use sin ejecutar herramientas durante el entrenamiento).

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Language Agent Tree Search (LATs), Monte Carlo tree search, UCT (exploración vs explotación), LLM-as-a-Judge, self-consistency, reflection, backpropagation de valores en el árbol, SPRINT: plan y ejecución en paralelo, DAG de pasos de razonamiento, SWiRL, process reward vs outcome reward, generalización entre herramientas y dominios

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ml_fp9XkB8Y) | **Intro: razonar, actuar y buscar** | Se presenta la clase y el problema de tareas multi-step donde el modelo debe razonar, actuar y buscar, con el ejemplo de planear un viaje. |
| [02:11](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=131s) | **Motivación de LATs y comparación con trabajos previos** | LATs trae MCTS al razonamiento de LLMs para diversificar planes e incorporar feedback del entorno, y se diferencia de Math-Shepherd y ReAct. |
| [07:26](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=446s) | **Las seis etapas de LATs con un ejemplo** | Selección, expansión, evaluación, simulación, backpropagation y reflexión, ilustradas con el ejemplo del laberinto con puertas y puntaje que combina LLM-as-a-Judge y self-consistency. |
| [13:15](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=795s) | **UCT y backpropagation de valores** | Se explican la fórmula UCT que balancea exploración y explotación, la actualización de valores al final de la trayectoria y la reflexión del modelo. |
| [17:00](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1020s) | **Resultados y límites de LATs** | Resultados en HotPotQA y WebShop con más compute en test time, y limitaciones como el costo y las acciones irreversibles. |
| [20:42](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1242s) | **Discusión sobre LATs** | Preguntas del público sobre alternativas a UCT (multi-armed bandits) y sobre el manejo de acciones repetidas en el árbol. |
| [23:20](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1400s) | **SPRINT: motivación del razonamiento paralelo** | Los modelos de razonamiento piensan más en problemas difíciles, pero muchos pasos son independientes y podrían ejecutarse en paralelo mediante planners y executors. |
| [27:04](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1624s) | **Datos de SPRINT: anotación y DAG** | Se usa un LLM para anotar trazas de razonamiento en planes y ejecuciones, armar un DAG de dependencias y empaquetar pasos paralelos para el fine-tuning. |
| [31:53](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1913s) | **Inferencia paralela y preguntas** | Cómo el modelo emite tags de plan y ejecución que se corren en paralelo, reduciendo latencia; el público pregunta por replanificación y arquitectura. |
| [36:45](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=2205s) | **Resultados de SPRINT y generalización** | Fine-tuning de R1 Distill-Qwen-7B en MATH reduce tokens secuenciales, mejora accuracy y generaliza a Countdown y GPQA. |
| [39:35](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=2375s) | **Preguntas sobre SPRINT: contradicciones y balance** | Se discuten contradicciones entre ramas paralelas, balanceo de carga, ancho del árbol y más ahorro en problemas difíciles. |
| [46:30](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=2790s) | **Tool use extensivo y oportunidades con RL** | Se menciona el uso masivo de herramientas en Sonnet 4.5, aclaraciones sobre inferencia y posibles extensiones de SPRINT con RL y GRPO. |
| [50:20](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3020s) | **SWiRL: motivación y objetivos de diseño** | Los desafíos de errores acumulados y de usar herramientas durante el entrenamiento, y las metas: saber cuándo llamar tools, recuperarse de errores y generalizar. |
| [54:31](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3271s) | **SWiRL: generación sintética multi-step y filtrado** | Se generan trayectorias paso a paso con tool calls offline, se puntúa cada paso con LLM-as-a-Judge y se filtra por proceso o por resultado. |
| [58:14](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3494s) | **SWiRL: entrenamiento RL sin ejecutar herramientas** | El RL optimiza la recompensa de cada acción dado el contexto previo, juzgando la calidad de la query sin ejecutar la herramienta. |
| [1:04:11](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3851s) | **SWiRL: inferencia iterativa con tools** | En inferencia se le pide al modelo paso a paso que use la herramienta o emita la respuesta final dentro de tags. |
| [1:06:16](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3976s) | **Setup experimental y efecto del filtrado** | Datos sintéticos con Gemma-2-27b sobre HotPotQA y GSM8k; el filtrado solo por proceso rinde mejor en RL que exigir también outcome correcto. |
| [1:08:23](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=4103s) | **Generalización entre herramientas y dominios** | Entrenar con calculadora mejora HotPotQA y viceversa, con mejoras al escalar los datos sintéticos, lo que sugiere que se aprende a pensar por pasos. |
| [1:11:05](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=4265s) | **RL vs SFT y conclusiones** | La recompensa de proceso por paso mejora tras el RL, el RL supera al SFT, y se resumen las conclusiones de la clase. |
