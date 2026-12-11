# Overview of Transformers

**CS25 — Transformers United** · Clase 26 de 50 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=fKMB5UlVY1E)

## Resumen

Bienvenida a la cuarta edición de CS25 sobre Transformers, con una línea de tiempo desde RNN y LSTM hasta la atención y los LLM actuales. Se explica el mecanismo de atención (queries, keys y values), el escalado y las habilidades emergentes, RLHF, la aplicación en agentes y los desafíos abiertos como memoria, interpretabilidad, alucinaciones y seguridad.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** Self-attention, Queries, keys y values, Multi-head attention, Encoder-decoder vs. decoder-only, Next-token prediction, Habilidades emergentes, RLHF y DPO, Mixture of Experts (MoE), Chain of thought, Agentes autónomos (niveles L0 a L5), RAG y memoria externa, Model editing (ROME), Alucinaciones, Datos sintéticos (Phi)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fKMB5UlVY1E) | **Bienvenida, ponentes y objetivos del curso** | Los organizadores presentan a los estudiantes y al equipo, y explican que el curso busca cubrir cómo funcionan los Transformers, sus aplicaciones y los desafíos abiertos. |
| [03:47](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=227s) | **Línea de tiempo: de RNN a la atención y Transformers** | Se recorre cómo la atención empezó en visión, explotó con el paper Attention Is All You Need en 2017 y llevó a modelos como BERT, GPT-3, AlphaFold y Sora. |
| [06:20](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=380s) | **Desafíos de NLP y evolución de los embeddings** | Se explican las dificultades propias del texto, desde los métodos basados en reglas como ELIZA hasta word2vec, GloVe, ELMo y las arquitecturas RNN y LSTM. |
| [09:31](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=571s) | **Mecanismo de atención: queries, keys y values** | Se explica la atención como un soft match en la analogía de una biblioteca, la fórmula de atención y cómo multi-head attention aprende representaciones distintas en paralelo. |
| [14:46](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=886s) | **Encoder-decoder, cross-attention y comparación con RNN** | Se diferencian los modelos encoder-decoder de los decoder-only como GPT y se comparan los Transformers con las RNN en dependencias de largo alcance, gradientes y paralelización. |
| [16:22](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=982s) | **LLMs, next-token prediction y habilidades emergentes** | Se describe el entrenamiento de LLM con predicción del siguiente token y sus costos, y se analizan las habilidades emergentes que aparecen de forma abrupta al escalar el modelo. |
| [21:39](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=1299s) | **RLHF, DPO y arquitecturas GPT y Gemini** | Se presenta RLHF con feedback humano como técnica de alineación, DPO como alternativa más simple, y la evolución de GPT y Gemini con mixture of experts. |
| [24:23](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=1463s) | **Estado actual de los LLM y su expansión** | Se repasa la adopción masiva de ChatGPT, los modelos de diffusion transformer como Sora y las preocupaciones de toxicidad y sesgo, junto con las expectativas futuras y lo que falta para llegar a AGI. |
| [31:13](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=1873s) | **Aprendizaje humano vs. LLM, BabyLM y datos sintéticos** | Se contrasta el aprendizaje estadístico de los LLM con el aprendizaje humano, estructurado y multimodal, y se muestra cómo modelos como Phi logran rendimiento alto con datos sintéticos de calidad. |
| [37:56](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=2276s) | **Memorización, contaminación de benchmarks y aprendizaje continuo** | Se discute si los LLM realmente aprenden o memorizan, cómo la contaminación distorsiona los benchmarks, el caso de la demanda del New York Times y la necesidad de aprendizaje continuo. |
| [40:04](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=2404s) | **Interpretabilidad, model editing y alucinaciones** | Se presentan la interpretabilidad mecanicista, la edición de hechos con ROME, las ideas de auto-reflexión y calibración, y el problema de las alucinaciones con su posible mitigación vía RAG. |
| [44:49](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=2689s) | **Chain of thought, tree of thoughts y Socratic questioning** | Se explica el razonamiento paso a paso como habilidad emergente, sus errores frecuentes en modelos chicos, y variantes más flexibles como tree of thoughts y el cuestionamiento socrático. |
| [49:58](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=2998s) | **Agentes: motivación, demo del examen de manejo y autonomía** | Se argumenta por qué conviene construir agentes que usen interfaces humanas, se muestra una demo que aprobó el examen de manejo de California y se definen los niveles de autonomía L0 a L5. |
| [59:50](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=3590s) | **Memoria y personalización de agentes** | Se compara el LLM con una CPU cuya ventana de contexto funciona como RAM, se propone la memoria con embeddings y bases vectoriales y se discuten la personalización y la privacidad del usuario. |
| [1:06:05](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=3965s) | **Sistemas multiagente y comunicación entre agentes** | Se plantean las ventajas del paralelismo y la especialización de múltiples agentes, con un esquema de manager y workers, y los desafíos de comunicar información en lenguaje natural. |
| [1:13:56](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=4436s) | **LLM como sistema operativo y seguridad de agentes** | Se presenta la analogía del LLM OS de Karpathy, con contexto como RAM, herramientas y periféricos, y se abordan los riesgos de seguridad, permisos y sandboxing de los agentes. |
| [1:16:37](https://www.youtube.com/watch?v=fKMB5UlVY1E&t=4597s) | **Próxima clase, inscripción y cierre** | Se anuncia la charla de Jason Wei y Hyung Won Chung de OpenAI la semana siguiente, se indica cómo inscribirse y seguir por Zoom y se informan los canales de comunicación. |
