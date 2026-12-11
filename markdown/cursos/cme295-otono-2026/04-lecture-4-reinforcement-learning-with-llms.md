# Lecture 4 - Reinforcement Learning with LLMs

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 4 de 8 · 1 h 43 min · [Ver en YouTube](https://www.youtube.com/watch?v=3Vaj0Oka_t4)

## Resumen

Clase sobre métodos de aprendizaje por refuerzo para post-entrenar LLMs. Se deriva el policy gradient, se explican los problemas de varianza, credit assignment y deriva de la política, y se comparan PPO y GRPO. Al final se presenta la on-policy distillation con reverse KL como alternativa con señal densa a nivel token.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** policy gradient, reward model, RLVR, importance sampling ratio, advantage, value function, PPO clipping, KL divergence, GRPO, reward hacking, on-policy distillation, reverse KL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3Vaj0Oka_t4) | **Introducción y repaso de las etapas de entrenamiento** | Se presenta la clase, se aclara el nivel de matemática y se recapitulan pretraining, SFT y preference tuning/reasoning. |
| [06:35](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=395s) | **Repaso de RL y su mapeo a LLMs** | Agente, estado, acción, policy y reward aplicados a LLMs, con rewards de RLHF (Bradley-Terry) y RLVR para verificables. |
| [14:08](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=848s) | **Gradiente del objetivo y policy gradient** | Se deriva en pizarra el gradiente de la recompensa esperada con el log-trick y se actualiza por gradient ascent. |
| [25:22](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=1522s) | **Importance sampling para reutilizar completions** | Se reescribe el objetivo con un ratio entre política actual y fija para evitar regenerar respuestas en cada update. |
| [32:54](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=1974s) | **Tres desafíos del enfoque vanilla** | Gradientes ruidosos sin baseline, falta de credit assignment por token y riesgo de desviarse de la política o hacer reward hacking. |
| [40:24](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=2424s) | **PPO: advantage y value function** | Se introduce la value function a nivel token para calcular advantages como baseline y se menciona GAE. |
| [51:04](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=3064s) | **PPO: ratio y clipping** | El objetivo usa el ratio con la política vieja y el clipping elimina el incentivo a alejarse demasiado. |
| [57:26](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=3446s) | **KL divergence, política de referencia y beta de DPO** | Se define KL, se distingue pi old de pi ref y se conecta el beta con el de la loss de DPO. |
| [1:05:33](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=3933s) | **Recap de PPO y avisos de notación** | Se resumen los mecanismos de PPO y su costo de entrenar el value model. |
| [1:07:42](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=4062s) | **GRPO: advantages relativos al grupo** | Se muestrean varios outputs por prompt y se normaliza el reward con media y desvío del grupo, sin value function. |
| [1:13:02](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=4382s) | **Comparación de modelos y fórmulas PPO vs GRPO** | Qué modelos se entrenan en cada método y diferencias en el KL y el cálculo del advantage. |
| [1:18:16](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=4696s) | **Sesgo de longitud y variantes DAPO y Dr. GRPO** | La normalización por longitud hace crecer las respuestas malas, y se discuten fixes como quitar el desvío o usar epsilons asimétricos. |
| [1:24:43](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=5083s) | **Limitaciones de GRPO y credit assignment** | Con recompensa por resultado no hay crédito por token y el process supervision requiere etiquetado costoso. |
| [1:29:33](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=5373s) | **On-policy distillation y reverse KL** | Se propone que el student genere y el teacher evalúe cada token usando reverse KL, con señal densa y mode seeking. |
| [1:38:06](https://www.youtube.com/watch?v=3Vaj0Oka_t4&t=5886s) | **Limitaciones, self-distillation y multi-teacher** | Se discute la dependencia del teacher, la self-distillation con la respuesta en el prompt y el uso de teachers expertos por dominio. |
