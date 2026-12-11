# Transformers in Language: The development of GPT Models, GPT3

**CS25 — Transformers United** · Clase 2 de 50 · 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=qGkzHFllWDY)

## Resumen

La clase de Stanford CS25 repasa la evolución de los modelos de lenguaje, desde RNN y LSTM hasta GPT-2 y GPT-3, y explica por qué el preentrenamiento no supervisado con Transformers funciona. Después muestra cómo la misma arquitectura sirve para imágenes (iGPT) y texto-imagen (DALL-E), y cierra con Codex, el modelo entrenado sobre código y evaluado con unit tests.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Modelos autorregresivos, Aprendizaje no supervisado (preentrenamiento), Fine-tuning downstream, Zero-shot y few-shot learning, Meta-learning en contexto, Scaling laws, iGPT: píxeles como secuencia, DALL-E: texto e imagen como secuencia, Codex y fine-tuning sobre código, HumanEval y pass@k, Unit tests como métrica funcional, Sampling y reranking

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qGkzHFllWDY) | **Evolución de los modelos de lenguaje hasta 2018** | Se muestran muestras de n-gram, RNN, LSTM y primeros Transformers autorregresivos, mostrando cómo mejora la coherencia del texto generado. |
| [02:14](https://www.youtube.com/watch?v=qGkzHFllWDY&t=134s) | **GPT-2 y el criterio de muestras elegidas** | Se explica la coherencia de GPT-2 en prompts inventados y se aclara que las muestras mostradas son las mejores de 10, juzgadas por humanos. |
| [04:19](https://www.youtube.com/watch?v=qGkzHFllWDY&t=259s) | **GPT-3: estilo, tamaño y scaling laws** | Se compara GPT-3 (175.000 millones de parámetros) con GPT-2 (1.500 millones) y se discute si las mejoras siguen las predicciones de las scaling laws. |
| [06:24](https://www.youtube.com/watch?v=qGkzHFllWDY&t=384s) | **Detección de noticias generadas por GPT-3** | Se presentan resultados donde los humanos no distinguen noticias reales de falsas generadas por GPT-3 al aumentar los parámetros, junto con preguntas sobre los prompts usados. |
| [08:28](https://www.youtube.com/watch?v=qGkzHFllWDY&t=508s) | **Motivación: aprendizaje no supervisado y modelos generativos** | Se argumenta por qué el lenguaje es buen dominio para aprendizaje no supervisado (internet como datos sin etiquetar) y por qué conviene usar modelos generativos autorregresivos, citando a Feynman y el análisis por síntesis. |
| [12:39](https://www.youtube.com/watch?v=qGkzHFllWDY&t=759s) | **Neurona de sentimiento y GPT-1 con fine-tuning** | Se describe cómo un LSTM entrenado solo para predecir el siguiente carácter de reseñas de Amazon aprendió una neurona de sentimiento, y cómo GPT-1 se adaptó a tareas downstream con una cabeza de clasificación. |
| [15:15](https://www.youtube.com/watch?v=qGkzHFllWDY&t=915s) | **GPT-2: tareas zero-shot como lenguaje natural** | Se muestran comprensión lectora, resumen con TLDR y traducción zero-shot, y cómo estas capacidades mejoran con la escala del modelo. |
| [17:55](https://www.youtube.com/watch?v=qGkzHFllWDY&t=1075s) | **GPT-3: meta-learning y few-shot en contexto** | Se explica el entrenamiento como meta-learning con un bucle interno de inferencia, y se muestran resultados few-shot en suma, resta y desencriptado de palabras con saltos de rendimiento al escalar el modelo. |
| [22:41](https://www.youtube.com/watch?v=qGkzHFllWDY&t=1361s) | **Transformers sobre imágenes: iGPT** | Se propone aplicar la misma arquitectura GPT a píxeles como si fueran palabras, con completados de imágenes y evaluación con linear probes en CIFAR. |
| [28:51](https://www.youtube.com/watch?v=qGkzHFllWDY&t=1731s) | **DALL-E: texto e imagen como una sola secuencia** | Se entrena un Transformer sobre la concatenación de caption e imagen, mostrando generación de imágenes desde texto y transformaciones zero-shot como colorear o agregar objetos. |
| [31:59](https://www.youtube.com/watch?v=qGkzHFllWDY&t=1919s) | **Codex: por qué entrenar modelos con código** | Se presentan tres motivos para entrenar con código: GPT-3 ya escribía Python sin mucho entrenamiento, el código tiene correctitud verificable y permite resolver problemas que el autor no puede resolver. |
| [33:35](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2015s) | **Benchmark HumanEval y sandbox de ejecución** | Se describe el dataset de 164 problemas escritos a mano con unit tests, y el uso de un sandbox para ejecutar código generado de forma segura. |
| [36:40](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2200s) | **Métrica pass@k y entrenamiento sobre GitHub** | Se define pass@k con un estimador insesgado basado en muestras, se describe el entrenamiento sobre 160 GB de código con tokens de espacios, y se muestran ejemplos de problemas fáciles y difíciles. |
| [39:49](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2389s) | **BLEU frente a la correctitud funcional** | Se muestra que BLEU no distingue bien soluciones correctas de incorrectas, lo que justifica usar unit tests como métrica. |
| [41:27](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2487s) | **Sampling, temperatura y reranking por significado** | Se analiza cómo la temperatura afecta pass@k, la efectividad de muestrear muchas soluciones y heurísticas para elegir una sin unit tests, como reordenar por significado en lugar de probabilidad. |
| [44:38](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2678s) | **Fine-tuning con problemas de funciones curadas** | Se describe un fine-tuning adicional con problemas de programación competitiva y proyectos con CI, donde se conocen entradas y salidas correctas para entrenar sobre soluciones confiables. |
| [46:13](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2773s) | **Resultados progresivos de Codex y limitaciones** | Se compara pass@1 de GPT-3, Codex, Codex con supervised fine-tuning y reranking con oráculo, y se mencionan limitaciones como el binding de variables y la composición de operaciones. |
| [47:46](https://www.youtube.com/watch?v=qGkzHFllWDY&t=2866s) | **Conclusiones y agradecimientos** | Se resumen cuatro puntos: el avance rápido del modelado de lenguaje, la universalidad del modelado autorregresivo, el código como fine-tuning de GPT-3 y la efectividad del sampling. |
