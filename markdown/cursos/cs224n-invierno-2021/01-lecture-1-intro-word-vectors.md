# Lecture 1 - Intro & Word Vectors

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 1 de 23 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=rmVRLeJRkl4)

## Resumen

Primera clase de CS224N (Stanford, 2021), a cargo de Christopher Manning. Presenta los objetivos del curso y explica por qué el significado de las palabras puede representarse con vectores densos. Recorre la semántica distribucional, el algoritmo word2vec con su función objetivo y el cálculo de gradientes, y cierra con demos de similitud y analogías y preguntas del público.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** word embeddings, semántica distribucional, representación one-hot, word2vec (skip-gram), función objetivo y log-likelihood, softmax y producto punto, gradiente descendente, WordNet y semántica denotacional, analogías vectoriales, few-shot prompting, negative sampling, dos vectores por palabra (centro y contexto)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rmVRLeJRkl4) | **Bienvenida, objetivos y logística del curso** | Manning presenta el curso CS224N, sus tres objetivos (fundamentos, lingüística y construcción de sistemas en PyTorch) y el plan de la clase. |
| [03:14](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=194s) | **Lenguaje como sistema social y su historia** | Se discute el lenguaje como sistema construido por personas y cambiante, con ejemplos de ambigüedad y su aparición reciente en la evolución humana. |
| [08:34](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=514s) | **Avances recientes: traducción automática y GPT-3** | Se muestran ejemplos de traducción automática de calidad razonable y se presenta GPT-3 como paso hacia modelos universales preentrenados. |
| [12:17](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=737s) | **Few-shot prompting y traducción a SQL** | Se explica cómo dar algunos ejemplos en el prompt le permite a GPT-3 realizar tareas nuevas, como convertir lenguaje natural en consultas SQL. |
| [14:20](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=860s) | **Significado de palabras y WordNet** | Se contrasta la semántica denotacional con los recursos tradicionales como WordNet y sus limitaciones de cobertura y matices. |
| [17:33](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=1053s) | **Límites de los símbolos discretos (one-hot)** | Las palabras como vectores one-hot son ortogonales entre sí, por lo que no capturan similitud, y el vocabulario vuelve esos vectores enormes. |
| [20:11](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=1211s) | **Semántica distribucional y word embeddings** | Se define el significado de una palabra por su contexto (Firth, 'you shall know a word by the company it keeps') y se introducen los vectores densos llamados embeddings, además de la distinción entre types y tokens. |
| [24:28](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=1468s) | **Visualización de embeddings en 2D** | Se muestran proyecciones bidimensionales de los embeddings aprendidos, donde aparecen agrupados países, nacionalidades y verbos. |
| [27:34](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=1654s) | **Word2vec: corpus, ventana y predicción de contexto** | Se presenta word2vec (Mikolov et al., 2013) como modelo que predice palabras de contexto dentro de una ventana alrededor de una palabra central. |
| [31:13](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=1873s) | **Función objetivo y log-likelihood** | Se formaliza la verosimilitud del corpus, se pasa a log-likelihood promedio y se minimiza la función de costo negativa. |
| [33:22](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=2002s) | **Softmax y producto punto como probabilidad** | Se usa el producto punto de dos vectores como medida de similitud y se lo convierte en distribución de probabilidad con softmax. |
| [38:12](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=2292s) | **Derivación del gradiente de word2vec** | Se calcula paso a paso la derivada parcial de la log-probabilidad respecto del vector central con la regla de la cadena, llegando a la forma observado menos esperado. |
| [56:33](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=3393s) | **Demo: similitud de palabras con GloVe** | En un notebook con vectores GloVe de 100 dimensiones se consultan palabras más similares a croissant, USA y banana. |
| [59:47](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=3587s) | **Analogías con vectores de palabras** | Se muestra que la aritmética vectorial (king - man + woman ≈ queen) funciona en varios casos de analogías semánticas y sintácticas, con sus limitaciones. |
| [1:05:07](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=3907s) | **Preguntas: dos vectores por palabra y polisemia** | Se explica por qué cada palabra tiene un vector central y otro de contexto que luego se promedian, y se responde sobre cómo tratar palabras con múltiples significados. |
| [1:12:43](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=4363s) | **Preguntas: alcance del curso y speech** | Se aclara que el curso se enfoca en texto y que el reconocimiento de voz y los sistemas de diálogo se ven en CS224S. |
| [1:15:52](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=4552s) | **Preguntas: antónimos, palabras funcionales y skip-gram** | Se explica que word2vec no captura bien antónimos ni sentimiento, que las palabras funcionales son difíciles de representar y que skip-gram con negative sampling es más eficiente que el softmax ingenuo. |
| [1:22:15](https://www.youtube.com/watch?v=rmVRLeJRkl4&t=4935s) | **Inicialización aleatoria y gradiente descendente** | Se resume el proceso de entrenamiento: vectores inicializados al azar y actualizados iterativamente con gradientes hasta que emergen representaciones de significado. |
