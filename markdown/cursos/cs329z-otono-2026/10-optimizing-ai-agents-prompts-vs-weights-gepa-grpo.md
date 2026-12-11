# Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO)

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 10 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=e_m99aR7_3Q)

## Resumen

Clase de Stanford CS329Z sobre cómo optimizar agentes de IA, tanto por el lado del contexto (prompts, fewshot, reflexión) como de los pesos (SFT, RL y distillation). Recorre algoritmos como bootstrap fewshot, OPRO, MIPROv2, TextGrad, GEPA, PPO, GRPO y on-policy distillation, además de optimización con agentes y una guía sobre cuándo usar cada estrategia.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** context optimization, fewshot optimization, bootstrap random search, OPRO, MIPROv2, GEPA (Pareto frontier), SFT para agentes, PPO vs GRPO, on-policy distillation, Darwin Gödel Machine, auto research, last mile adaptation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=e_m99aR7_3Q) | **Anuncios y encuesta sobre prompts** | Se anuncia la clase invitada sobre Terminal-Bench y una encuesta muestra que no se puede saber a priori qué prompt funciona mejor. |
| [03:15](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=195s) | **Objetivos y panorama de la clase** | Se presentan los objetivos de aprendizaje y el esquema: context optimization, weight optimization, agentes y cuándo usar cada estrategia. |
| [04:21](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=261s) | **Condiciones para optimizar un sistema** | Se necesitan datos, sistema y métrica; la optimización sirve para la adaptación de última milla, la confiabilidad, el costo y la adaptabilidad a nuevos modelos. |
| [10:36](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=636s) | **Fewshot optimization y orden de ejemplos** | Se explica el fewshot prompting y el paper de prompts fantásticamente ordenados, que usa entropía global y local sobre un probing set. |
| [16:55](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1015s) | **Bootstrap de razonamiento: STaR y DSPy** | Se generan trazas de razonamiento por rejection sampling y se buscan combinaciones de fewshot examples con bootstrap random search. |
| [21:39](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1299s) | **Reflective optimization: OPRO** | Un LLM ve prompts previos con sus puntajes y propone nuevos, lo que dio el famoso prompt 'take a deep breath'. |
| [27:57](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=1677s) | **MIPROv2: instrucciones, demos y búsqueda bayesiana** | Se bootstrapean demos, se proponen instrucciones con grounding del programa y los datos, y se optimiza la combinación con un modelo surrogate bayesiano. |
| [38:01](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2281s) | **TextGrad: feedback como gradiente** | Se propaga feedback textual del LLM hacia atrás por la cadena de llamadas, imitando backpropagation sin derivadas reales. |
| [40:33](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=2433s) | **GEPA: evolución de prompts con frontera de Pareto** | Se mantiene un pool de candidatos en la frontera de Pareto y se generan nuevos por mutación reflexiva o merge, con ejemplo en Papillon y resultados. |
| [51:36](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3096s) | **Weight optimization: SFT para agentes** | Se repasa la cross entropy y se muestra cómo hacer fine-tuning con trayectorias de un teacher, con OpenThoughts-Agent y FireAct. |
| [58:18](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=3498s) | **Reinforcement learning: PPO y GRPO** | Se comparan PPO, con value model y GAE, con GRPO, que usa advantage por z-score dentro de un grupo, y se muestra su aplicación en DeepSeek-R1. |
| [1:09:49](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4189s) | **On-policy distillation** | El student muestrea sus propias trayectorias y recibe reward denso por token según las log probs del teacher, con resultados en Qwen3. |
| [1:15:32](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4532s) | **Optimización con agentes: Darwin Gödel y auto research** | Los agentes modifican su propio harness (Darwin Gödel Machine, meta-harness) o iteran experimentos en un repo (auto research). |
| [1:18:40](https://www.youtube.com/watch?v=e_m99aR7_3Q&t=4720s) | **Qué estrategia usar en la práctica** | Se comparan optimización de contexto y de pesos (BetterTogether, GEPA vs GRPO) y se dan criterios para elegir según el caso. |
