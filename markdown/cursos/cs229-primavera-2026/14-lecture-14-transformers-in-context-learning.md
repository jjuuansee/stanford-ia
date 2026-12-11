# Lecture 14: Transformers, In-Context Learning

**CS229 — Machine Learning (Primavera 2026)** · Clase 14 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=pwQ0l4hFCVI)

## Resumen

Primera clase del bloque de large language models: cubre tokenización con subwords, el modelado autoregresivo de secuencias de tokens con la regla de la cadena, generación con temperature y el entrenamiento por negative log likelihood. Después desarma la arquitectura Transformer: capas de attention (single-head y multi-head, con masking causal) alternadas con MLPs, y cierra con el costo computacional y de memoria en función de la longitud de secuencia.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** tokenización por subwords, Byte-Pair Encoding (BPE), modelo autoregresivo, regla de la cadena, embeddings, logits y softmax, temperature, negative log likelihood, queries, keys y values, masking causal, multi-head attention, complejidad cuadrática en T, flash attention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pwQ0l4hFCVI) | **Panorama de las clases sobre LLMs** | Se presenta la secuencia de lecturas sobre large language models, el lugar del reinforcement learning y la clase invitada sobre system ML, y se introducen los modelos autoregresivos desde GPT-3. |
| [01:38](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=98s) | **Tokenización: por qué subwords** | Se explica por qué ni caracteres ni palabras completas son buenas unidades, y cómo los subwords (ej. LLMefication, términos biomédicos) permiten reutilizar significado. |
| [05:00](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=300s) | **Vocabulario, IDs y BPE** | Se describe el vocabulario de tokens con IDs, el tokenizer propio de cada modelo y la idea greedy del algoritmo Byte-Pair Encoding. |
| [10:42](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=642s) | **Descomposición autoregresiva con la regla de la cadena** | Se muestra que modelar la distribución conjunta de secuencias directamente es inviable y se la factoriza en probabilidades condicionales, cada una con un softmax sobre el vocabulario. |
| [13:54](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=834s) | **Embeddings, transformer y logits de salida** | Se define el pipeline: tokens a embeddings (con row vectors y token de inicio), paso por el transformer y obtención de logits u_t cuyo softmax da la distribución del siguiente token. |
| [20:24](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=1224s) | **Preguntas sobre la notación y la causalidad** | Se aclaran dudas sobre la notación de u_t como función de las entradas, el significado de cada entrada del softmax y que cada salida solo depende de los tokens previos. |
| [26:17](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=1577s) | **Generación autoregresiva y prompts** | Se explica cómo se genera token por token realimentando la salida al modelo, y cómo se parte desde un prompt dado. |
| [29:00](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=1740s) | **Temperature y top-k sampling** | Con un ejemplo numérico se muestra cómo dividir los logits por tau afila o suaviza la distribución, y se menciona el muestreo top-k. |
| [36:00](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=2160s) | **Entrenamiento: negative log likelihood** | Se escribe la loss como suma de -log de la probabilidad del token observado en cada posición y se optimiza con SGD o Adam. |
| [39:06](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=2346s) | **Estructura del transformer: attention y MLP** | Se presenta la arquitectura de alto nivel como alternancia de capas de attention (que mezclan posiciones) y MLPs independientes por posición, entrenable end to end con autodiferenciación. |
| [43:17](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=2597s) | **Single-head attention: queries, keys y values** | Se definen las proyecciones WQ, WK y WV, la intuición de a qué posiciones prestar atención, y la salida como combinación de values ponderada por el softmax de los productos internos. |
| [53:23](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=3203s) | **Por qué attention y no un MLP gigante** | Se discute que un MLP gigante tendría demasiados parámetros y dependería de la longitud de secuencia, por lo que se busca un balance entre estructura y flexibilidad (se menciona también CNNs). |
| [58:11](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=3491s) | **Forma matricial y masking causal** | Se reescribe attention como softmax(QK^T/c)V y se agrega una máscara con menos infinito para impedir que cada posición vea el futuro. |
| [1:06:13](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=3973s) | **Multi-head attention** | Se explican múltiples heads en paralelo con distintos pesos, cuyas salidas se concatenan y se proyectan, y cuántas heads se usan en la práctica. |
| [1:12:20](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=4340s) | **Residuals y normalización** | Se menciona que el bloque real incluye normalización (RMSNorm) y conexiones residuales, con variantes pre-norm y post-norm. |
| [1:13:31](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=4411s) | **Costo en cómputo y memoria: flash attention** | Se analiza el costo cuadrático en la longitud de secuencia T, el problema del contexto largo, las variantes más eficientes y flash attention para reducir memoria. |
