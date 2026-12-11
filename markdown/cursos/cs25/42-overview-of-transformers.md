# Overview of Transformers

**CS25 — Transformers United** · Clase 42 de 50 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=bHSDPgZYie0)

## Resumen

Primera clase introductoria de CS25 Transformers United, en la que los instructores presentan la logística del curso y un repaso de la evolución del ML hacia los transformers. Después cubren investigaciones sobre datos y preentrenamiento de modelos de lenguaje, post-training y agentes, aplicaciones de transformers en visión y neurociencia, y los desafíos abiertos como las alucinaciones, el aprendizaje continuo y las alternativas como JEPA y los state space models.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** self-attention, query, key y value, positional encodings, multi-head attention, word embeddings, next token prediction, RAG y scaling laws, chain of thought, RLHF, DPO y GRPO, alucinaciones como error de world model, continual learning, world models y JEPA, state space models (Mamba)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bHSDPgZYie0) | **Bienvenida, sponsors y logística del curso** | Presentación de los instructores, auspiciantes, reglas de asistencia, preguntas y grabaciones de las clases. |
| [06:53](https://www.youtube.com/watch?v=bHSDPgZYie0&t=413s) | **Evolución del ML: de features a self-supervised learning** | Recorrido desde las features hechas a mano y el supervised learning hasta el self-supervised learning, con ejemplos de masked autoencoders y next token prediction. |
| [10:31](https://www.youtube.com/watch?v=bHSDPgZYie0&t=631s) | **Embeddings, RNNs y LSTMs como antecedentes** | Explicación de los word embeddings estáticos y contextuales, y de por qué RNNs y LSTMs tienen problemas con secuencias largas. |
| [12:38](https://www.youtube.com/watch?v=bHSDPgZYie0&t=758s) | **Self-attention, positional encodings y multi-head attention** | Intuición de query, key y value con la analogía de la biblioteca, cómo se agregan las posiciones y multi-head attention, y por qué los transformers paralelizan mejor que las RNNs. |
| [15:47](https://www.youtube.com/watch?v=bHSDPgZYie0&t=947s) | **LLMs, escalado y habilidades emergentes** | Los LLMs como transformers escalados, el preentrenamiento sobre texto general, las habilidades emergentes y el rol central de los datos. |
| [18:22](https://www.youtube.com/watch?v=bHSDPgZYie0&t=1102s) | **BabyLM: aprender lenguaje con datos de niños** | Comparación entre cómo aprenden los humanos y los modelos de lenguaje, y experimentos con transcripciones de habla infantil que muestran que la calidad del dato pesa más que la cantidad. |
| [25:13](https://www.youtube.com/watch?v=bHSDPgZYie0&t=1513s) | **Modelos bilingües pequeños y fusion hypothesis** | Entrenamiento simultáneo en inglés y español, con code switching, que muestra que no hay interferencia entre idiomas y que la estructura de exposición casi no importa. |
| [28:52](https://www.youtube.com/watch?v=bHSDPgZYie0&t=1732s) | **RAG y scaling laws de retrieval versus preentrenamiento** | Qué es RAG y cómo se asigna el presupuesto entre tokens de preentrenamiento y de recuperación, con un cruce de alrededor de cuatro tokens por parámetro. |
| [31:59](https://www.youtube.com/watch?v=bHSDPgZYie0&t=1919s) | **Curriculum learning y crecimiento progresivo de modelos** | El método CGLS, que agrega capas durante el entrenamiento siguiendo un curriculum de fácil a difícil, y las conclusiones sobre calidad y estructura de los datos. |
| [37:15](https://www.youtube.com/watch?v=bHSDPgZYie0&t=2235s) | **Post-training y chain of thought** | Estrategias para adaptar modelos preentrenados como fine-tuning, prompting y RAG, y técnicas de razonamiento como chain of thought, tree of thoughts y código como pasos intermedios. |
| [40:22](https://www.youtube.com/watch?v=bHSDPgZYie0&t=2422s) | **RLHF, DPO, GRPO y process supervision** | Alineación con preferencias humanas y de IA, la optimización directa de preferencias (DPO), GRPO de DeepSeek y la supervisión de los pasos del razonamiento. |
| [43:01](https://www.youtube.com/watch?v=bHSDPgZYie0&t=2581s) | **Agentes de IA y auto-mejora** | Qué es un agente, el loop de percibir, razonar, actuar y observar, y cómo la reflexión, la memoria y el uso de herramientas permiten mejorar iterativamente. |
| [45:43](https://www.youtube.com/watch?v=bHSDPgZYie0&t=2743s) | **Vision Transformers frente a CNNs y CLIP** | Aplicaciones de transformers fuera del lenguaje, la idea de dividir imágenes en patches, por qué los ViT aprenden con menos sesgos inductivos y la alineación texto-imagen de CLIP. |
| [48:23](https://www.youtube.com/watch?v=bHSDPgZYie0&t=2903s) | **Transformers en neurociencia y diagnóstico con fMRI** | Modelado de señales de fMRI agrupando el cerebro en redes y enmascarando redes completas, con embeddings que separan estados como el Alzheimer, y una breve mención a imágenes médicas. |
| [52:01](https://www.youtube.com/watch?v=bHSDPgZYie0&t=3121s) | **Futuro de los transformers y lo que falta para AGI** | Aplicaciones de foundation models en distintos dominios y los ingredientes que faltan, como memoria, eficiencia, autonomía y modelos chicos en el dispositivo. |
| [55:14](https://www.youtube.com/watch?v=bHSDPgZYie0&t=3314s) | **Alucinaciones: problema y causas** | Qué son las alucinaciones, por qué ocurren (optimización por plausibilidad, falta de grounding, prompts ambiguos) y por qué son difíciles de detectar en dominios de alto riesgo. |
| [57:17](https://www.youtube.com/watch?v=bHSDPgZYie0&t=3437s) | **Definición unificada de alucinación como error de world model** | Marco matemático con modelo de mundo de referencia, vista del modelo y política de conflicto, y su uso para construir benchmarks sintéticos. |
| [1:03:33](https://www.youtube.com/watch?v=bHSDPgZYie0&t=3813s) | **Memoria a largo plazo y aprendizaje continuo** | Limitaciones de los modelos sin estado, la memoria externa frente a la actualización de pesos, y los límites de la edición de modelos como ROME. |
| [1:08:18](https://www.youtube.com/watch?v=bHSDPgZYie0&t=4098s) | **Interpretabilidad, alineación y faithfulness** | Mechanistic interpretability, reward hacking, la fidelidad de las cadenas de razonamiento, constitutional AI y scalable oversight. |
| [1:12:40](https://www.youtube.com/watch?v=bHSDPgZYie0&t=4360s) | **Alternativas a transformers: world models, JEPA y SSMs** | Por qué el next token prediction podría no alcanzar AGI, JEPA como predicción en espacios latentes y los state space models como Mamba, con complejidad lineal y sus trade-offs. |
| [1:15:21](https://www.youtube.com/watch?v=bHSDPgZYie0&t=4521s) | **Cierre y próximas charlas** | Resumen de los temas vistos, anuncio de las próximas charlas sobre JEPA y Mamba, y recordatorio de asistencia y canales de comunicación. |
