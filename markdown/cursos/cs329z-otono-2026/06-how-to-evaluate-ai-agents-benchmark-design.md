# How to Evaluate AI Agents: Benchmark Design

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 6 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=_iVIugwpiUI)

## Resumen

Clase de Stanford CS329Z sobre evaluación de agentes de IA y diseño de benchmarks. Recorre la historia de los benchmarks de lenguaje (exámenes, chat, seguridad), pasa por los benchmarks agénticos (web, coding, computer use, multiagente) descomponiéndolos en task formulation y evaluation protocol, y cierra con las características de un buen benchmark.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** benchmark, task formulation, evaluation protocol, benchmaxing, Elo y win rate, LLM-as-a-Judge, saturación, harness / scaffold, verificación binaria vs continua, contaminación, Pass@k, SWE-bench y Terminal-Bench

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_iVIugwpiUI) | **Introducción: qué es un benchmark** | Se presenta el giro del curso desde datos hacia evaluación y se plantea la pregunta de contra qué medimos que un sistema 'funciona'. |
| [02:43](https://www.youtube.com/watch?v=_iVIugwpiUI&t=163s) | **De next token prediction a tareas de lenguaje** | Se pasa del objetivo de pre-training a tareas tempranas de NLU (SQuAD, NER, spam) y a la unificación text-to-text de T5. |
| [08:34](https://www.youtube.com/watch?v=_iVIugwpiUI&t=514s) | **Benchmarks agregados: GLUE, MMLU y HELM** | Las tareas dispersas se juntan en suites grandes que sirven para probar modelos pre-entrenados. |
| [10:42](https://www.youtube.com/watch?v=_iVIugwpiUI&t=642s) | **Benchmarks tipo examen y su dificultad creciente** | MMLU, MMLU-Pro, GPQA y Humanity's Last Exam, el efecto de chain of thought y la necesidad de definir cómo correr el benchmark. |
| [17:03](https://www.youtube.com/watch?v=_iVIugwpiUI&t=1023s) | **Benchmarks de chat: Chatbot Arena y AlpacaEval** | Votación humana ciega, win rate y Elo como medida difícil de saturar, y uso de un LLM como juez automático. |
| [22:46](https://www.youtube.com/watch?v=_iVIugwpiUI&t=1366s) | **Benchmarks de seguridad y comportamiento** | Se mide si el modelo rechaza consultas dañinas, es decir comportamiento y no capacidad, con zonas grises sobre qué es seguro. |
| [25:25](https://www.youtube.com/watch?v=_iVIugwpiUI&t=1525s) | **Qué hacer si el modelo falla y por qué importan** | Respuesta a una pregunta sobre intervenir con datos, sistema o evaluación, y los roles de los benchmarks como terreno común, dirección y comunicación. |
| [29:30](https://www.youtube.com/watch?v=_iVIugwpiUI&t=1770s) | **Benchmaxing y reward hacking** | Riesgo de sobreoptimizar para un benchmark, con ejemplos como los try-except excesivos tras RL sobre SWE-bench. |
| [33:42](https://www.youtube.com/watch?v=_iVIugwpiUI&t=2022s) | **Benchmarks agénticos: definición y componentes** | Un benchmark agéntico exige múltiples turnos y herramientas; se divide en task formulation y evaluation protocol, con el ejemplo de SWE-bench como workflow y luego agente. |
| [39:28](https://www.youtube.com/watch?v=_iVIugwpiUI&t=2368s) | **Task formulation: problema, entorno y verificación** | Dimensiones de diseño: prompts prescriptivos vs abiertos, tipos de entorno y verificación binaria/continua, estática/relativa. |
| [45:52](https://www.youtube.com/watch?v=_iVIugwpiUI&t=2752s) | **Evaluation protocol: harness, intentos y presupuesto** | Qué debe mantenerse constante: scaffold, número de intentos, agregación, límites de tiempo/costo y configuración del modelo. |
| [51:41](https://www.youtube.com/watch?v=_iVIugwpiUI&t=3101s) | **Text games y primeros benchmarks web** | TextWorld, NetHack, ALFWorld y WebShop como entornos tempranos que simplificaban la entrada para los modelos. |
| [57:29](https://www.youtube.com/watch?v=_iVIugwpiUI&t=3449s) | **WebArena y tau-bench** | Entornos web más diversos y simulación de usuario, con verificación por el estado final de la base de datos. |
| [1:02:21](https://www.youtube.com/watch?v=_iVIugwpiUI&t=3741s) | **Terminal-Bench, OSWorld y CodeClash** | Generalización de SWE-bench a tareas de terminal, computer use completo y un benchmark competitivo con Elo. |
| [1:09:13](https://www.youtube.com/watch?v=_iVIugwpiUI&t=4153s) | **Benchmarks multiagente y de largo horizonte** | BrowseComp, VendingBench y benchmarks de investigación en IA como AIRS-bench, PaperBench y MLE-bench. |
| [1:10:49](https://www.youtube.com/watch?v=_iVIugwpiUI&t=4249s) | **Qué hace bueno a un benchmark** | Siete cualidades: desafiante, realista, discriminativo, fácil de correr y verificar, interpretable y durable, con ejemplos de contaminación y splits privados. |
