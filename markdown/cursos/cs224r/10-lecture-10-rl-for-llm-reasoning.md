# Lecture 10: RL for LLM Reasoning

**CS224R — Deep Reinforcement Learning** · Clase 10 de 19 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=O2VpNnwB4lM)

## Resumen

Clase de Stanford CS224R sobre RL para razonamiento en LLMs, aplicado a problemas de matemática. Se plantea el razonamiento como un MDP con reward esparso, y se comparan SFT, rejection fine-tuning, RL offline (DPO con credit assignment por paso) y RL online (PPO/GRPO, process advantage verifiers). Cierra explicando que los thinking models actuales usan las mismas recetas, pero con base models que pueden samplear steps más ricos.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Next token prediction, MDP con reward esparso, Rejection fine-tuning (RFT), Spurious steps, Q function y advantage por paso, Process reward model (PRM), DPO con preference pairs por prefijo, GRPO / PPO, Process advantage verifiers, Pass@n, Thinking models (DeepSeek-R1), Eficiencia de datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=O2VpNnwB4lM) | **Introducción: razonamiento en LLMs con matemática** | Se presenta el objetivo de resolver problemas tipo AIME con un LLM que escriba una solución en lenguaje natural y llegue a la respuesta correcta. |
| [02:09](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=129s) | **Límites del next token prediction** | Se explica por qué el entrenamiento supervisado no alcanza nivel experto por falta de datos de calidad, y cómo produce soluciones que parecen válidas pero con lógica errónea. |
| [06:17](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=377s) | **Estructura de la clase: antes y después de R1** | Se divide el contenido en técnicas clásicas (imitation learning, offline RL, online RL) y extensiones modernas a thinking models. |
| [08:23](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=503s) | **Razonamiento como MDP con reward esparso** | El problema es el estado inicial, los steps son acciones con dinámica determinística y el reward es 1 o 0 según la respuesta final. |
| [12:07](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=727s) | **Setup del análisis de escalado de datos** | Se plantea comparar métodos de entrenamiento según la cantidad de problemas y soluciones disponibles, con tres ejes: SFT, rejection fine-tuning y RL. |
| [14:12](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=852s) | **Rejection fine-tuning (RFT)** | Se sampean soluciones del propio modelo, se filtran las correctas y se hace imitation learning sobre ellas, con preguntas sobre verbosidad y sesgo a problemas fáciles. |
| [22:11](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=1331s) | **Resultados: SFT vs RFT y sobreajuste on-policy** | RFT es 2x más eficiente en datos que SFT, pero escalar demasiadas soluciones correctas por pregunta termina empeorando la generalización. |
| [28:01](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=1681s) | **Spurious steps y causal confusion** | Se muestra cómo trazas con respuesta correcta pueden contener pasos innecesarios o incorrectos que el modelo aprende por error. |
| [32:41](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=1961s) | **Credit assignment con rollouts y Q function** | Se estima el valor de cada prefijo con rollouts desde una policy auxiliar, definiendo una Q function y advantages por paso (similar a un PRM). |
| [44:15](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=2655s) | **Filtrado por advantage para entrenar** | Se entrena solo con los steps de advantage positivo, de forma similar a advantage-weighted regression, y se discute cómo se condicionan los steps al prefijo. |
| [51:03](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=3063s) | **DPO offline con preference pairs por paso** | Se construyen pares de preferencia con prefijo compartido a partir de rollouts correctos e incorrectos, logrando hasta 8x más eficiencia de datos que SFT. |
| [1:01:37](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=3697s) | **RL online: policy gradient, GRPO y PAV** | Se pasa de filtrar a entrenar on-policy con reward 0/1, GRPO y rewards densos por paso con process advantage verifiers, que mejoran eficiencia y performance. |
| [1:07:25](https://www.youtube.com/watch?v=O2VpNnwB4lM&t=4045s) | **Thinking models modernos: qué cambió** | Las recetas de RL son las mismas, pero los base models ahora pueden verificar, retroceder y generar steps más ricos con presupuesto de tokens largo. |
