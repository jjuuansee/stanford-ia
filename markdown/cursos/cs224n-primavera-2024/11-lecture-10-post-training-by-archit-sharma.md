# Lecture 10 - Post-training by Archit Sharma

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 11 de 23 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=35X6zlhoCy4)

## Resumen

Esta clase de Stanford CS224N explica cómo se pasa de un modelo preentrenado con next token prediction a un asistente como ChatGPT. Recorre el prompting (zero-shot, few-shot y chain of thought), el instruction fine-tuning y la alineación con preferencias humanas mediante RLHF y DPO.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** next token prediction, scaling laws, zero-shot learning, few-shot in-context learning, chain of thought, instruction fine-tuning, reward model, Bradley-Terry, penalización KL, reward hacking, RLHF, DPO

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=35X6zlhoCy4) | **Escala de compute y datos en LLMs** | Se muestra cómo crecieron el compute y la cantidad de tokens de preentrenamiento, y por qué la escala importa para los modelos actuales. |
| [02:43](https://www.youtube.com/watch?v=35X6zlhoCy4&t=163s) | **Qué aprende el preentrenamiento y plan de la clase** | Se discute que predecir el siguiente token lleva a aprender conocimiento, sintaxis, código y cierta comprensión de agentes, y se presenta el plan de la clase. |
| [07:28](https://www.youtube.com/watch?v=35X6zlhoCy4&t=448s) | **GPT-2 y zero-shot learning** | Se explica cómo GPT-2 resuelve tareas sin ejemplos al forzar al modelo a completar un texto (como con TLDR) y cómo la escala de GPT-1 a GPT-3 mejora ese comportamiento. |
| [13:53](https://www.youtube.com/watch?v=35X6zlhoCy4&t=833s) | **Few-shot in-context learning** | Se muestra que poner algunos ejemplos en el contexto, sin gradient updates, puede competir con modelos fine-tuneados en tareas como traducción. |
| [17:35](https://www.youtube.com/watch?v=35X6zlhoCy4&t=1055s) | **Chain of thought y límites del prompting** | Se presenta el razonamiento paso a paso con chain of thought y el truco de Let's think step by step, y se discuten las limitaciones de prompting frente a fine-tuning. |
| [22:20](https://www.youtube.com/watch?v=35X6zlhoCy4&t=1340s) | **Instruction fine-tuning: receta, evaluación y escala** | Se describe cómo entrenar con pares instrucción-respuesta sobre miles de tareas, cómo se evalúa con benchmarks como MMLU y cómo mejora el seguimiento de instrucciones con el tamaño del modelo en T5 y Flan-T5. |
| [30:20](https://www.youtube.com/watch?v=35X6zlhoCy4&t=1820s) | **Datos de instruction tuning y limitaciones del SFT** | Se habla de generar datos con modelos grandes, de cuántos ejemplos hacen falta y de los problemas del SFT: costo de los humanos, respuestas abiertas y errores penalizados por igual token a token. |
| [39:22](https://www.youtube.com/watch?v=35X6zlhoCy4&t=2362s) | **RLHF: preferencias humanas y reward model** | Se plantea optimizar preferencias humanas directamente y se explica por qué es más fácil pedir rankings que puntajes, y cómo Bradley-Terry convierte esos rankings en un reward model. |
| [49:13](https://www.youtube.com/watch?v=35X6zlhoCy4&t=2953s) | **Reward hacking y penalización KL** | Se advierte que optimizar un reward model aprendido lleva a reward hacking y se introduce la penalización KL para que el modelo no se aleje de su distribución inicial. |
| [53:55](https://www.youtube.com/watch?v=35X6zlhoCy4&t=3235s) | **Reinforcement learning y complejidad de RLHF** | Se da una intuición de reinforcement learning aplicada al LLM y se explica por qué RLHF es difícil de implementar, con muchos hiperparámetros y sampling costoso. |
| [58:10](https://www.youtube.com/watch?v=35X6zlhoCy4&t=3490s) | **DPO: la política como reward implícito** | Se presenta DPO como alternativa más simple y se muestra que la forma cerrada de la política permite expresar el reward en función del propio modelo de lenguaje. |
| [1:02:22](https://www.youtube.com/watch?v=35X6zlhoCy4&t=3742s) | **DPO: función de partición y loss de clasificación** | Se explica que la función de partición se cancela dentro del modelo de Bradley-Terry, lo que reduce el entrenamiento a una clasificación binaria sobre datos de preferencia. |
| [1:11:20](https://www.youtube.com/watch?v=35X6zlhoCy4&t=4280s) | **Comparación DPO vs PPO y resumen** | Se comparan los resultados de DPO y PPO en summarization, se resumen los dos caminos (reward model más RL o clasificación directa) y se discuten sus trade-offs. |
| [1:12:52](https://www.youtube.com/watch?v=35X6zlhoCy4&t=4372s) | **InstructGPT, ChatGPT y adopción de DPO** | Se describe el pipeline de InstructGPT y ChatGPT, cómo cambian las respuestas tras RLHF y cómo DPO se volvió estándar en modelos open source como Mistral y Llama 3. |
| [1:16:38](https://www.youtube.com/watch?v=35X6zlhoCy4&t=4598s) | **Riesgos: reward hacking, autoridad y verbosidad** | Se cierra con los riesgos de optimizar preferencias humanas: reward hacking, preferencia por respuestas autoritativas más que verdaderas y verbosidad, junto con las preguntas del público. |
