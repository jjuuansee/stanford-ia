# Lecture 15: Alignment - SFT/RLHF

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 15 de 17 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=Dfu7vC9jo4w)

## Resumen

Clase de Stanford CS336 sobre post-training: cómo pasar de un modelo preentrenado tipo GPT-3 a un asistente tipo ChatGPT. Cubre supervised fine-tuning (datos, calidad, alucinaciones, safety, mid-training), la recolección de pairwise feedback humano y de IA, y los métodos de RLHF (modelo de recompensa Bradley-Terry, PPO y la derivación de DPO).

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** Supervised fine-tuning (SFT), Instruction tuning, InstructGPT, Alucinaciones por SFT, Safety tuning y over-refusal, Mid-training, Pairwise feedback, AI feedback, Reward model Bradley-Terry, KL divergence, PPO, DPO

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Dfu7vC9jo4w) | **Intro: de GPT-3 a ChatGPT** | Se plantea la transición de pre-training a post-training, el objetivo de controlar mejor los modelos y la estructura de la clase siguiendo InstructGPT. |
| [05:51](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=351s) | **Datasets de instruction tuning: FLAN, Alpaca, OpenAssistant** | Se comparan tres paradigmas de construcción de datos (agregación de tareas NLP, datos humanos, datos generados por LM) mirando ejemplos concretos. |
| [12:09](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=729s) | **Ejercicio: escribir respuestas de instruction tuning** | Los estudiantes escriben respuestas a un prompt y se discute lo difícil que es obtener respuestas largas y de calidad con crowdsourcing frente a un LLM. |
| [15:16](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=916s) | **Longitud, estilo y evaluación del SFT** | Se analiza el sesgo hacia respuestas largas y listas en humanos y jueces de IA, y por qué conviene combinar evals tipo chat con benchmarks. |
| [18:25](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=1105s) | **Datos 'de alta calidad' que inducen alucinaciones** | Entrenar con respuestas con citas o conocimiento que el modelo no tiene lo enseña a inventar; se discuten el argumento de John Schulman y el rol del RL on-policy. |
| [24:42](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=1482s) | **Safety tuning y trade-off de rechazo** | Poca data de safety mezclada con instruction tuning alcanza para guardrails, pero hay que balancear rechazar lo dañino sin rechazar de más. |
| [26:50](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=1610s) | **SFT escalado y mid-training** | Se resume el poder del instruction tuning y se explica cómo los pipelines modernos mezclan datos de SFT en la fase de decay del pre-training (ej. miniCPM). |
| [32:40](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=1960s) | **Preguntas sobre mid-training y alucinación** | Discusión sobre catastrophic forgetting, thought tokens para chequear conocimiento, el límite de datos estáticos y si el SFT puede enseñar conocimiento nuevo. |
| [41:32](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=2492s) | **De modelado generativo a RLHF** | Se pasa de imitar una distribución p-star a optimizar una política que maximice una recompensa, y se justifican el costo del SFT y la brecha generador-validador. |
| [46:18](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=2778s) | **Recolección de pairwise feedback y guidelines** | Se describe el pipeline de InstructGPT con reward model y se muestran guidelines de anotación (InstructGPT, Google Bard) con sus límites de tiempo. |
| [50:31](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=3031s) | **Ejercicio de pairwise y problemas de anotación** | Los estudiantes juzgan pares con alucinaciones y errores de matemática, mostrando lo difícil de verificar hechos; se tocan temas de uso de GPT-4 por annotators y ética laboral. |
| [55:14](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=3314s) | **Sesgos de anotadores y AI feedback** | Los annotators sesgan el modelo (demografía, formato vs factualidad) y por eso se usa cada vez más AI feedback (UltraFeedback, Zephyr, Tulu 3, Constitutional AI), con sesgo de longitud. |
| [59:59](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=3599s) | **Preguntas: off-policy, prompts con respuesta y self-preference** | Se aclara off vs on policy, se discute usar datos con respuestas conocidas, deliberación democrática y el sesgo de los modelos a preferir sus propios outputs. |
| [1:05:27](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=3927s) | **Objetivo de RLHF y reward Bradley-Terry** | Se presenta la ecuación de InstructGPT con recompensa, penalización KL respecto del SFT y el modelo Bradley-Terry de preferencias humanas. |
| [1:08:03](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=4083s) | **Policy gradient y PPO** | Se resume REINFORCE, el advantage como reducción de varianza, las correcciones de importance weighting y el clipping de PPO. |
| [1:11:10](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=4270s) | **Alternativas a PPO y derivación de DPO** | Se derivan la política óptima bajo supuesto no paramétrico y el reward implícito, convirtiendo RLHF en un problema de máxima verosimilitud sobre las comparaciones. |
