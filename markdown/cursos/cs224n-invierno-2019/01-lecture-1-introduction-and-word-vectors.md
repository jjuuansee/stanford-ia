# Lecture 1 – Introduction and Word Vectors

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 1 de 22 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=8rXD5-xhemo)

## Resumen

Primera clase del curso CS224N de Stanford sobre procesamiento de lenguaje natural con deep learning, que presenta la organización del curso y luego discute qué significa el significado de una palabra. El núcleo de la clase explica cómo representar palabras como vectores densos mediante semántica distribucional y el algoritmo word2vec, incluyendo la derivación del gradiente de su función objetivo. Cierra con una demo en notebook que muestra similitud entre palabras y analogías con vectores.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** word vectors, word2vec, semántica distribucional, one-hot vectors, WordNet, softmax, producto punto, función de verosimilitud (likelihood), descenso por gradiente, regla de la cadena, GloVe, analogías en espacios vectoriales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=8rXD5-xhemo&t=4s) | **Bienvenida y contexto del curso** | Se da la bienvenida, se comenta el crecimiento de la cantidad de alumnos y se presenta el curso como NLP with Deep Learning. |
| [02:47](https://www.youtube.com/watch?v=8rXD5-xhemo&t=167s) | **Objetivos, temario y cambios respecto a años previos** | Se explican los objetivos de enseñar deep learning moderno, aspectos de lenguaje humano y sistemas prácticos de NLP, junto con las novedades de este año. |
| [07:01](https://www.youtube.com/watch?v=8rXD5-xhemo&t=421s) | **Plan de tareas, PyTorch y GPUs** | Se describe el cronograma de cinco tareas, el uso de PyTorch en lugar de TensorFlow, la sección de repaso de Python y el cómputo en GPUs. |
| [09:42](https://www.youtube.com/watch?v=8rXD5-xhemo&t=582s) | **Proyecto final: QA con SQuAD o proyecto propio** | Se presentan las dos opciones de proyecto final, la default de question answering sobre SQuAD y la custom, junto con las reglas de equipos y colaboración. |
| [10:14](https://www.youtube.com/watch?v=8rXD5-xhemo&t=614s) | **El lenguaje humano como sistema de comunicación** | A partir de una viñeta de XKCD se argumenta que el lenguaje no es un sistema formal sino un proceso probabilístico de interpretación entre personas. |
| [13:52](https://www.youtube.com/watch?v=8rXD5-xhemo&t=832s) | **Lenguaje, conocimiento e inteligencia humana** | Se sostiene que el conocimiento humano circula por el lenguaje, comparando con orangutanes y mostrando cómo la escritura amplió la transmisión de conocimiento. |
| [20:49](https://www.youtube.com/watch?v=8rXD5-xhemo&t=1249s) | **Significado de palabras: denotación y diccionarios** | Se revisan las definiciones de significado y la semántica denotacional, junto con la idea de que los diccionarios explican las palabras con otras ideas. |
| [25:37](https://www.youtube.com/watch?v=8rXD5-xhemo&t=1537s) | **WordNet: uso práctico y limitaciones** | Se muestra cómo consultar WordNet con NLTK y se discuten sus problemas: falta de matices, incompletitud y ausencia de medidas de similitud parcial. |
| [27:11](https://www.youtube.com/watch?v=8rXD5-xhemo&t=1631s) | **Representaciones one-hot y sus problemas** | Se explica la representación localista de palabras, sus vectores one-hot, y por qué no capturan similitud (son ortogonales) y generan vectores enormes. |
| [32:26](https://www.youtube.com/watch?v=8rXD5-xhemo&t=1946s) | **Semántica distribucional y representaciones densas** | Se propone que el significado de una palabra se define por su contexto de uso, y se introducen vectores densos de dimensión baja aprendidos a partir de texto. |
| [36:40](https://www.youtube.com/watch?v=8rXD5-xhemo&t=2200s) | **Visualizando el espacio vectorial de palabras** | Se muestran proyecciones 2D de vectores de 100 dimensiones donde aparecen agrupamientos de países, verbos y formas morfológicas, con sus advertencias de distorsión. |
| [38:20](https://www.youtube.com/watch?v=8rXD5-xhemo&t=2300s) | **Dimensiones de los vectores y preguntas de la clase** | Se aclara que las dimensiones no tienen un significado fijo porque las aprende el algoritmo, y que lo relevante es la distancia entre vectores. |
| [40:27](https://www.youtube.com/watch?v=8rXD5-xhemo&t=2427s) | **Algoritmo word2vec: idea general** | Se presenta word2vec de Mikolov (2013) como un método simple y escalable que ajusta vectores iterativamente para predecir palabras de contexto dentro de una ventana. |
| [44:12](https://www.youtube.com/watch?v=8rXD5-xhemo&t=2652s) | **Función de verosimilitud y función objetivo** | Se define la verosimilitud del modelo sobre ventanas de contexto, se toma el log negativo promedio como objetivo a minimizar y se explica que los únicos parámetros son los vectores. |
| [49:02](https://www.youtube.com/watch?v=8rXD5-xhemo&t=2942s) | **Softmax y producto punto para predecir contexto** | Se explica cómo el producto punto mide similitud entre vectores y cómo la función softmax la convierte en una distribución de probabilidad sobre el vocabulario. |
| [53:23](https://www.youtube.com/watch?v=8rXD5-xhemo&t=3203s) | **Optimización por descenso de gradiente** | Se explica que los vectores se inicializan al azar y se actualizan moviéndose cuesta abajo en el espacio de parámetros, respondiendo preguntas sobre el proceso. |
| [58:17](https://www.youtube.com/watch?v=8rXD5-xhemo&t=3497s) | **Derivada del objetivo respecto de v_c** | Se calcula paso a paso el gradiente de la log-verosimilitud respecto del vector de palabra central usando la regla de la cadena, hasta llegar a la diferencia entre el contexto observado y el esperado. |
| [1:13:22](https://www.youtube.com/watch?v=8rXD5-xhemo&t=4402s) | **Demo en notebook: Gensim y vectores GloVe** | Se muestra en un notebook cómo cargar vectores preentrenados con Gensim y consultar palabras más similares, aclarando que GloVe es un método propio de Stanford. |
| [1:18:50](https://www.youtube.com/watch?v=8rXD5-xhemo&t=4730s) | **Analogías con vectores: king, queen y países** | Se muestran operaciones vectoriales como king − man + woman que devuelven queen, y analogías entre países y gentilicios, señalando que el modelo captura relaciones semánticas. |
