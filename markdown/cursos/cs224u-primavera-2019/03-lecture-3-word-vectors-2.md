# Lecture 3  – Word Vectors 2

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 3 de 15 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=nH4rn3X8i0c)

## Resumen

La clase continúa el tema de modelos de espacio vectorial para word vectors, con foco en la reducción de dimensionalidad. Se revisan reweightings como PMI, PPMI y TF-IDF, la comparación de vectores con métricas de distancia, subword information, visualización con t-SNE, y los métodos LSA, autoencoders y GloVe. También se dan anuncios logísticos sobre la homework 1, el bake-off y los notebooks.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Vector space models, Pointwise mutual information (PMI), Positive PMI (PPMI), TF-IDF, Observed over expected, Distancias métricas y desigualdad triangular, Subword information con n-gramas de caracteres, t-SNE, Latent Semantic Analysis (truncated SVD), Autoencoders, GloVe, Retrofitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=5s) | **Plan y ritmo de la clase** | El profesor presenta la agenda de la clase sobre reducción de dimensionalidad y cómo organizar el tiempo para el trabajo práctico de la semana. |
| [01:43](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=103s) | **Charlas invitadas del equipo docente** | Se anuncian charlas de miembros del equipo docente sobre lifelong learning, métricas, representaciones contextuales, data augmentation e interpretabilidad de modelos. |
| [04:25](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=265s) | **Sesión de Python, NumPy y PyTorch** | Se menciona la sesión sobre Python y Jupyter Notebooks ya grabada y la futura sesión sobre NumPy y PyTorch como framework recomendado. |
| [05:27](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=327s) | **Rol de los notebooks en el curso** | Se explica que los notebooks complementan la clase como guía para responder preguntas propias mediante código, sin que sea un requisito de lectura línea por línea. |
| [07:04](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=424s) | **Tests con PyTest y gradient checking** | Se recomienda usar PyTest para verificar el entorno y se presenta la herramienta de gradient checking para validar implementaciones de backprop en NumPy. |
| [08:40](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=520s) | **Homework 1: PMI como baseline** | Se explica por qué PMI debe ser la primera fila de la tabla de resultados y cómo los siguientes ejercicios exploran LSA y GloVe. |
| [10:15](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=615s) | **Interpretabilidad de matrices word-by-word** | Se discute qué significan las columnas y la ventana de co-ocurrencia, y se sostiene que la intuición se construye usando VSM.neighbors y comparando matrices. |
| [12:25](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=745s) | **Reglas del bake-off y retrofitting** | Se aclara que no se pueden usar vectores externos como GloVe, BERT o ELMo en el bake-off, se discute la excepción del retrofitting y se corrige la función distfunc. |
| [19:24](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=1164s) | **Implementaciones de modelos: NumPy, Torch y TensorFlow** | Se describen las tres familias de modelos del repositorio y se justifica por qué se prefiere la versión de PyTorch, mientras que la de árboles aparece sólo en PyTorch. |
| [21:35](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=1295s) | **Repaso de comparación de vectores y métricas** | Se recapitulan métodos geométricos, de matching y probabilísticos, y se explica por qué el coseno tal como se definió no cumple la desigualdad triangular. |
| [26:54](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=1614s) | **Reweighting y observed over expected** | Se introduce la idea de amplificar celdas según lo esperado dado fila y columna, con un ejemplo de toy space sobre 'keep tabs'. |
| [32:15](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=1935s) | **PMI y PPMI** | Se presenta PMI como observed over expected en escala logarítmica, sus problemas con conteos pequeños y ceros, y la justificación de PPMI. |
| [36:31](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=2191s) | **TF-IDF y su comportamiento en matrices densas** | Se explica term frequency, inverse document frequency y su producto, y por qué TF-IDF resulta problemático en matrices word-by-word densas. |
| [39:42](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=2382s) | **Otros reweightings y distribuciones de valores** | Se mencionan el t-test y variantes de TF-IDF, y se comparan las distribuciones y correlaciones de los valores resultantes frente a los conteos crudos. |
| [46:01](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=2761s) | **Generalizaciones sobre reweighting y ejemplo con 'bad'** | Se resumen las ideas comunes de los reweightings y se muestra cómo PPMI cambia los vecinos de 'bad' hacia palabras de sentimiento coherente. |
| [48:05](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=2885s) | **Subword information con n-gramas de caracteres** | Se explica cómo construir vectores de palabras sumando n-gramas de caracteres para capturar morfología y manejar palabras fuera de vocabulario. |
| [52:46](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=3166s) | **Visualización de espacios con t-SNE** | Se presenta t-SNE como herramienta de visualización aproximada de espacios de alta dimensión y se muestran ejemplos de clusters semánticos y de sentimiento. |
| [58:29](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=3509s) | **LSA y truncated SVD** | Se explica la descomposición SVD y cómo LSA captura co-ocurrencia de segundo orden reduciendo dimensiones, con la dificultad de elegir k. |
| [1:06:56](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=4016s) | **Autoencoders para reducción de dimensionalidad** | Se presenta el autoencoder como cuello de botella que reconstruye la entrada, se comparan entradas crudas y tras LSA, y se muestran resultados preliminares. |
| [1:11:45](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=4305s) | **Introducción al modelo GloVe** | Se presenta GloVe como método que aprende vectores cuyo producto punto es proporcional a la probabilidad de co-ocurrencia, y se describe la implementación de mittens. |
| [1:14:25](https://www.youtube.com/watch?v=nH4rn3X8i0c&t=4465s) | **Objetivo de GloVe y relación con PMI** | Se deriva el objetivo de GloVe con sesgos y simetría de la matriz, mostrando que su núcleo coincide con la lógica de PMI aunque combine reweighting y reducción. |
