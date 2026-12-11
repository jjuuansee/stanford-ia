# Lecture 5 - LLM tuning

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 5 de 9 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=PmW_TMQ3l0I)

## Resumen

Clase 5 de CME295 sobre cómo alinear un LLM con preferencias humanas después del pre-training y el SFT. Se cubren la recolección de datos de preferencia, RLHF (reward model con Bradley-Terry y PPO), la alternativa best-of-N y DPO como método supervisado que evita el RL.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** preference tuning, pairwise preference data, RLHF, reward model, Bradley-Terry, PPO, KL divergence, reward hacking, advantage / value function, best-of-N, DPO, on-policy vs off-policy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PmW_TMQ3l0I) | **Logística y recap de pre-training y SFT** | Aviso sobre el examen midterm y repaso de los dos primeros pasos de entrenamiento: pre-training y supervised fine-tuning con LoRA. |
| [04:56](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=296s) | **Por qué hace falta preference tuning** | Se introduce el tercer paso con un ejemplo del teddy bear y se explica por qué no alcanza con SFT: es más fácil comparar que escribir, hay sesgo en la distribución de prompts y SFT no da señal negativa. |
| [11:23](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=683s) | **Recolección de datos de preferencia** | Se comparan los formatos pointwise, pairwise y listwise, y cómo generar pares con temperatura positiva, LLM as a judge, métricas o reescritura de respuestas malas. |
| [17:53](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=1073s) | **Conceptos básicos de RL aplicados a LLMs** | Se mapean agente, estado, acción, policy y reward al mundo de los LLMs, y se resuelven dudas sobre el costo y la señal esparsa del reward. |
| [26:03](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=1563s) | **RLHF: visión general y reward model** | RLHF tiene dos etapas; se arma el reward model con la formulación de Bradley-Terry y se deriva la loss pairwise como negative log likelihood con sigmoide. |
| [39:16](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=2356s) | **Arquitectura, dimensiones y dudas del reward model** | El reward model es pointwise aunque se entrene por pares; se discuten arquitecturas, RewardBench, dimensiones de preferencia, guidelines y normalización de scores. |
| [46:11](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=2771s) | **Alinear el LLM y reward hacking** | Se usa el reward model congelado para tunear el LLM, y se explica por qué no alejarse de la base: olvido catastrófico, reward hacking e inestabilidad. |
| [54:09](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=3249s) | **PPO, KL divergence y advantage** | Se presenta PPO, la KL divergence como medida entre distribuciones y la ventaja estimada con una value function entrenada junto con la policy. |
| [1:03:58](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=3838s) | **Variantes PPO-Clip y KL penalty** | Se explica el clipping del ratio entre policy actual y anterior según el signo del advantage, y la variante con penalización KL contra el modelo de referencia. |
| [1:14:09](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=4449s) | **Desafíos del RL y on-policy training** | PPO exige cuatro modelos y muchos hiperparámetros; se mencionan GRPO, inestabilidad, exploración y la diferencia entre entrenamiento on-policy y off-policy. |
| [1:23:03](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=4983s) | **Best-of-N como alternativa sin RL** | Se generan N completions, se puntúan con el reward model y se devuelve la mejor, a costa de más costo y latencia en inferencia. |
| [1:30:09](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=5409s) | **DPO: motivación y derivación** | Se parte de las quejas sobre RL y se deriva la loss de DPO desde el objetivo de PPO, la política óptima y Bradley-Terry, eliminando el reward explícito. |
| [1:39:14](https://www.youtube.com/watch?v=PmW_TMQ3l0I&t=5954s) | **DPO vs RLHF y ejemplo final** | Se comparan ambos métodos (dos modelos vs cuatro, pero PPO rinde mejor), se retoma el ejemplo del teddy bear en la lavadora y se discute qué método usar en la práctica. |
