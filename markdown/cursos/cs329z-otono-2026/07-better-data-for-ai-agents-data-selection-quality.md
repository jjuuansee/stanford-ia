# Better Data for AI Agents: Data Selection & Quality

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 7 de 18 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=y2cwbmOy12U)

## Resumen

John Yang explica cómo seleccionar y filtrar datos (tareas, entornos y trayectorias) para post-entrenar agentes de código y web. Recorre filtros de validez de tareas, selección de tareas aprendibles para RL con curriculum, filtrado de trayectorias para SFT (incluyendo negativas) y el debate entre más datos y mejores datos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** trayectorias y entornos, validez de tareas, verificadores confiables, reward hacking, tareas aprendibles (GRPO), self-evolving curriculum, SFT como warm-up, rejection fine-tuning, entrenar con trayectorias negativas, masking de acciones, less is more, modelos especializados por dominio

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=y2cwbmOy12U) | **Repaso y plan de la clase** | Se retoman trayectorias y entornos de la clase anterior y se presentan las tres preguntas de investigación sobre selección de datos. |
| [05:20](https://www.youtube.com/watch?v=y2cwbmOy12U&t=320s) | **Motivación: Code World Models y el embudo de datos** | Con millones de trayectorias disponibles, se plantea qué conservar y se propone un modelo mental de embudo: tareas válidas, aprendibles y trayectorias útiles. |
| [10:42](https://www.youtube.com/watch?v=y2cwbmOy12U&t=642s) | **Qué es buen y mal dato** | Se definen los problemas de datos: tareas inválidas, reward hacking, falta de señal y señal redundante, y se adelanta el argumento de 'less is more'. |
| [14:25](https://www.youtube.com/watch?v=y2cwbmOy12U&t=865s) | **SWE-bench Verified: tareas mal especificadas** | OpenAI anotó con humanos las tareas de SWE-bench y halló problemas de especificación y de unit tests que rechazan soluciones válidas. |
| [21:23](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1283s) | **Validación automática: APIGen y CodeMidas** | Se reemplazan anotadores humanos por pipelines de format, execution y semantic checkers, y filtros de flakiness, fuga y reward hacking, mostrando que menos tareas de calidad ganan. |
| [30:26](https://www.youtube.com/watch?v=y2cwbmOy12U&t=1826s) | **Tareas aprendibles y señal de RL** | Una tarea sirve para RL si el modelo la resuelve algunas veces pero no todas, lo que da gradiente útil, y la distribución de dificultad se desplaza durante el entrenamiento. |
| [33:41](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2021s) | **Curriculum auto-evolutivo: DAPO, LEGO-RL, WebRL** | Se rehacen los filtros cada n pasos y se generan tareas más difíciles para mantener señal de aprendizaje, con ganancias en SWE y WebArena. |
| [42:07](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2527s) | **Preguntas: costo del filtrado y contaminación** | Se discute si vale la pena filtrar según el presupuesto de cómputo y el riesgo de que tareas sintéticas se parezcan al test set. |
| [49:03](https://www.youtube.com/watch?v=y2cwbmOy12U&t=2943s) | **SFT como warm-up y trayectorias malas** | Se explica el rol de SFT antes de RL y cómo trayectorias de entornos defectuosos arrastran malos comportamientos. |
| [52:16](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3136s) | **Verificación y atajos en SWE (Qwen)** | Se analizan atajos como mirar el Git history, tampering del results.xml e internet, y se muestra que limpiarlos baja el score pero mejora la señal. |
| [57:59](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3479s) | **SWE-Prime: entrenar solo acciones de calidad** | Además de filtrar trayectorias, se enmascaran las acciones espurias o erróneas para entrenar solo en las buenas y ahorrar cómputo. |
| [1:01:03](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3663s) | **Aprender de trayectorias fallidas** | Se entrena con trayectorias negativas marcadas como lo que no hay que hacer, frente a rejection fine-tuning, para cubrir más distribución de tareas. |
| [1:06:26](https://www.youtube.com/watch?v=y2cwbmOy12U&t=3986s) | **¿Más datos o mejores datos? LIMI y SWE-smith** | Se ve que con presupuesto fijo o casos especializados conviene un subconjunto chico y de calidad, aunque a igual calidad más escala suele ayudar. |
| [1:12:59](https://www.youtube.com/watch?v=y2cwbmOy12U&t=4379s) | **Cierre y adelanto de evaluación** | Se resumen los filtros independientes del modelo y los dependientes de capacidades, y se anticipa la próxima clase sobre evaluación. |
