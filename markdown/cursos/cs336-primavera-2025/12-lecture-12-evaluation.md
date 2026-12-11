# Lecture 12: Evaluation

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 12 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=x-R5l2HsXqM)

## Resumen

Clase de Stanford CS336 sobre cómo evaluar modelos de lenguaje: qué preguntas hay que hacerse antes de evaluar, y un recorrido por perplexity, benchmarks de conocimiento (MMLU, GPQA, HLE), instruction following (Chatbot Arena, IFEval, AlpacaEval), agentes, razonamiento puro (ARC-AGI) y seguridad. Cierra con realismo de los benchmarks, contaminación train-test, calidad de datos y la diferencia entre evaluar métodos y sistemas.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** benchmarks, perplexity, MMLU, GPQA, Humanity's Last Exam, Chatbot Arena, LLM-as-a-judge, train-test contamination, agentes (SWEBench, CyBench), ARC-AGI, jailbreaking, capabilities vs propensity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=x-R5l2HsXqM) | **La crisis de evaluación y los números** | Se muestran benchmark scores, leaderboards, Pareto frontiers de costo, Open Router y Chatbot Arena, y se plantea que hay una crisis de evaluación por saturación y gaming. |
| [04:53](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=293s) | **Por qué evaluamos: no hay una evaluación única** | La evaluación depende de la pregunta (comprador, investigador, policymaker, desarrollador) y condiciona cómo se construyen los modelos. |
| [08:03](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=483s) | **Marco: inputs, llamada al modelo, outputs e interpretación** | Se desglosan las decisiones de qué prompts usar, cómo llamar al modelo, qué se evalúa (modelo, sistema o método), cómo medir outputs y cómo interpretar los resultados. |
| [14:29](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=869s) | **Perplexity como evaluación de language models** | Historia de la evaluación por perplexity (Penn Treebank, GPT-2 fuera de distribución), su utilidad para scaling laws, el problema de confiar en probabilidades válidas y el argumento de los perplexity maximalists. |
| [30:04](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=1804s) | **Tareas tipo cloze: LAMBADA y HellaSwag** | Benchmarks que en el fondo miden likelihood, ya saturados, y el riesgo de solapamiento con datos de entrenamiento como WikiHow. |
| [32:09](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=1929s) | **MMLU y su evolución a MMLU-Pro** | Se explica MMLU, el few-shot prompting, su inspección en HELM y cómo MMLU-Pro sube la dificultad con 10 opciones y chain of thought. |
| [42:18](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=2538s) | **GPQA y Humanity's Last Exam** | Benchmarks de preguntas de nivel experto, su proceso de curado, el progreso rápido de los modelos y los sesgos al solicitar preguntas. |
| [52:16](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=3136s) | **Instruction following: Chatbot Arena, IFEval, AlpacaEval, WildBench** | Cómo evaluar respuestas abiertas con preferencias humanas, restricciones verificables y LLM como juez, con sus sesgos y el escándalo de Leaderboard Illusion. |
| [1:00:07](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=3607s) | **Benchmarks de agentes** | SWEBench, CyBench y MLEBench evalúan agentes con tool use e iteración, con accuracies todavía bajas. |
| [1:03:46](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=3826s) | **ARC-AGI: razonamiento puro sin conocimiento** | Un benchmark que aísla el razonamiento de los hechos memorizados, donde O3 progresa pero con alto costo de cómputo. |
| [1:05:58](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=3958s) | **Benchmarks de seguridad y jailbreaking** | HarmBench, AIR-Bench, ataques de jailbreak que transfieren entre modelos y el problema de que rechazar todo no es útil. |
| [1:10:44](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=4244s) | **Pre-deployment testing, capabilities vs propensity** | Safety Institutes con acceso previo a modelos, el contexto cultural de la seguridad y la diferencia entre capacidad y propensión, incluyendo uso dual. |
| [1:13:53](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=4433s) | **Realismo: benchmarks vs uso real** | Distinción entre prompts que preguntan y que examinan, análisis de uso real en Claude y MedHELM con tareas clínicas, con la tensión entre realismo y privacidad. |
| [1:17:07](https://www.youtube.com/watch?v=x-R5l2HsXqM&t=4627s) | **Validez: contaminación, calidad y qué se evalúa** | Dificultad de detectar train-test overlap, errores de label en benchmarks y el pasaje de evaluar métodos a evaluar sistemas completos. |
