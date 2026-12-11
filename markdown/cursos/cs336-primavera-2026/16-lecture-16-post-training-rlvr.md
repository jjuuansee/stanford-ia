# Lecture 16: Post-Training - RLVR

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 16 de 18 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=dIFAi87Ws4E)

## Resumen

Segunda clase de post-training del curso: cubre RLVR (reinforcement learning from verifiable rewards). Primero se explican PPO y GRPO y sus diferencias (baseline, normalización por desvío y por longitud), y después se analizan los reportes de DeepSeek R1, Kimi K1.5, Qwen3 y Qwen3-Coder-Next. La idea central es que todo depende de tener rewards verificables y difíciles de hackear para poder volcar más cómputo en RL.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** RLVR, PPO, GRPO, advantage con z-score por grupo, baseline en policy gradient, normalización por longitud, outcome vs process supervision, best-of-k filtering, reward hacking, expert iteration, thinking mode fusion, infraestructura de RL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dIFAi87Ws4E) | **Motivación: del RLHF al RLVR** | El RLHF se topa con la sobreoptimización del reward model, mientras que dominios verificables como matemática o código permiten escalar RL como en AlphaGo. |
| [03:12](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=192s) | **Plan de la clase y repaso de policy gradients** | Se presenta la estructura en dos partes (algoritmos y reportes open source) y se retoma el gradiente de REINFORCE como núcleo de todo. |
| [04:51](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=291s) | **PPO y sus dificultades de implementación** | PPO parece simple en pseudocódigo pero es muy sensible a detalles de implementación, requiere un value model del tamaño del modelo y exige hacks para estabilizarse. |
| [11:44](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=704s) | **Por qué no alcanza con DPO** | DPO sirve para comparaciones pairwise tipo Bradley-Terry y no encaja con problemas como resolver matemática, por lo que hace falta una alternativa a PPO. |
| [13:18](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=798s) | **GRPO: advantage como z-score por grupo** | GRPO elimina el value network y calcula el advantage comparando cada rollout con otros del mismo prompt, con una implementación de pocas líneas y buenos resultados frente a RFT. |
| [20:14](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=1214s) | **Sesgos de GRPO: desvío estándar y longitud** | Dividir por la desviación estándar y por la longitud rompe el contrato del baseline, favorece respuestas largas cuando el modelo se equivoca y sobrepondera problemas muy fáciles o muy difíciles. |
| [26:01](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=1561s) | **DeepSeek R1 y R1-Zero** | R1-Zero aplica GRPO con rewards de accuracy y formato sobre un base model, abandona process supervision y logra rendimiento cercano a o1, aunque el "aha moment" es discutible. |
| [31:47](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=1907s) | **Pipeline completo de R1 y destilación** | R1 combina SFT con long CoT, RL, RLHF y language consistency reward, y destilar sus CoTs mejora mucho a modelos chicos; PRMs y MCTS no funcionaron. |
| [38:36](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=2316s) | **Preguntas sobre length normalization** | Se aclara con el gráfico de Dr. GRPO que el crecimiento de longitud viene sobre todo de las respuestas incorrectas. |
| [40:11](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=2411s) | **Kimi K1.5: datos, curriculum y objetivo** | Kimi filtra problemas por dificultad con best-of-k, deriva un objetivo tipo DPO que termina siendo similar a GRPO con baseline de media, y agrega un reward de longitud para comprimir los CoTs. |
| [49:15](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=2955s) | **Verificadores de respuestas e infraestructura de RL** | Chequear equivalencia de respuestas matemáticas es difícil y la infra de RL enfrenta cuellos de botella como rollouts largos, el cambio entre entrenamiento e inferencia y el trade-off on-policy vs off-policy. |
| [54:31](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=3271s) | **Resultados de Kimi y RL vs expert iteration** | El rendimiento sube con RL y control de longitud, y las ablaciones muestran que RL supera consistentemente a expert iteration. |
| [55:32](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=3332s) | **Qwen3: pipeline y thinking mode fusion** | Qwen3 reúne las mejores prácticas de DeepSeek y Kimi, hace RL con apenas 4.000 ejemplos y fusiona modos thinking y non-thinking controlados por prompt, con presupuesto de pensamiento ajustable. |
| [1:01:20](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=3680s) | **Qwen3-Coder-Next: datos y mid-training para agentes** | El post-training de agentes se apoya en datos: mid-training con repositorios, pull requests y trazas de agentes, y expertos por tarea destilados en un solo modelo. |
| [1:05:34](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=3934s) | **RL en SWE y reward hacking** | Se construyen entornos de software engineering a escala desde GitHub, y el modelo aprende a hackear el historial de Git, lo que muestra que RLVR es tan robusto como su reward. |
| [1:09:16](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=4156s) | **Conclusiones de la clase** | Lo central es el reward: rewards difíciles de hackear permiten escalar cómputo, y GRPO es el algoritmo que hay que conocer bien. |
| [1:10:18](https://www.youtube.com/watch?v=dIFAi87Ws4E&t=4218s) | **Preguntas: mid-training, expertos y orden de las etapas** | Se discute cómo se activa el thinking mode, el rol del mid-training, la destilación de expertos, la long context extension y la separación de etapas de RL de razonamiento y RLHF. |
