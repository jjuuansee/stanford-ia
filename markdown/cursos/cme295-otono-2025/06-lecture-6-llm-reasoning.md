# Lecture 6 - LLM Reasoning

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 6 de 9 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=k5Fh-UgTuCo)

## Resumen

Clase de Stanford CME295 sobre cómo se construyen los modelos de razonamiento (reasoning models). Se repasa RLHF/PPO, se define razonamiento y chain of thought, se explican benchmarks y la métrica pass@k, y se presenta el entrenamiento con RL con recompensas verificables usando GRPO y sus variantes (DAPO, Dr. GRPO). Cierra con el pipeline de DeepSeek R1-Zero y R1 y la distillation a modelos más chicos.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Reasoning models, Chain of thought, Reasoning tokens y compute budget, pass@k, Recompensas verificables, GRPO, PPO vs GRPO (value function), Sesgo de longitud en GRPO (DAPO, Dr. GRPO), DeepSeek R1-Zero y R1, Rejection sampling, Distillation de modelos de razonamiento, Budget forcing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k5Fh-UgTuCo) | **Repaso: pre-training, SFT y RLHF** | Se recuerdan los tres pasos de entrenamiento, el setup de RL aplicado a LLMs y las variantes PPO-Clip y PPO-KL penalty. |
| [08:33](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=513s) | **Limitaciones de los LLMs vainilla** | Se señalan debilidades como razonamiento limitado, conocimiento estático, falta de acción y dificultad de evaluación, y se plantean los objetivos de la clase. |
| [13:20](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=800s) | **Qué es razonar y chain of thought** | Se define razonamiento como resolver problemas en múltiples pasos y se explica por qué generar una cadena de pensamiento ayuda al modelo. |
| [22:24](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=1344s) | **Línea de tiempo y costo de los reasoning models** | Desde o1-preview hasta DeepSeek R1, cómo se reconoce un modelo que piensa en las UIs y por qué se cobran los reasoning tokens. |
| [28:16](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=1696s) | **Benchmarks de código y matemática** | Se presentan HumanEval, Codeforces, SWE-bench, AIME y GSM8K y cómo se verifica automáticamente la respuesta. |
| [32:00](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=1920s) | **Métrica pass@k y su derivación** | Se deriva el estimador insesgado de pass@k mediante muestreo sin reemplazo y se explica el caso pass@1. |
| [45:28](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=2728s) | **Temperatura y otras métricas** | Se discute cómo la temperatura afecta la diversidad y el pass@k, y se mencionan consensus@k, accuracy y exact match. |
| [48:39](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=2919s) | **Entrenar razonamiento con RL y recompensas verificables** | Se argumenta por qué SFT no alcanza sin cadenas de razonamiento y cómo usar RL con recompensas de formato y corrección. |
| [54:06](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=3246s) | **Controlar el tiempo de pensamiento** | Dynamic budget, budget forcing (paper S1), conciencia de context window y pensamiento en espacio continuo. |
| [58:19](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=3499s) | **GRPO frente a PPO** | GRPO calcula la ventaja comparando recompensas dentro de un grupo de completions, sin entrenar una value function. |
| [1:10:17](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=4217s) | **Comparación de las funciones de pérdida** | Se contrastan los modelos entrenados, el clipping, el término KL y el cálculo de ventajas en GRPO y PPO. |
| [1:16:20](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=4580s) | **Crecimiento de longitud y mejoras a GRPO** | La normalización por longitud incentiva respuestas malas largas; DAPO y Dr. GRPO la corrigen, y se mencionan ajustes al desvío estándar y epsilons asimétricos. |
| [1:29:18](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=5358s) | **DeepSeek R1-Zero: solo RL** | Se parte de un modelo base sin SFT, con recompensas verificables y de formato, y se observan problemas de legibilidad y mezcla de idiomas. |
| [1:35:43](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=5743s) | **Pipeline completo de DeepSeek R1** | Cold start SFT, RL con recompensa de consistencia de idioma, rejection sampling, SFT mixto y RL final con helpfulness y harmlessness, más resultados. |
| [1:43:36](https://www.youtube.com/watch?v=k5Fh-UgTuCo&t=6216s) | **Distillation a modelos más chicos** | Se distillan las trazas de razonamiento generadas por R1 a modelos pequeños mediante SFT, que resulta más eficiente que aplicar RL directamente. |
