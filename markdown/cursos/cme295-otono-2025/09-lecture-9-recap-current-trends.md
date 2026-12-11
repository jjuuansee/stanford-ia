# Lecture 9 - Recap & Current Trends

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 9 de 9 · 1 h 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q86qzJ1K1Ss)

## Resumen

Última clase del curso CME295: primero se hace un recap de las lecciones 1 a 8 (tokenización, self-attention, transformers, LLMs, entrenamiento, RLHF, razonamiento con GRPO, RAG, agentes y evaluación). Después se ven tendencias de 2025 como Vision Transformers, LLMs basados en diffusion y la reutilización de ideas entre modalidades. Cierra con líneas de investigación abiertas (arquitectura, datos, hardware, SLMs), casos de uso futuros y recursos para mantenerse al día.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** self-attention, tokenización subword, rotary position embeddings (RoPE), mixture of experts, scaling laws, flash attention, GRPO, RAG, LLM as a judge, Vision Transformer (ViT), masked diffusion models, model collapse

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q86qzJ1K1Ss) | **Introducción y agenda de la clase** | Se presenta el plan de la última clase: recap del curso, tendencias actuales y cierre con próximos pasos. |
| [01:08](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=68s) | **Recap: tokenización, embeddings y self-attention** | Se repasa cómo se pasa de tokens a embeddings (word2vec, RNNs) hasta la idea de query, key y value en self-attention y la arquitectura transformer. |
| [06:23](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=383s) | **Recap: mejoras al transformer y variantes** | Se repasan RoPE, grouped query attention, pre-norm vs post-norm y los modelos encoder-only (BERT), decoder-only (GPT) y encoder-decoder (T5). |
| [11:10](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=670s) | **Recap: LLMs, mixture of experts y sampling** | Se recuerda qué es un LLM, cómo funciona mixture of experts y cómo la temperatura controla el sampling del próximo token. |
| [15:00](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=900s) | **Recap: scaling laws y entrenamiento eficiente** | Se repasan las scaling laws, la regla de 20 tokens por parámetro, flash attention y el paralelismo de datos y de modelo. |
| [20:51](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=1251s) | **Recap: pretraining, SFT y preference tuning** | Se resumen las tres etapas de entrenamiento de un LLM: pretraining, supervised fine-tuning y preference tuning. |
| [24:08](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=1448s) | **Recap: RL, reward models y reward hacking** | Se retoma el paralelo entre LLM y policy de RL, el modelo de Bradley-Terry y las restricciones para evitar reward hacking. |
| [29:33](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=1773s) | **Recap: modelos de razonamiento y GRPO** | Se explica cómo se entrena el razonamiento con chain of thought y por qué GRPO reemplaza a PPO al evitar el value model y usar rewards verificables. |
| [37:08](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=2228s) | **Extensiones de GRPO y sesgo de longitud** | Se explica el sesgo hacia respuestas largas e incorrectas por la normalización de GRPO y las variantes como Dr. GRPO y DAPO. |
| [38:43](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=2323s) | **Recap: RAG, tool calling y agentes** | Se repasa el pipeline de RAG con candidate retrieval y reranking, el tool calling en dos pasos y los flujos agénticos. |
| [44:30](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=2670s) | **Recap: evaluación y LLM as a judge** | Se repasan métricas como BLEU y ROUGE, el LLM as a judge con sus sesgos y los benchmarks actuales, además del alcance del examen final. |
| [48:39](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=2919s) | **Vision Transformers: transformers más allá del texto** | Se muestra cómo ViT divide la imagen en patches, usa el encoder con token CLS para clasificar y compite con las CNNs pese al bajo inductive bias. |
| [59:20](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=3560s) | **Modelos multimodales y otros usos del transformer** | Se explican las dos formas de combinar imagen y texto en un VLM y se mencionan otros dominios como diffusion transformers y recomendación. |
| [1:03:38](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=3818s) | **LLMs basados en diffusion: motivación** | Se plantea el límite de la generación autoregresiva, que no se puede paralelizar en inferencia, y el interés actual en modelos de texto con diffusion. |
| [1:08:34](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=4114s) | **Cómo funciona diffusion y masked diffusion** | Se explica la diffusion en imágenes (noise a imagen) y su adaptación a texto reemplazando el ruido por mask tokens en los masked diffusion models. |
| [1:20:17](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=4817s) | **Ventajas y estado actual de diffusion LLMs** | Se destacan la velocidad, el fill in the middle y el estado del rendimiento frente a los modelos autoregresivos, junto con las líneas de trabajo abiertas. |
| [1:23:30](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=5010s) | **Polinización cruzada entre imagen y texto** | Se muestran ejemplos de ideas compartidas entre modalidades: transformers en diffusion de imágenes, DeepSeek OCR y RoPE en 2D. |
| [1:28:21](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=5301s) | **Investigación abierta: optimizadores, normalización y datos** | Se discuten decisiones de diseño aún en debate (Muon, RMS norm, activaciones, MoE) y el problema del model collapse con datos generados por LLMs. |
| [1:34:51](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=5691s) | **Small language models y hardware especializado** | Se plantea la necesidad de modelos más baratos y eficientes (SLMs) y un hardware analógico que ejecute attention como efecto de su física. |
| [1:39:44](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=5984s) | **Casos de uso actuales y futuro de los agentes** | Se repasan usos en coding, asistencia general, creatividad y aprendizaje, y desafíos como seguridad en browsers, confiabilidad, aprendizaje continuo y alucinaciones. |
| [1:47:52](https://www.youtube.com/watch?v=Q86qzJ1K1Ss&t=6472s) | **Recursos para mantenerse al día y cierre** | Se recomiendan arXiv, conferencias, código de papers, YouTube y blogs, y se despiden agradeciendo al curso. |
