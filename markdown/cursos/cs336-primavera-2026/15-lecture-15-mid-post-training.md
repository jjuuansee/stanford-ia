# Lecture 15: Mid/Post-Training

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 15 de 18 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=2oH6PWPrYFo)

## Resumen

Clase sobre mid/post-training para llegar de un modelo base tipo GPT-3 a algo similar a ChatGPT. Cubre SFT (datasets, formato, conocimiento, seguridad, cantidad de datos), la recolección de datos de preferencias con anotadores humanos o modelos, y los algoritmos de RLHF (PPO y DPO), además de los problemas de over-optimization y mode collapse.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** post-training, instruction following, SFT, FLAN, distillation, hallucination y tail knowledge, safety tuning, midtraining, RLHF, reward model, PPO, DPO, over-optimization, mode collapse

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2oH6PWPrYFo) | **Del modelo base a ChatGPT: post-training** | Se plantea por qué un modelo base como GPT-3 es limitado y cómo el post-training (SFT y RL) extrae el comportamiento de instruction following, con la salvedad de que los detalles de los labs son secretos. |
| [07:31](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=451s) | **Evolución de los datasets de SFT** | Recorrido por FLAN, Self-Instruct, Alpaca, Vicuna, Open Assistant, WizardLM, Tulu3 y los datos agénticos y de tool use como los de Nemotron. |
| [19:01](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=1141s) | **Estilo, longitud y cambios en los datos** | Se discute cómo el estilo y la longitud de las respuestas distorsionan las preferencias y los benchmarks sin mejorar las capacidades reales del modelo. |
| [22:08](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=1328s) | **Conocimiento, alucinaciones y rol del RL** | Entrenar con conocimiento que el modelo no tiene lo enseña a emitir hechos inventados, y por eso el RL ayuda a que el modelo aprenda qué sabe y qué no. |
| [28:24](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=1704s) | **Safety tuning con pocos ejemplos** | Se explica el balance entre violation rate y false refusal rate, cómo se mina WildChat para armar datos de seguridad y por qué bastan unos 500 ejemplos para mover al modelo. |
| [34:06](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=2046s) | **Preguntas sobre SFT y qué hay en el pretraining** | Resumen de que SFT extrae comportamientos ya presentes con pocos datos de calidad, y discusión sobre SFT versus RL. |
| [35:42](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=2142s) | **Midtraining: mezclar instruction tuning en pretraining** | El instruction tuning se mezcla en la fase de decay del pretraining, lo que borra la frontera con el post-training, y se comenta cómo se eligen las mezclas de datos mediante ablations. |
| [42:05](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=2525s) | **Introducción a RLHF: maximizar recompensa** | Se contrasta el generative modeling del pretraining y SFT con la lógica de RLHF, donde se optimiza una policy para maximizar un reward, y se explica por qué es más fácil juzgar que generar. |
| [46:22](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=2782s) | **Recolección de datos de preferencias** | Cómo se arma el pipeline de RLHF con ratings por pares, las guías de annotation de InstructGPT y Bard, y la evolución hacia anotadores expertos y mejor pagos. |
| [52:57](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=3177s) | **Sesgos y calidad de los anotadores** | Los demográficos y la expertise de los anotadores influyen en las opiniones y el comportamiento del modelo, y medir su calidad es difícil. |
| [58:49](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=3529s) | **Anotación con modelos y feedback sintético** | Los LLMs anotan bien y mucho más barato (UltraFeedback, Zephyr, Tulu3, Constitutional AI), aunque heredan sesgos como el de length. |
| [1:05:38](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=3938s) | **De PPO a DPO** | Se plantea el objetivo de RLHF con KL, se resume la progresión policy gradient, TRPO y PPO, y se deriva DPO a partir de la solución cerrada de la policy óptima. |
| [1:16:37](https://www.youtube.com/watch?v=2oH6PWPrYFo&t=4597s) | **Problemas de RLHF y transición a RLVR** | Se tratan over-optimization del reward model, mode collapse, falta de calibración y se anticipa GRPO y RLVR para la próxima clase. |
