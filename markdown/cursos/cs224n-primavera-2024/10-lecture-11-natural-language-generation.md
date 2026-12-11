# Lecture 11 - Natural Language Generation

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 10 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=N9L32bFieEY)

## Resumen

Lisa, doctoranda del grupo de NLP de Stanford, da una clase sobre natural language generation (NLG): qué tareas caen en esa categoría y cómo se decodifica desde un modelo de lenguaje (greedy, beam search, muestreo, top-k, top-p, temperatura y reranking). También cubre cómo entrenar estos modelos (exposure bias, RL y RLHF), cómo evaluarlos (BLEU, BERTScore, MAUVE, evaluación humana) y los riesgos éticos de los sistemas actuales.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Natural language generation (NLG), Open-endedness y entropía, Autoregressive language model, Decoding (greedy, beam search), Repetición y n-gram blocking, Top-k y top-p (nucleus) sampling, Temperatura, Exposure bias y teacher forcing, Scheduled sampling y DAgger, BLEU, ROUGE y BERTScore, MAUVE, Reward model y RLHF

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=N9L32bFieEY) | **Anuncios y logística del curso** | Se recuerda la fecha límite de AWS, las entregas de assignment 5 y la propuesta del proyecto, y el tutorial de Hugging Face del viernes. |
| [02:11](https://www.youtube.com/watch?v=N9L32bFieEY&t=131s) | **Qué es NLG, ejemplos y espectro de open-endedness** | Se define NLG frente a NLU, se dan ejemplos como traducción, asistentes y ChatGPT, y se clasifican las tareas según qué tan abiertas son, usando la entropía como medida. |
| [08:32](https://www.youtube.com/watch?v=N9L32bFieEY&t=512s) | **Repaso de modelos autoregresivos y arquitecturas** | Se repasa cómo generan los modelos token por token, la diferencia entre encoder-decoder y decoder-only según la tarea, y el entrenamiento por máxima verosimilitud con teacher forcing. |
| [13:16](https://www.youtube.com/watch?v=N9L32bFieEY&t=796s) | **Decoding determinista y el problema de la repetición** | Se explica que greedy y beam search funcionan bien en tareas de baja entropía, pero generan texto repetitivo en tareas abiertas, y se muestran soluciones como n-gram blocking, unlikelihood y coverage. |
| [22:15](https://www.youtube.com/watch?v=N9L32bFieEY&t=1335s) | **Muestreo con truncado: top-k y top-p** | Se introduce el muestreo estocástico para imitar la variabilidad humana y se explican top-k y top-p como formas de cortar la cola larga de la distribución, con su trade-off entre diversidad y calidad. |
| [31:04](https://www.youtube.com/watch?v=N9L32bFieEY&t=1864s) | **Typical sampling, epsilon sampling y temperatura** | Se presentan métodos más recientes que ajustan el muestreo según la entropía o un umbral mínimo de probabilidad, y se explica cómo la temperatura vuelve la distribución más plana o más picuda. |
| [35:13](https://www.youtube.com/watch?v=N9L32bFieEY&t=2113s) | **Reranking de candidatos y resumen de decoding** | Se generan varios candidatos por muestreo y se elige el mejor con una función de score combinable (perplexity, estilo, coherencia), y se cierra la sección con las ideas principales de decoding. |
| [40:24](https://www.youtube.com/watch?v=N9L32bFieEY&t=2424s) | **Exposure bias y soluciones: scheduled sampling y DAgger** | Se explica por qué entrenar con teacher forcing genera una discrepancia entre entrenamiento e inferencia, y se proponen scheduled sampling y DAgger para acercar ambas distribuciones. |
| [44:08](https://www.youtube.com/watch?v=N9L32bFieEY&t=2648s) | **Edición de prototipos y RL como proceso de decisión** | Se presenta la generación por edición de texto recuperado para evitar el exposure bias y se plantea el entrenamiento con RL como un MDP, con la métrica de evaluación como reward y el riesgo de gaming. |
| [47:17](https://www.youtube.com/watch?v=N9L32bFieEY&t=2837s) | **Reward model con preferencias humanas** | Se describe cómo entrenar un reward model a partir de rankings humanos, cuánto dato hace falta y cómo se combina con RL sobre el modelo generador. |
| [50:58](https://www.youtube.com/watch?v=N9L32bFieEY&t=3058s) | **Pipeline de ChatGPT y takeaways de entrenamiento** | Se resume el flujo de preentrenamiento, instruction tuning y RLHF, por qué RL no funciona bien desde cero, y se responden preguntas sobre DAgger y scheduled sampling. |
| [55:10](https://www.youtube.com/watch?v=N9L32bFieEY&t=3310s) | **Métricas de solapamiento léxico y sus fallas** | Se presentan BLEU y ROUGE como métricas rápidas basadas en n-gramas, y se muestran sus casos de falsos positivos y falsos negativos con ejemplos de respuestas. |
| [58:48](https://www.youtube.com/watch?v=N9L32bFieEY&t=3528s) | **Métricas semánticas: embeddings, WMD y BERTScore** | Se pasa de n-gramas a similitud semántica con embeddings, mencionando word mover's distance, BERTScore y BLEURT como métricas basadas en modelos. |
| [1:01:55](https://www.youtube.com/watch?v=N9L32bFieEY&t=3715s) | **Evaluación de texto abierto con MAUVE** | Se explica MAUVE, que compara distribuciones de texto humano y generado en un espacio de embeddings discretizado con k-means, midiendo precision y recall. |
| [1:07:07](https://www.youtube.com/watch?v=N9L32bFieEY&t=4027s) | **Evaluación humana y sus limitaciones** | Se argumenta que la evaluación humana sigue siendo el estándar de oro, pero es costosa, poco reproducible y solo mide precision, y se mencionan enfoques híbridos e interactivos. |
| [1:11:54](https://www.youtube.com/watch?v=N9L32bFieEY&t=4314s) | **Riesgos éticos: toxicidad, veracidad y sesgos** | Se muestran casos de jailbreak, triggers adversarios y errores factuales, y se explica que los sesgos del preentrenamiento y la toxicidad exigen salvaguardas antes de desplegar un modelo. |
| [1:16:05](https://www.youtube.com/watch?v=N9L32bFieEY&t=4565s) | **Conclusiones y preguntas finales** | Se cierra con las limitaciones actuales de ChatGPT, el desafío abierto de la evaluación automática y una invitación a estudiar NLG en proyectos finales, seguida de preguntas. |
