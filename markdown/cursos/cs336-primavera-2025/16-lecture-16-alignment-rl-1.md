# Lecture 16: Alignment - RL 1

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 16 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=46f2QTDB08Q)

## Resumen

Segunda clase de post-training de CS336. Cierra RLHF (DPO, variantes, overoptimization y calibración) y pasa a RL con recompensas verificables: PPO, GRPO y sus correcciones, y tres casos de estudio de modelos de razonamiento (DeepSeek R1, Kimi K1.5 y Qwen 3).

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** DPO, SimPO, overoptimization, calibración, PPO, policy gradient, baseline, GRPO, verifiable rewards, outcome vs process rewards, long CoT, thinking mode fusion

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=46f2QTDB08Q) | **Repaso de DPO y sus variantes** | Se recapitula DPO como supervised learning sobre preferencias pairwise y se comentan SimPO y DPO con length normalization, junto con la advertencia de que las conclusiones empíricas dependen mucho del setting. |
| [05:50](https://www.youtube.com/watch?v=46f2QTDB08Q&t=350s) | **Overoptimization y calibración en RLHF** | Al optimizar el reward model proxy la calidad real se estanca o cae, y los modelos RLHF quedan peor calibrados que los preentrenados. |
| [09:00](https://www.youtube.com/watch?v=46f2QTDB08Q&t=540s) | **Preguntas sobre RLHF y train-test gap** | Se aclaran los ejes del gráfico de overoptimization, el motivo de la forma con ratios en DPO y la diferencia entre reward proxy y reward verdadero. |
| [12:00](https://www.youtube.com/watch?v=46f2QTDB08Q&t=720s) | **Motivación: RL con recompensas verificables** | Dado que la preferencia humana es difícil de escalar y fácil de hackear, se propone usar dominios con reward verdadero y barato de evaluar, y se presenta el plan de la clase. |
| [14:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=870s) | **De policy gradient a PPO** | Se pasa de policy gradient a TRPO con importance sampling y a PPO con clipping, usando una value function para calcular el advantage. |
| [18:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=1110s) | **Detalles de implementación de PPO** | Se recorre un código de PPO: rollouts, reward shaping con KL por token, generalized advantage estimation y el costo de mantener un value model del tamaño de la policy. |
| [28:00](https://www.youtube.com/watch?v=46f2QTDB08Q&t=1680s) | **GRPO: advantage por grupo** | GRPO elimina la value function y usa el z-score de las recompensas dentro de un grupo de respuestas a la misma pregunta, con un estimador de KL con control variate. |
| [35:45](https://www.youtube.com/watch?v=46f2QTDB08Q&t=2145s) | **Correcciones a GRPO: std y longitud** | Se analiza por qué dividir por la desviación estándar y por la longitud rompe el policy gradient y sesga hacia respuestas largas, y se discute el efecto curriculum. |
| [42:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=2550s) | **DeepSeek R1-Zero: RL puro sobre el modelo base** | R1-Zero aplica GRPO con reward de accuracy y de formato sobre DeepSeek V3, y se cuestiona la interpretación del crecimiento de CoT y del aha moment. |
| [49:00](https://www.youtube.com/watch?v=46f2QTDB08Q&t=2940s) | **Pipeline completo de R1 y destilación** | R1 suma SFT con long CoT, reward de consistencia de idioma, un segundo RL y RLHF, y destila sus chains of thought a modelos Qwen más chicos. |
| [55:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=3330s) | **Resultados negativos: PRMs y MCTS** | DeepSeek concluye que los process reward models y la búsqueda no funcionaron mejor que los outcome rewards, y se debate sobre legibilidad versus performance del CoT. |
| [59:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=3570s) | **Kimi K1.5: curación de datos y algoritmo** | Kimi filtra problemas por dificultad con best-of-8 y usa un objetivo con squared loss derivado como DPO, que termina pareciéndose a GRPO. |
| [1:05:00](https://www.youtube.com/watch?v=46f2QTDB08Q&t=3900s) | **Kimi: length reward, curriculum e infraestructura** | Se explican el reward de longitud activado tarde, el curriculum por dificultad, el reward model para verificar matemática y la infraestructura de rollouts con vLLM. |
| [1:11:30](https://www.youtube.com/watch?v=46f2QTDB08Q&t=4290s) | **Preguntas sobre sync de pesos y rewards** | Se discute la dificultad de pasar pesos del trainer a vLLM y cómo se combinan con pesos empíricos las distintas recompensas. |
| [1:13:50](https://www.youtube.com/watch?v=46f2QTDB08Q&t=4430s) | **Qwen 3 y thinking mode fusion** | Qwen 3 hace RL con unos 4000 ejemplos y fusiona modos think y no_think en un solo modelo, permitiendo controlar el presupuesto de tokens de razonamiento. |
| [1:19:20](https://www.youtube.com/watch?v=46f2QTDB08Q&t=4760s) | **Conclusiones de la clase** | Se resume que RL en dominios con reward verificable, junto con GRPO y buenos baselines, es una receta simple y efectiva para modelos de razonamiento. |
