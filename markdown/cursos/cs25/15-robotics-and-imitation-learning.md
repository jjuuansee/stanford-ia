# Robotics and Imitation Learning

**CS25 — Transformers United** · Clase 15 de 50 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=ct4tdyyNDY4)

## Resumen

Ted Xiao, investigador de Google Brain, explica por qué cree que la robótica está entrando en una etapa de foundation models y cómo se llegó a su enfoque actual, basado en imitation learning multitarea sobre datos offline. Repasa la evolución del equipo y presenta los trabajos RT-1, SayCan, Inner Monologue y DIAL, que usan transformers y modelos de lenguaje para robots.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** Foundation models, Emergencia de capacidades, Leyes de escalado, Bitter lesson 2.0, Datos offline en robótica, Imitation learning multitarea, RT-1, TokenLearner, Acciones discretizadas, SayCan y funciones de affordance, Inner Monologue, DIAL: relabeling con VLM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ct4tdyyNDY4) | **Presentación del speaker y del equipo** | Ted Xiao presenta su trayectoria en Google Brain, aclara que sus opiniones son propias y anticipa la estructura de la charla. |
| [01:06](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=66s) | **Por qué un foundation model para robótica** | Explica el concepto de modelos a escala de internet, la emergencia de capacidades al escalar y por qué la robótica del mundo real podría depender de ese fenómeno. |
| [07:20](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=440s) | **Ingredientes: arquitecturas, escalado y datos offline** | Presenta tres ingredientes tomados de otros dominios: arquitecturas de alta capacidad como attention, las leyes de escalado tipo Chinchilla y el paso de RL online a aprendizaje offline. |
| [10:56](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=656s) | **Historia del equipo: arm farm y micro-kitchen** | Recorre los proyectos del equipo desde la arm farm de 2016 con RL on-policy hasta los experimentos multitarea en la micro-kitchen con bins que se reseteaban solos. |
| [15:05](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=905s) | **Decisión por imitation learning multitarea** | Describe los dos límites de los métodos anteriores, con planteos cerca del 50-70 % y requisitos de datos muy específicos, y por qué el equipo eligió imitation learning multitarea con más de 90 % de éxito. |
| [18:17](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1097s) | **Bitter lesson 2.0 y el lenguaje como pegamento** | Introduce la bitter lesson 2.0 de Karol Hausman, propone el lenguaje como representación universal entre modelos y discute con el público cómo elegir métodos que escalen. |
| [23:31](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1411s) | **RT-1: requisitos de diseño del modelo** | Enumera los requisitos que debe cumplir un modelo para robots reales: robustez, generalización, inferencia rápida, reactividad y comprensión de lenguaje multimodal. |
| [26:35](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1595s) | **Arquitectura de RT-1 y tokenización de acciones** | Detalla el pipeline con EfficientNet, TokenLearner que reduce 81 parches a 8, un transformer decoder de 35M de parámetros y acciones discretizadas en 256 bins. |
| [31:21](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1881s) | **Generalización y co-entrenamiento con datos heterogéneos** | Muestra evaluaciones de robustez frente a GATO y BC-zero y cómo RT-1 aprende a la vez de datos de teleoperación, simulación y un robot KUKA con acciones distintas. |
| [38:44](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2324s) | **Ablaciones: diversidad de tareas frente a cantidad de datos** | Muestra que reducir el número de tareas degrada más el rendimiento que reducir demostraciones por tarea, y revisa las ablaciones de arquitectura y de historia de acciones. |
| [44:04](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2644s) | **SayCan: LLM con funciones de affordance** | Explica cómo combinar la probabilidad de un LLM con la función de valor del robot para elegir pasos factibles, y cómo al cambiar FLAN por PaLM el planificador mejoró sin tocar el sistema. |
| [49:22](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2962s) | **Inner Monologue: feedback del entorno para replanificar** | Describe cómo incorporar descripciones de escena pasivas y activas, y un detector de éxito que permite al LLM recuperarse de fallas y reaccionar a cambios humanos. |
| [54:32](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3272s) | **DIAL: relabeling con VLM y ruido en etiquetas** | Presenta DIAL, que usa un VLM entrenado con 3 % de datos etiquetados para reetiquetar 130.000 demos con descripciones semánticas más ricas, y concluye que cierto ruido en las etiquetas es tolerable. |
| [1:04:24](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3864s) | **Cierre: recap de trabajos y dirección futura** | Resume el recorrido de RT-1, SayCan, Inner Monologue y DIAL, menciona trabajos sobre generación de código y NLMap, y plantea preguntas abiertas sobre escalado y datos embodied. |
| [1:08:01](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4081s) | **Preguntas sobre escala y generalización combinatoria** | Se discuten cuántos datos hacen falta para generalizar combinando conceptos, por qué el número de tareas limita a SayCan y cómo tratar instrucciones con velocidad o razonamiento numérico. |
| [1:12:19](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4339s) | **Preguntas finales: RL, texto y contexto limitado** | Se analiza combinar RL o RLHF con RT-1, si el texto puede transferir razonamiento a la acción y por qué seis imágenes de historia no alcanzan para tareas de largo horizonte. |
