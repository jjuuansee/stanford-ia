# Lecture 18 - NLP, Linguistics, Philosophy

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 18 de 23 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=NxH0Y78xcF4)

## Resumen

Última clase de CS224N, donde Christopher Manning recorre las ideas centrales del curso (word vectors, transformers, pretraining) y discute los límites actuales de los LLMs, como la generalización, la contaminación de benchmarks y las lenguas de bajos recursos. Después contrasta los sistemas simbólicos con las redes neuronales, plantea distintas teorías del significado y cierra con una discusión sobre los riesgos de la IA, desde el empleo y la concentración de poder hasta la desinformación.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** distributional semantics, word vectors, transformers y attention, language modeling como pretraining, memorización vs generalización, contaminación de benchmarks, lenguas de bajos recursos, physical symbol system hypothesis, cibernética vs IA simbólica, semántica denotacional, semántica de Montague, teoría del uso del significado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NxH0Y78xcF4) | **Introducción y plan de la última clase** | Se presenta el temario de la clase final, que recorre las ideas del curso, preguntas abiertas sobre los LLMs y reflexiones sobre el futuro de la IA. |
| [00:38](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=38s) | **Repaso de las ideas clave del curso** | Se repasan word vectors, distributional semantics, redes residuales, transformers y el pretraining por language modeling como base de los modelos actuales. |
| [04:19](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=259s) | **Escala, memorización y generalización** | Se discute si el escalado produce generalización real o solo memorización, con la analogía del LLM como enciclopedia parlante y la comparación de transformers contra LSTMs. |
| [07:28](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=448s) | **Interpretabilidad de redes neuronales** | Se explica que las redes siguen siendo cajas negras y se muestra el ejemplo de Karpathy sobre una neurona de LSTM que rastrea la posición en una línea de texto. |
| [09:03](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=543s) | **Multilingüismo y lenguas de bajos recursos** | Se comparan los resultados de GPT-3.5 y GPT-4 entre idiomas y se plantea la dificultad de extender estas tecnologías a las miles de lenguas con muy poco texto escrito. |
| [12:14](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=734s) | **Contaminación de benchmarks y evaluación** | Se analiza el caso de Codeforces, donde GPT-4 resuelve problemas anteriores a 2021 pero no los recientes, lo que sugiere memorización de datos de entrenamiento. |
| [13:49](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=829s) | **NLP en dominios: legal y sesgos culturales** | Se presentan los modelos legales del RegLab, con una tasa de alucinación de una cada seis respuestas, y los sesgos culturales y religiosos de los sistemas actuales. |
| [16:33](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=993s) | **Capacidades de los LLMs, productividad y hype** | Se muestran ejemplos llamativos como el soneto con la letra T y estudios de consultoría y escritura creativa, y se contrasta el entusiasmo con el escepticismo de la prensa financiera. |
| [25:35](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=1535s) | **Sistemas simbólicos vs cibernética** | Se traza la historia de la IA simbólica de McCarthy y Newell-Simon, la hipótesis del physical symbol system y la tradición cibernética de la que descienden las redes neuronales, con el hype del perceptrón de los 50. |
| [33:43](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=2023s) | **El lenguaje como sistema simbólico y el rol de la lingüística** | Se argumenta que el lenguaje es un sistema simbólico, pero que el cerebro no necesariamente lo procesa como uno, y que la lingüística aporta preguntas y conceptos como la composicionalidad. |
| [39:34](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=2374s) | **Lenguaje y pensamiento: Humboldt, Kahneman y Dennett** | Se revisan las ideas de Humboldt sobre el lenguaje como andamiaje del pensamiento, la distinción entre System 1 y System 2, y los cuatro niveles de inteligencia de Dennett, con el lenguaje como herramienta gregoriana. |
| [48:05](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=2885s) | **Semántica denotacional y pipeline de Montague** | Se explica la semántica denotacional de Tarski y Montague, el pipeline de parsing, composición y SQL, y las limitaciones frágiles del parsing semántico. |
| [56:52](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=3412s) | **Significado como uso: Wittgenstein y el gradiente semántico** | Se presenta la teoría del uso de Wittgenstein frente a la posición de Bender y Koller, y se propone que el significado es gradual y se construye por conexiones, con el ejemplo del shehnai. |
| [1:03:53](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=3833s) | **Futuro del trabajo y concentración de poder** | Se revisan los temores históricos sobre el desempleo por automatización y se advierte que la concentración del dinero en unas pocas big tech es el riesgo más serio, con un problema político más que tecnológico. |
| [1:07:28](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=4048s) | **Riesgo existencial vs daños presentes de la IA** | Se contrastan los argumentos sobre una singularidad y el riesgo existencial con las críticas de Chollet, Pineau y Gebru, que priorizan los daños actuales como sesgos, explotación laboral y copyright. |
| [1:11:12](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=4272s) | **Desinformación, vigilancia y poder** | Se analizan los riesgos de la desinformación generada por IA, sobre todo en contextos políticos con deepfakes visuales, y el patrón de las redes sociales que termina en control por parte de quienes tienen poder. |
| [1:14:24](https://www.youtube.com/watch?v=NxH0Y78xcF4&t=4464s) | **Cierre con Carl Sagan y la importancia de la educación** | Se cita a Carl Sagan y su advertencia sobre la pérdida del pensamiento crítico, y se termina destacando el valor de la educación y del open source. |
