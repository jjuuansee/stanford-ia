# Lecture 9: RL for LLMs

**CS224R — Deep Reinforcement Learning** · Clase 9 de 19 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=XKLGuwvSKvI)

## Resumen

Clase de Stanford CS224R sobre cómo pasar de un LLM preentrenado a un chatbot útil. Recorre instruction fine-tuning, RLHF con reward models aprendidos de preferencias (Bradley-Terry, policy gradient, penalización KL) y DPO como alternativa sin RL, y cierra con limitaciones como reward hacking, sycophancy y personalización.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** pre-training, instruction fine-tuning, RLHF, reward model, Bradley-Terry, policy gradient, log derivative trick, KL penalty, DPO, reward hacking, preferencias humanas, sycophancy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XKLGuwvSKvI) | **Escalado de modelos y pregunta de la clase** | Se plantea la tendencia de modelos y cómputo cada vez mayores y la pregunta de cómo pasar de LLMs preentrenados a chatbots. |
| [01:10](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=70s) | **Qué aprende el preentrenamiento** | Predecir el siguiente token implica aprender hechos, sintaxis e incluso algo de cómo funciona el mundo, con ejemplos de física, matemática y código. |
| [03:54](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=234s) | **Del modelo de lenguaje al asistente** | Se presentan las tres técnicas del día (instruction fine-tuning, RLHF, DPO) y el desajuste entre modelar lenguaje y asistir a usuarios, con el ejemplo de GPT-3. |
| [05:28](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=328s) | **Instruction fine-tuning y su escalado** | Se afinan modelos con pares instrucción-salida, y la generalización mejora con el tamaño del modelo y muchas tareas. |
| [08:37](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=517s) | **Limitaciones del instruction fine-tuning** | Costo de recolectar datos, tareas creativas sin respuesta correcta, penalización pareja de errores, límite humano y desalineación del objetivo; además aporta sobre todo formato. |
| [12:50](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=770s) | **RLHF: objetivo de recompensa esperada** | Se plantea el problema con summarization, el objetivo de maximizar la recompensa esperada y el pipeline de tres pasos de InstructGPT. |
| [15:31](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=931s) | **Policy gradient y log derivative trick** | Se repasa cómo optimizar recompensas no diferenciables con el log derivative trick y estimaciones Monte Carlo. |
| [21:23](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=1283s) | **Reward model a partir de preferencias** | Se explica por qué se piden preferencias en vez de puntajes y se entrena el reward model con la loss de Bradley-Terry. |
| [25:40](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=1540s) | **Lazo de RL y por qué no backprop directo** | Se optimiza la recompensa del reward model con RL, ya que los tokens discretos impiden backpropagar hacia el modelo de lenguaje. |
| [29:56](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=1796s) | **Penalización KL y resultados de RLHF** | Se agrega un KL penalty para no alejarse del modelo base y se muestran resultados de summarization donde RL supera a los resúmenes humanos, con preguntas sobre ruido en preferencias. |
| [35:47](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=2147s) | **Motivación de DPO y derivación** | Se deriva la política óptima en forma cerrada del objetivo con KL y se reescribe el reward en términos del modelo de lenguaje. |
| [44:20](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=2660s) | **Loss de DPO y preguntas** | La partition function se cancela y queda una loss de clasificación directa sobre preferencias; se discute el rol de beta y DPO frente a RLHF. |
| [51:07](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=3067s) | **Resultados de DPO y resumen** | Se resume la comparación entre RLHF y DPO, sus costos y su uso en modelos open-source como Llama y Mistral. |
| [55:19](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=3319s) | **Estilo de respuestas y feedback humano** | Se muestra cómo RLHF produce respuestas más largas y formateadas, y se discute la confiabilidad de preferencias, rankings y Plackett-Luce. |
| [57:27](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=3447s) | **Incentivos y sycophancy** | Se discuten incentivos de engagement a corto plazo frente al largo plazo y el caso de GPT-4o sycophantic. |
| [1:00:08](https://www.youtube.com/watch?v=XKLGuwvSKvI&t=3608s) | **Reward hacking y problemas abiertos** | Se cierra con reward hacking, costo de los datos de preferencia, rewards verificables, personalización y alucinaciones. |
