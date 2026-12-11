# Aligning Open Language Models

**CS25 — Transformers United** · Clase 28 de 50 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=AdLgPmcrXwQ)

## Resumen

Nathan Lambert (Allen Institute for AI) repasa cómo se llegó desde el lenguaje autoregresivo hasta el fine-tuning y la alineación de modelos abiertos después de ChatGPT, entre 2023 y 2024. Recorre datasets como Alpaca, Vicuna, OpenAssistant y UltraFeedback, técnicas como QLoRA, RLHF, PPO y DPO, y los problemas de evaluación. Cierra con una ronda de preguntas del público.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Loss autoregresiva (next-token prediction), RLHF y reward model, DPO (Direct Preference Optimization), PPO vs REINFORCE, Instruction fine-tuning vs SFT, Self-instruct y datos sintéticos, LoRA y QLoRA, Datos de preferencias (UltraFeedback, OpenAssistant), Evaluación: ChatBotArena, AlpacaEval, MT-Bench, LLM-as-a-judge y contaminación de evaluaciones, Model merging, Refusals y modelos sin censura

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=AdLgPmcrXwQ) | **Historia de los LLMs: de Shannon a ChatGPT** | Repasa la loss autoregresiva, el paper de Transformers, la llegada de GPT-2 y GPT-3, y el debate sobre el release de modelos hasta ChatGPT. |
| [05:19](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=319s) | **RLHF: necesario pero no suficiente** | Argumenta que ChatGPT no existe sin RLHF y cita el paper de Constitutional AI y el de Llama 2 para mostrar lo efectivo que resultó. |
| [07:58](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=478s) | **Ecosistema abierto post-ChatGPT y definiciones** | Ubica el mapa de modelos abiertos tras ChatGPT, aclara términos como instruction fine-tuning, SFT y preference fine-tuning, y describe la carrera por replicarlo en open source. |
| [13:08](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=788s) | **Alpaca y self-instruct: datos generados por IA** | Explica cómo Alpaca usó self-instruct con un modelo de OpenAI para generar más de 50.000 tareas y entrenar a partir de Llama. |
| [16:46](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=1006s) | **Vicuna, ShareGPT, Koala, Dolly y OpenAssistant** | Revisa los datasets que dieron diversidad a los modelos abiertos, las restricciones de licencia de Llama y el valor de los datos humanos de OpenAssistant. |
| [24:07](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=1447s) | **Stable Vicuna, QLoRA y fine-tuning con poca memoria** | Describe el intento temprano de PPO en Stable Vicuna y cómo LoRA y QLoRA permitieron fine-tunear modelos grandes en GPUs de consumo. |
| [27:18](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=1638s) | **Llama 2, refusals y modelos sin censura** | Analiza la polémica por las negativas de Llama 2, el auge de los modelos sin censura y otros modelos de la transición como WizardLM y XwinLM. |
| [31:56](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=1916s) | **Evaluación abierta: ChatBotArena, AlpacaEval, MT-Bench** | Compara las herramientas de evaluación que surgieron en 2023, sus limitaciones de sesgo de longitud y saturación, y responde preguntas sobre clasificadores de moderación. |
| [40:56](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=2456s) | **RLHF, reward model y DPO** | Explica el objetivo de RLHF con penalización KL, el reward model tipo Bradley-Terry y cómo DPO optimiza directamente sobre las log-probs del modelo. |
| [45:39](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=2739s) | **Debate PPO vs DPO: Zephyr, Tulu y Starling** | Cuenta cómo Zephyr disparó el debate con DPO, qué aprendizajes dejó Tulu 70B y qué mostraron SteerLM y Starling sobre PPO. |
| [49:52](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=2992s) | **PPO vs REINFORCE y ecosistema 2024** | Responde preguntas sobre PPO vs REINFORCE y menciona nuevos jugadores y arquitecturas como Cohere, DBRX, Aya y los state-space models. |
| [54:10](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=3250s) | **Llama 3, escalado del ecosistema y mercado** | Sostiene que Llama 3 importa más por escalar el ecosistema que por su alignment, y discute la falta de datos de preferencias abiertos de Meta. |
| [56:49](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=3409s) | **Direcciones actuales: datos, DPO y modelos chicos** | Plantea open vs closed, los datos como cuello de botella, las variantes de DPO, los modelos pequeños, la personalización y el model merging como técnica accesible. |
| [1:00:57](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=3657s) | **Q&A: futuro del alignment y modelos personalizados** | Responde preguntas del público sobre el futuro del alignment, la personalización de modelos, la carrera académica frente a la industria y el valor de los modelos locales. |
| [1:05:38](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=3938s) | **Q&A: contaminación, overtraining y datos sintéticos** | Discute cómo evitar la contaminación al usar GPT-4 como juez, si el overtraining complica el fine-tuning de Llama 3 y el potencial de datos sintéticos como Cosmopedia. |
| [1:12:36](https://www.youtube.com/watch?v=AdLgPmcrXwQ&t=4356s) | **Q&A final: loss functions, seguridad y cierre** | Comenta por qué RL da más flexibilidad que MLE, la defensa contra ataques multi-turn, quantization tipo BitNet, self-play y cierra la charla. |
