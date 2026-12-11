# Lecture 12: Evaluation

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 12 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=JpAxdTWQJxM)

## Resumen

Clase de CS336 sobre evaluación de modelos de lenguaje. Recorre distintos tipos de benchmarks (perplexity, exámenes, chat, agentes, razonamiento puro y seguridad) y discute su validez: realismo, contaminación train-test y calidad de los datasets. Cierra con que no existe una única evaluación y hay que elegir según el objetivo.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** perplexity, MMLU, GPQA, Humanity's Last Exam, Elo y Chatbot Arena, LLM as a judge, agent scaffold, SWE-bench, ARC-AGI, jailbreaking, contaminación train-test, validez ecológica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JpAxdTWQJxM) | **Introducción: qué es evaluar un modelo** | Se plantea que la evaluación define hacia dónde se desarrolla la IA y que el desafío es convertir constructos abstractos en métricas concretas. |
| [02:42](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=162s) | **¿Qué significa que un modelo sea bueno?** | Se contrastan distintas visiones: benchmarks agregados, costo, preferencia humana (Arena) y uso real (OpenRouter). |
| [05:16](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=316s) | **Perplexity como métrica de evaluación** | Se explica la evaluación por perplexity, desde los datasets in-distribution clásicos hasta la evaluación zero-shot de GPT-2. |
| [09:34](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=574s) | **Perplexity is all you need y sus límites** | Se presenta el argumento de que bajar la perplexity lleva a modelar la distribución verdadera, y se discute perplexity condicional y benchmarks como LAMBADA y HellaSwag. |
| [15:25](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=925s) | **Perplexity en leaderboards y resumen** | Se señalan los problemas de confianza al armar un leaderboard de perplexity y su utilidad en scaling laws. |
| [18:10](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=1090s) | **Benchmarks tipo examen: MMLU y MMLU-Pro** | Se presentan MMLU y su versión más difícil, y cómo se saturan con el tiempo. |
| [23:04](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=1384s) | **GPQA y Humanity's Last Exam** | Se describen benchmarks de nivel experto, su proceso de construcción, la contaminación y las limitaciones del formato examen. |
| [31:43](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=1903s) | **Chat benchmarks: Chatbot Arena y Elo** | Se explica cómo evaluar respuestas abiertas con comparaciones por pares, rankings Elo y sus sesgos. |
| [38:10](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=2290s) | **LLM as a judge: AlpacaEval y WildBench** | Se discuten jueces automáticos, sesgo por longitud, cómo validar una métrica y el uso de checklists. |
| [45:11](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=2711s) | **Benchmarks de agentes y scaffolds** | Se revisan SWE-bench, Terminal-Bench, CyBench y MLE-bench, y la importancia del scaffold (planificación, delegación, memoria). |
| [53:56](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=3236s) | **Razonamiento puro: ARC-AGI** | Se explica el intento de aislar la inteligencia fluida del conocimiento y cómo los modelos de razonamiento resolvieron ARC-AGI-1 y 2. |
| [1:00:15](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=3615s) | **Benchmarks de seguridad y jailbreaking** | Se presentan HarmBench, AIR-Bench y ataques GCG, y lo difícil de definir seguridad por su carácter contextual. |
| [1:05:09](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=3909s) | **Realismo: GDPval y tareas clínicas** | Se discuten benchmarks con validez ecológica basados en tareas profesionales reales y el análisis de uso real con privacidad. |
| [1:08:51](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=4131s) | **Contaminación y calidad de datasets** | Se tratan formas de abordar el train-test overlap (detección, reporte, evals frescas y privadas) y los errores en benchmarks. |
| [1:15:47](https://www.youtube.com/watch?v=JpAxdTWQJxM&t=4547s) | **El propósito de la evaluación y cierre** | Se concluye que no hay una evaluación única y que hay que elegir según el objetivo y los trade-offs entre dificultad, realismo y validez. |
