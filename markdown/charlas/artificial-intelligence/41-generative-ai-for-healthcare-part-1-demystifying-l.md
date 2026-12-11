# Generative AI for Healthcare (Part 1): Demystifying Large Language Models

**Artificial Intelligence** · Clase 41 de 58 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=eLAq8yzvu8Q)

## Resumen

Clase introductoria para profesionales de la salud sobre qué es un modelo de lenguaje grande (LLM) y cómo funciona: desde la historia de la IA en medicina, pasando por tokens, embeddings y self-attention, hasta el preentrenamiento, el post-entrenamiento y las leyes de escalado. Los presentadores explican que el objetivo es entender los fundamentos antes de aprender a hacer prompting.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Tokenización, Embeddings estáticos y contextuales, Similitud coseno, Self-attention, Temperatura y muestreo del siguiente token, Pérdida (loss) y gradient descent, Backpropagation, Leyes de escalado (scaling laws), Supervised fine-tuning e instruction tuning, RLHF y reward model, Test-time compute y modelos de razonamiento, Benchmark ARC-AGI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eLAq8yzvu8Q) | **Presentación, objetivos y advertencias del curso** | Los presentadores se presentan, declaran conflictos de interés y aclaran que la charla es una visión general simplificada pensada para clínicos. |
| [02:45](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=165s) | **Por qué el prompting es difícil para clínicos** | Se explican tres obstáculos: la literatura técnica es densa, faltan recursos adecuados para salud y el ritmo de publicaciones sobre IA es enorme. |
| [06:57](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=417s) | **Las tres épocas de la IA en salud** | Se presenta el marco de Google (sistemas basados en reglas, machine learning y LLMs) y se explica por qué cada época tiene entradas, salidas y usos distintos. |
| [08:31](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=511s) | **Época 1: IA basada en reglas** | Se describen sistemas con lógica if-then como Clippy, TurboTax y las alertas de sistemas de decisión clínica en las EHR. |
| [10:04](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=604s) | **Época 2: machine learning y deep learning** | Se explica el aprendizaje supervisado a partir de grandes datasets etiquetados, con ejemplos como ECG, detección de sepsis y radiología, y el problema de la caja negra. |
| [13:38](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=818s) | **Época 3: IA generativa y LLMs en salud** | Se caracterizan los modelos generativos de propósito general, multimodales y preentrenados, con aplicaciones como búsqueda clínica, resúmenes de historia clínica y dictado ambiental. |
| [16:47](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1007s) | **Del asistente de voz al LLM: qué cambió** | Se comparan asistentes como Siri o Alexa con los LLMs actuales y se plantea la pregunta de qué hay dentro de la caja negra. |
| [18:20](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1100s) | **Tokenización y embeddings estáticos** | El prompt se divide en tokens y cada token se convierte en un vector de alta dimensión aprendido durante el entrenamiento. |
| [22:34](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1354s) | **Geometría del significado: similitud coseno y analogías** | Con ejemplos de gato, perro y humano, y de word2vec (rey, reina, hombre, mujer), se muestra cómo las relaciones semánticas aparecen como direcciones en el espacio vectorial. |
| [27:14](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1634s) | **Embeddings aprendidos y self-attention** | Los embeddings estáticos se ajustan en el preentrenamiento y self-attention los transforma en embeddings contextuales según la oración completa. |
| [29:18](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1758s) | **Predicción del siguiente token y temperatura** | El modelo produce una distribución de probabilidad sobre los próximos tokens, y la temperatura controla qué tan conservador o creativo es el resultado. |
| [30:52](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=1852s) | **Generación token a token y razonamiento paso a paso** | Cada token generado se agrega al contexto, por lo que el modelo 'piensa hablando' y conviene pedirle que razone por pasos, base de chain of thought. |
| [35:00](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2100s) | **Historia del entrenamiento: Transformer y GPT-1** | Se repasa el paper 'Attention is all you need' y el primer GPT de OpenAI, con 117 millones de parámetros entrenado con libros. |
| [36:34](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2194s) | **Entrenamiento: loss, backpropagation y GPT-2** | Se explica el ciclo de cálculo de pérdida, backpropagation y gradient descent con un ejemplo clínico, y se muestra la evolución de GPT-1 a GPT-2 probado localmente. |
| [40:48](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2448s) | **Scaling laws y GPT-3** | Se presenta el paper de scaling laws (cómputo, datos y parámetros escalan en conjunto) y cómo GPT-3 llevó esa idea a 175 mil millones de parámetros. |
| [43:24](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2604s) | **De GPT-3 a ChatGPT: el salto del post-entrenamiento** | Se muestra que la mejora de GPT-3.5 viene sobre todo de supervised fine-tuning, instruction tuning y RLHF, no de más escala, con ejemplo de antibióticos para neumonía. |
| [48:00](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2880s) | **Revisores humanos, reward model y LM as judge** | Se explica cómo se rankean respuestas por humanos, luego se entrena un reward model y finalmente otros LLMs evalúan según principios tipo constitución. |
| [49:33](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=2973s) | **Tres leyes de escalado y test-time compute** | Se describe la transición del preentrenamiento, que se acerca a su límite por falta de datos, al post-entrenamiento y al escalado de cómputo en inferencia con modelos de razonamiento. |
| [52:38](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=3158s) | **Benchmark ARC-AGI frente a la memorización** | Se explica por qué los benchmarks tradicionales pueden estar contaminados por datos de entrenamiento y cómo ARC-AGI, con tareas inéditas, muestra el salto de los modelos de razonamiento. |
| [53:40](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=3220s) | **AGI y la dirección de la industria** | Se discute si ya se llegó a la inteligencia artificial general, el consenso de que todavía no, y el giro de la industria hacia escalar el razonamiento en inferencia. |
| [54:42](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=3282s) | **Qué es físicamente un LLM: datos comprimidos en pesos** | Se estima que un modelo como GPT-4 comprime unos 100 billones de GB de datos en unos 3,5 TB de parámetros, con un costo de entrenamiento de unos 100 millones de dólares. |
| [57:50](https://www.youtube.com/watch?v=eLAq8yzvu8Q&t=3470s) | **Cierre y anticipo de la parte 2** | Se resume que un LLM es una representación comprimida del conocimiento humano y se anuncia que la próxima clase tratará prompting basado en evidencia. |
