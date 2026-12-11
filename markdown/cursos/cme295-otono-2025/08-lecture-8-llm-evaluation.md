# Lecture 8 - LLM Evaluation

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 8 de 9 · 1 h 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=8fNP4N46RRo)

## Resumen

Clase de Stanford CME295 sobre evaluación de LLMs. Recorre la evaluación humana y su acuerdo entre evaluadores, métricas basadas en reglas (METEOR, BLEU, ROUGE), LLM-as-a-Judge con sus sesgos y buenas prácticas, la evaluación de factualidad y de agentes con tool calling, y finalmente los benchmarks más usados (MMLU, AIME, PIQA, SWE-bench, HarmBench, tau-bench).

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** LLM-as-a-Judge, inter-rater agreement, Cohen's kappa, METEOR / BLEU / ROUGE, position bias, verbosity bias, self-enhancement bias, structured output, factualidad por hechos, fallas en tool calling, MMLU / SWE-bench / tau-bench, pass hat k, data contamination

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8fNP4N46RRo) | **Repaso de RAG, tool calling y agentes** | Se recapitula la clase anterior (retrieval en dos pasos, tool calling, ReAct) y se plantea el foco de hoy: evaluar la calidad de la salida del LLM. |
| [04:51](https://www.youtube.com/watch?v=8fNP4N46RRo&t=291s) | **Qué significa evaluar y límites de humanos** | Se define evaluación como calidad de salida y se discute que pedir a humanos que califiquen cada respuesta es costoso y subjetivo. |
| [08:31](https://www.youtube.com/watch?v=8fNP4N46RRo&t=511s) | **Acuerdo entre evaluadores y Cohen's kappa** | Se muestra que la tasa de acuerdo cruda es engañosa por el azar y se introducen Cohen's kappa, Fleiss's kappa y Krippendorff's alpha. |
| [18:42](https://www.youtube.com/watch?v=8fNP4N46RRo&t=1122s) | **Métricas basadas en reglas: METEOR, BLEU, ROUGE** | Se comparan salidas con referencias fijas mediante n-gramas y penalizaciones, con la limitación de no tolerar variaciones de estilo. |
| [27:48](https://www.youtube.com/watch?v=8fNP4N46RRo&t=1668s) | **LLM-as-a-Judge: idea y formato de prompt** | Se presenta usar un LLM como evaluador que devuelve rationale y score, con el rationale antes del score a modo de chain of thought. |
| [32:28](https://www.youtube.com/watch?v=8fNP4N46RRo&t=1948s) | **Structured output y tipos de judge** | Se usa constrained decoding para garantizar un formato parseable y se distinguen los judges de salida única y los pairwise. |
| [38:15](https://www.youtube.com/watch?v=8fNP4N46RRo&t=2295s) | **Sesgos del judge: posición, verbosidad, autopreferencia** | Se describen los tres sesgos principales y sus remedios: intercambiar el orden, guías explícitas y usar otro modelo, idealmente más grande. |
| [47:01](https://www.youtube.com/watch?v=8fNP4N46RRo&t=2821s) | **Buenas prácticas con LLM-as-a-Judge** | Se recomiendan guías claras, escala binaria, rationale primero, calibrar contra humanos y baja temperatura para reproducibilidad. |
| [52:52](https://www.youtube.com/watch?v=8fNP4N46RRo&t=3172s) | **Dimensiones de evaluación y factualidad** | Se separan desempeño de tarea y formato, y se explica medir factualidad descomponiendo el texto en hechos verificados con RAG y ponderados. |
| [1:00:15](https://www.youtube.com/watch?v=8fNP4N46RRo&t=3615s) | **Evaluación de agentes: fallas en tool prediction** | Se analizan fallas al predecir la herramienta: no usarla, errores del tool router, alucinar funciones, confundir herramientas y argumentos incorrectos. |
| [1:14:12](https://www.youtube.com/watch?v=8fNP4N46RRo&t=4452s) | **Fallas en la ejecución y síntesis de la respuesta** | Se cubren errores del backend de la herramienta, salidas vacías y problemas del modelo al sintetizar resultados, con la recomendación de categorizar errores. |
| [1:23:11](https://www.youtube.com/watch?v=8fNP4N46RRo&t=4991s) | **Benchmarks de conocimiento y razonamiento** | Se presentan MMLU para conocimiento, AIME para matemática y PIQA para sentido común físico, todos con respuestas fáciles de verificar. |
| [1:32:12](https://www.youtube.com/watch?v=8fNP4N46RRo&t=5532s) | **Benchmarks de código y seguridad** | Se explican SWE-bench basado en tests de pull requests y HarmBench para comportamientos dañinos evaluados con un clasificador. |
| [1:40:58](https://www.youtube.com/watch?v=8fNP4N46RRo&t=6058s) | **tau-bench y la métrica pass hat k** | Se describe un benchmark de agentes con usuario simulado por un LLM y la métrica pass hat k, que mide consistencia en k intentos. |
| [1:45:08](https://www.youtube.com/watch?v=8fNP4N46RRo&t=6308s) | **Benchmarks en la práctica y contaminación** | Se ven los benchmarks en un reporte real, la frontera de Pareto, la contaminación de datos y la ley de Goodhart. |
