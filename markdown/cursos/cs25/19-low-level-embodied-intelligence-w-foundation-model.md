# Low-level Embodied Intelligence w/ Foundation Models

**CS25 — Transformers United** · Clase 19 de 50 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=fz8wf9hN20c)

## Resumen

Fei Xia, investigador de Google DeepMind, explica por qué los robots todavía no pueden hacer tareas físicas complejas y cómo los foundation models pueden acelerar el desarrollo de lo que llama inteligencia embodied de bajo nivel. Presenta PaLM-E, RT-2 y un enfoque basado en reward functions como interfaz entre el lenguaje y el control motor, y cierra con preguntas sobre representación de acciones, escalado y seguridad.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** embodied intelligence, world model, foundation models para robótica, Moravec's paradox, SayCan y RT-1, PaLM-E, RT-2 y tokenización de acciones, co-fine-tuning, positive transfer, reward functions como interfaz, chain-of-thought, pattern machines (in-context learning)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fz8wf9hN20c) | **Motivación de la inteligencia embodied y errores de robots** | Se plantea por qué un robot doméstico es difícil, con ejemplos de errores físicos y la falta de un world model en los modelos de lenguaje. |
| [04:28](https://www.youtube.com/watch?v=fz8wf9hN20c&t=268s) | **Simuladores interactivos Gibson e iGibson** | Se explica cómo crear entornos simulados con objetos interactuables para que un agente aprenda habilidades, y el costo de muestras del RL model-free. |
| [11:23](https://www.youtube.com/watch?v=fz8wf9hN20c&t=683s) | **SayCan, RT-1 y la receta de datos y transformers** | Se presentan los primeros planificadores con LLM (SayCan), el transformer RT-1 entrenado con demostraciones humanas y la evolución de la receta del equipo. |
| [15:37](https://www.youtube.com/watch?v=fz8wf9hN20c&t=937s) | **Paradoja de Moravec y sesgo de datos de lenguaje** | Se explica por qué razonar es fácil para las máquinas pero el control sensoriomotor es difícil, y por qué faltan datos de control de bajo nivel en los corpus de texto. |
| [21:28](https://www.youtube.com/watch?v=fz8wf9hN20c&t=1288s) | **Agenda, consolidación de modelos y joint scaling** | Se presenta el plan de la charla y se define la consolidación de modelos y el joint scaling con positive transfer, con respuestas a preguntas sobre fine-tuning. |
| [25:39](https://www.youtube.com/watch?v=fz8wf9hN20c&t=1539s) | **PaLM-E: arquitectura multimodal embodied** | Se describe cómo PaLM-E mapea tokens visuales y de sensores al espacio de embeddings del lenguaje para razonar con entradas multimodales. |
| [32:26](https://www.youtube.com/watch?v=fz8wf9hN20c&t=1946s) | **Positive transfer y planning con PaLM-E** | Se muestran capacidades emergentes de razonamiento, chistes y cálculo, el beneficio de mezclar datos de robots con visión-lenguaje, y cómo se generan los datos de planning. |
| [38:07](https://www.youtube.com/watch?v=fz8wf9hN20c&t=2287s) | **RT-2: modelo visión-lenguaje-acción** | Se presenta RT-2 como un modelo que transfiere el conocimiento web al control robótico, con demos de objetos nuevos y evaluaciones con juguetes de tienda de un dólar. |
| [40:17](https://www.youtube.com/watch?v=fz8wf9hN20c&t=2417s) | **Arquitectura de RT-1 y tokenización de acciones** | Se explica la arquitectura de RT-1 con FiLM EfficientNet, TokenLearner y transformer, y cómo las acciones se discretizan en 256 bins para usarlas como texto. |
| [48:51](https://www.youtube.com/watch?v=fz8wf9hN20c&t=2931s) | **Generalización emergente y entrenamiento de RT-2** | Se explican el fine-tuning conjunto de datos de internet y de robots, la inferencia con decodificación restringida y las frecuencias de control alcanzadas. |
| [51:07](https://www.youtube.com/watch?v=fz8wf9hN20c&t=3067s) | **Co-fine-tuning, cross-embodiment y chain-of-thought** | Se muestra que el co-fine-tuning con VQA supera al entrenamiento solo con robots, y que el chain-of-thought con planes intermedios mejora el razonamiento del robot. |
| [54:45](https://www.youtube.com/watch?v=fz8wf9hN20c&t=3285s) | **Resumen parcial y Open X-Embodiment (RTX)** | Se resumen los avances de RT-2 y se presenta Open X-Embodiment, un dataset con 22 embodiments que muestra positive transfer entre laboratorios. |
| [57:54](https://www.youtube.com/watch?v=fz8wf9hN20c&t=3474s) | **Reward functions como interfaz entre LLM y control** | Se propone usar reward functions generadas por el LLM, en dos etapas de motion description y código, optimizadas con MuJoCo MPC, con ejemplos de stand up y moonwalk. |
| [1:03:45](https://www.youtube.com/watch?v=fz8wf9hN20c&t=3825s) | **Alucinaciones, encadenado de tareas y transferencia real** | Se responde cómo controlar la alucinación del código de reward con mensajes de error y reglas, y se muestra la transferencia al robot real con estabilización del movimiento. |
| [1:06:20](https://www.youtube.com/watch?v=fz8wf9hN20c&t=3980s) | **LLMs como general pattern machines** | Se muestra que un LLM puede razonar sobre secuencias de estado, acción y recompensa en contexto, lo que permite un aprendizaje tipo clicker training sin algoritmos de RL dedicados. |
| [1:10:00](https://www.youtube.com/watch?v=fz8wf9hN20c&t=4200s) | **Conclusiones sobre escalado y nuevas interfaces** | Se resumen las ideas clave: hacer más con pocos datos de robots, transferencia positiva y la necesidad de nuevas interfaces de bajo nivel para los LLM. |
| [1:11:08](https://www.youtube.com/watch?v=fz8wf9hN20c&t=4268s) | **Preguntas sobre representación de acciones, datos y seguridad** | Se discuten tokens numéricos frente a una capa lineal, la escasez de datos como cuello de botella y las medidas de seguridad en hardware y software para los robots. |
