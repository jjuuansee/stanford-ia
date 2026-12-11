# Lecture 1 - Intro and Word Vectors

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 1 de 23 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=DzpHeXVSC5I)

## Resumen

Christopher Manning abre el curso CS224N (primavera 2024) con la logística, los objetivos y las políticas de evaluación, y después introduce el significado de las palabras, desde WordNet hasta los word vectors. La parte técnica de la clase explica word2vec: la función objetivo, el softmax y cómo se optimizan los vectores con gradiente descendente.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** word vectors, embeddings, word2vec, hipótesis distribucional, one-hot vectors, WordNet, softmax, negative log likelihood, gradiente descendente, regla de la cadena, GPT-2, foundation models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DzpHeXVSC5I) | **Bienvenida y plan de la clase** | Se presenta el plan de la sesión: logística del curso, lenguaje y significado de las palabras, y el algoritmo word2vec. |
| [02:42](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=162s) | **Staff, Ed y primera tarea del curso** | Se presentan los TAs, el uso de Ed en lugar del email, la primera tarea y los tutoriales de Python y NumPy del viernes. |
| [06:58](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=418s) | **Evaluación, políticas y final project** | Se explican el peso de los assignments y del final project, las políticas de colaboración y de uso de IA, y cómo se asignan los mentores. |
| [11:40](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=700s) | **Lenguaje, inteligencia y comunicación humana** | Se discute el papel del lenguaje en la inteligencia humana, como herramienta de comunicación, de pensamiento y de escritura, y su carácter social y cambiante. |
| [17:25](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=1045s) | **Historia del NLP y traducción automática** | Se repasa la historia del NLP desde los años 50 y el salto que produjeron las redes neuronales en la traducción automática hacia 2014-2016. |
| [20:08](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=1208s) | **Búsqueda con redes neuronales y GPT-2** | Se muestra cómo los buscadores pasaron a responder preguntas con redes neuronales y cómo GPT-2 mostró la generación de texto fluido. |
| [24:26](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=1466s) | **ChatGPT, foundation models y generación de imágenes** | Se muestran asistentes que siguen instrucciones, modelos multimodales como foundation models y la generación de imágenes con DALL-E. |
| [28:35](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=1715s) | **Significado: denotacional, WordNet y one-hot** | Se comparan la semántica denotacional con los recursos tipo WordNet y las limitaciones de las representaciones one-hot, que no capturan similitud. |
| [34:59](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2099s) | **Semántica distribucional y espacios de embeddings** | Se introduce la hipótesis distribucional, los word vectors densos y cómo se visualizan y se interpretan en espacios de alta dimensión. |
| [41:17](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2477s) | **Preguntas sobre contexto y dimensionalidad** | Se responden preguntas sobre polisemia y un único embedding por palabra, la reducción de dimensionalidad con t-SNE, el tamaño de los vectores y su normalización. |
| [47:07](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2827s) | **Word2vec: corpus, ventana y probabilidades** | Se describe el algoritmo word2vec sobre un corpus, con una ventana de contexto fija y la probabilidad de que cada palabra de contexto aparezca cerca del centro. |
| [52:22](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=3142s) | **Función objetivo, parámetros y softmax** | Se deriva la función objetivo como negative log likelihood promedio, se definen los parámetros del modelo y se introduce el softmax sobre el producto punto. |
| [1:00:24](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=3624s) | **Dónde salen los vectores: gradiente descendente** | Se explica que los vectores se aprenden partiendo de valores aleatorios y minimizando la función objetivo con gradientes, y se calcula la cantidad de parámetros. |
| [1:04:33](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=3873s) | **Derivadas de la función objetivo** | Se calculan las derivadas parciales respecto del vector del centro, separando el logaritmo del numerador y del denominador del softmax. |
| [1:12:14](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=4334s) | **Regla de la cadena y observed minus expected** | Se aplica la regla de la cadena al denominador y el gradiente queda como observado menos el promedio esperado ponderado por probabilidad. |
| [1:19:24](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=4764s) | **Cierre y adelanto de la próxima clase** | Se cierra la clase señalando que las computadoras calculan estas derivadas automáticamente y se anuncia que el tema seguirá el jueves. |
