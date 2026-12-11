# Lecture 18

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 18 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=9iyx-sk1Q28)

## Resumen

Es la última clase de CS330, dedicada a fronteras y desafíos abiertos en multitarea y meta-learning. Se divide en dos partes: cómo editar y adaptar LLMs preentrenados sin negative transfer y cómo llevar LLMs a robótica, y cómo hacer que el reinforcement learning aproveche más datos (aprendizaje autónomo, datos de video, sequence modeling y lifelong RL), cerrando con los desafíos abiertos.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Zero-shot generalization, Model editing, Negative transfer, Verificadores para razonamiento matemático, Imitation learning condicionado por lenguaje, Play data no estructurada, Reward functions aprendidas, Offline RL, Aprendizaje autónomo sin resets, Decision Transformer, Lifelong RL y forward transfer, Desafíos abiertos de generalización

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9iyx-sk1Q28) | **Logística y presentación de la última clase** | Se repasan fechas del cierre (office hours, poster session, entrega de proyectos y encuesta final) y se presenta el temario de frontiers en dos partes. |
| [02:42](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=162s) | **Zero-shot generalization de los LLMs como motivación** | Se introduce por qué los LLMs son interesantes por su zero-shot generalization, vista como meta-learning implícito. |
| [03:45](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=225s) | **Editar redes preentrenadas con un solo ejemplo** | Eric Mitchell presenta model editing como one-shot learning con restricción de localidad, meta-aprendiendo una transformación del gradiente sin cambiar la inicialización, con preguntas de la audiencia. |
| [12:35](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=755s) | **LLMs aplicados a math word problems y código** | Se muestra cómo GPT-3 con verificadores resuelve problemas matemáticos y cómo Codex genera código a partir de instrucciones escritas como comentarios. |
| [15:43](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=943s) | **Generalización zero-shot en robótica con lenguaje (BC-Z)** | Eric Jang muestra una policy de imitation learning condicionada por embeddings de lenguaje que generaliza a instrucciones y combinaciones de objetos no vistas, y discute el rol composicional del lenguaje. |
| [25:52](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=1552s) | **Aprendizaje a partir de play data con lenguaje** | Corey Lynch presenta cómo entrenar una policy con datos de play no estructurada, anotaciones crowd-sourced mínimas y embeddings de un LLM preentrenado para seguir instrucciones sinónimas e incluso en francés. |
| [36:47](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=2207s) | **Reward functions con lenguaje desde datos offline** | Suraj Nair muestra cómo aprender un clasificador de completitud de instrucciones como reward para offline RL a partir de datos subóptimos anotados, con buena generalización gracias al LLM preentrenado. |
| [45:43](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=2743s) | **Transición: RL como data sponge** | Se compara la capacidad de absorber datos de los LLMs con la de RL multitarea y se plantean las cuatro charlas siguientes sobre cómo hacer que RL aproveche más datos. |
| [48:23](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=2903s) | **Aprendizaje autónomo de RL sin resets humanos** | Archit Sharma argumenta que RL depende de humanos para resetear el entorno, presenta un benchmark de aprendizaje sin resets y muestra que la autonomía también aporta robustez. |
| [56:47](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=3407s) | **Reward functions generalizables desde videos humanos** | Annie Chen presenta DVD, un discriminador que compara dos videos (humano y robot) para decidir si completan la misma tarea, usable como reward en entornos y tareas no vistos. |
| [1:02:34](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=3754s) | **RL como sequence modeling con Decision Transformer** | Igor Mordatch muestra cómo reemplazar algoritmos complejos de RL por un modelo tipo transformer causal que predice acciones condicionadas en returns, states y actions. |
| [1:08:17](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=4097s) | **Lifelong RL con reutilización de experiencias previas** | Annie Xie propone alternar pre-entrenamiento offline y mejora online entre tareas secuenciales, reponderando datos previos con un clasificador y usándolos para exploración. |
| [1:14:49](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=4489s) | **Resumen de la segunda parte del curso** | Se recapitulan las ideas de escalar recolección de datos sin resets, ampliar fuentes de datos, simplificar la formulación de RL y extenderlo a settings de vida continua. |
| [1:15:53](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=4553s) | **Desafíos abiertos de meta-learning y multitarea** | Se listan desafíos pendientes como generalización out-of-distribution, multimodalidad, selección de modelos, benchmarks realistas, teoría insuficiente y lifelong learning multi-paso. |
| [1:18:27](https://www.youtube.com/watch?v=9iyx-sk1Q28&t=4707s) | **Del especialista al generalista y cierre del curso** | Se resume el recorrido del curso hacia sistemas generalistas que aprenden muchas habilidades, se usan conocimientos previos y se adaptan a nuevos entornos, y se despide al grupo. |
