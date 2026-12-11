# Lecture 11:  Scaling Laws

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 11 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=vTfEyOyzV9E)

## Resumen

Clase de CS336 sobre cómo se escalan modelos de lenguaje en la práctica, más allá de Chinchilla. Se comparan las estrategias de MiniCPM (muP y learning rate WSD) y DeepSeek (ajustar scaling laws de learning rate y batch size), se revisan scaling laws recientes de modelos open-source (MoE, arquitecturas), y se cubren optimizadores como Muon y la derivación de muP.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** muP, learning rate WSD (warmup-stable-decay), batch size crítico, scaling law de hiperparámetros, IsoFLOPs / Chinchilla, sparsity en MoE, Muon, Newton-Schulz, Chinchilla ratio, feature learning, fan-in / fan-out, weight decay

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vTfEyOyzV9E) | **Introducción: escalado más allá de Chinchilla** | Se plantea el plan de la clase: scaling laws en modelos open-source reales, y hiperparámetros sensibles a la escala como inicialización, learning rate y batch size. |
| [03:12](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=192s) | **MiniCPM: muP para estabilizar el learning rate** | Se presenta MiniCPM y su uso de muP con escalados de embeddings, residuales, inicialización y learning rates por tensor, logrando un learning rate óptimo estable entre tamaños. |
| [08:00](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=480s) | **Batch size óptimo como ley de potencias** | El batch size óptimo sigue una ley de potencias respecto del loss objetivo, al estilo del critical batch size de Kaplan. |
| [10:03](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=603s) | **Learning rate WSD y réplica de Chinchilla** | El schedule warmup-stable-decay evita reentrenar desde cero en cada budget de datos y permite replicar análisis tipo Chinchilla de forma barata. |
| [16:00](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=960s) | **DeepSeek: ajustar scaling laws de hiperparámetros** | DeepSeek hace grid searches de learning rate y batch size a distintas escalas y ajusta leyes de potencia, además de replicar Chinchilla con IsoFLOPs y predecir bien sus modelos finales. |
| [22:30](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=1350s) | **Scaling en Qwen, Kimi, Hunyuan y MiniMax** | Se repasan los scaling laws de modelos recientes: sparsity en MoE, relación loss–accuracy en LLaMA 3 y comparación de arquitecturas lineales, softmax e híbridas. |
| [29:26](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=1766s) | **Pregunta: scaling y post-training** | Se discute que todavía no hay una forma sólida de integrar el post-training en los scaling laws de pre-entrenamiento. |
| [30:31](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=1831s) | **StepFun: scaling de learning rate y batch size** | Un estudio con grids de alta resolución muestra que el batch size óptimo depende principalmente de la cantidad de datos, y que el learning rate baja con el tamaño del modelo. |
| [39:35](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=2375s) | **Debate: usar scaling laws ajenos o rehacerlos** | Se discute cuándo conviene adoptar leyes publicadas y cuándo repetir los experimentos, remarcando que el scaling tiene mucho de intuición. |
| [41:43](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=2503s) | **Optimizadores a escala: Muon vs Adam** | Se analiza cómo las ganancias de Muon en pequeña escala se achican con el compute, la importancia del Chinchilla ratio, y los fallos de scaling inesperados. |
| [49:40](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=2980s) | **Cómo funciona Muon y Kimi K2** | Muon ortogonaliza la actualización de parámetros matriciales con Newton-Schulz, y Kimi K2 demostró que se puede entrenar un modelo grande con él. |
| [54:52](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=3292s) | **Preguntas sobre Muon e interacción de hiperparámetros** | Se aclara que Newton-Schulz evita el costo del SVD, y se habla de tunear learning rate primero por ser lo más sensible. |
| [57:27](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=3447s) | **muP: objetivo y evidencia empírica** | Se plantea el objetivo de un learning rate óptimo invariante al ancho, y se muestran resultados de Cerebras-GPT con scaling laws más estables. |
| [1:00:36](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=3636s) | **Derivación de muP: activaciones y feature learning** | Se deriva la inicialización a partir de dos invariantes, activaciones de tamaño constante y cambio O(1) tras un paso, y se obtienen reglas con fan-in y fan-out. |
| [1:12:38](https://www.youtube.com/watch?v=vTfEyOyzV9E&t=4358s) | **muP en la práctica y cierre** | Se revisan stress tests de muP (qué lo rompe, como el weight decay desacoplado) y se concluye que el scaling en la práctica es más arte que ciencia. |
