# Lecture 1: Course Overview and AI Foundations

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 1 de 20 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=yaLEGZuIIgE)

## Resumen

Primera clase de CS221 de Stanford. Percy Liang define qué es la IA a partir de cuatro ingredientes (perceive, reason, act, learn) bajo restricciones de recursos, repasa la historia de la IA en tres corrientes (simbólica, neuronal y estadística) y presenta los cambios del curso. Cierra con una introducción práctica a tensors en NumPy y einops.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** perceive, reason, act, learn, Resource constraints, Alignment, Turing test, AI winters, Symbolic, neural y statistical AI, Foundation models, Tensors, Broadcasting, einsum, einops reduce y rearrange, Executable lectures

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yaLEGZuIIgE) | **Bienvenida y la pregunta: ¿qué es la IA?** | Percy Liang presenta el curso, los cambios de este año y ejemplos de IA actuales como asistentes, autos autónomos y modelos que compiten en matemática. |
| [01:40](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=100s) | **Los cuatro ingredientes de la inteligencia** | Se descompone la inteligencia en perceive, reason, act y learn, con ejemplos de autos autónomos y de los métodos que se verán en el curso. |
| [06:30](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=390s) | **Restricciones de cómputo e información** | Todo agente opera con cómputo, memoria e información limitados, y por eso se necesitan algoritmos sofisticados. |
| [08:03](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=483s) | **Objetivos del desarrollador y alineación** | Se habla de los valores que codifica un agente, del alignment y de la misalignment entre lo que quiere el desarrollador y lo que hace la IA. |
| [09:41](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=581s) | **Impacto social de la IA** | Privacidad, copyright, empleo, desigualdad y geopolítica, y la dificultad de definir los valores de «nosotros» como sociedad. |
| [12:19](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=739s) | **Filosofía del curso y cambios 2025** | Fundamentos atemporales y learning by doing; el curso pasa a ser tensor-native con NumPy y PyTorch, se elimina CSP y se agrega impacto social. |
| [15:31](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=931s) | **Lecturas ejecutables** | Las clases son programas que se ejecutan paso a paso, con estructura jerárquica y semántica precisa, publicados en un repo de GitHub. |
| [17:42](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1062s) | **Test de Turing y taller de Dartmouth** | El imitation game de Turing como medida objetiva de la inteligencia y el origen del término inteligencia artificial en 1956. |
| [20:53](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1253s) | **Optimismo de los 50 y primer invierno** | Programas de checkers y demostración de teoremas, el ejemplo de traducción automática y los límites de cómputo y conocimiento que llevaron al primer AI winter. |
| [24:33](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1473s) | **Sistemas expertos y segundo invierno** | Los expert systems basados en reglas aportaron conocimiento y aplicaciones reales, pero no manejaban incertidumbre ni escalaban, lo que causó el segundo invierno. |
| [26:20](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1580s) | **Historia de la IA neuronal** | Desde McCulloch-Pitts, el perceptrón y el libro de Minsky y Papert hasta backpropagation, ConvNets, AlexNet, AlphaGo y el transformer. |
| [29:56](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1796s) | **IA estadística y raíces matemáticas** | Regresión lineal, SGD, MDPs y la era del machine learning estadístico con Bayesian networks y SVMs. |
| [32:02](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=1922s) | **Foundation models, LLMs y reasoning** | Pre-trained language models, escalado de LLMs, modelos de reasoning que producen thoughts y la industrialización de la IA con menos apertura. |
| [35:47](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=2147s) | **Síntesis de las tres tradiciones** | Los debates entre paradigmas y cómo la IA combina la visión simbólica, las arquitecturas neuronales y el rigor estadístico. |
| [37:56](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=2276s) | **Tensors: rangos, shapes y creación** | Tensors como átomos del ML: escalares, vectores, matrices, slicing, constructores como zeros y randn, y ejemplos de datos, secuencias, imágenes y parámetros. |
| [45:26](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=2726s) | **Views y operaciones elementwise** | Transpose produce views sin copiar, y se ven operaciones elementwise y triu/tril para masking. |
| [47:35](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=2855s) | **Multiplicación de matrices y broadcasting** | Matmul, batching y broadcasting de un tensor de menor rango sobre uno de mayor rango, con preguntas de la audiencia. |
| [51:58](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=3118s) | **Eficiencia: Python vs NumPy** | Expresar el cómputo con operaciones de tensors es mucho más rápido y permite GPUs y sharding distribuido, a costa de legibilidad. |
| [54:38](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=3278s) | **einops: einsum con ejes nombrados** | Se muestra por qué transpose con índices negativos confunde y cómo einsum hace legible el bookkeeping de las dimensiones. |
| [1:00:32](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=3632s) | **einops reduce y rearrange** | Reduce sobre ejes con sum o max, y rearrange para separar y volver a unir dimensiones como los heads de un transformer. |
| [1:05:20](https://www.youtube.com/watch?v=yaLEGZuIIgE&t=3920s) | **Resumen sobre tensors** | Los tensors representan todo, conviene expresar el cómputo con ellos, einops mejora la legibilidad y requiere práctica. |
