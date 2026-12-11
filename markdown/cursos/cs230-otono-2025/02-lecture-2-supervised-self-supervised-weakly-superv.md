# Lecture 2: Supervised, Self-Supervised, & Weakly Supervised Learning

**CS230 — Deep Learning (Otoño 2025)** · Clase 2 de 9 · 1 h 39 min · [Ver en YouTube](https://www.youtube.com/watch?v=DNCn1BpCAUY)

## Resumen

Clase de Kian Katanforoosh (CS230) que repasa neuronas y redes y recorre casos de estudio de proyectos supervisados: clasificación día/noche, detección de trigger word y verificación/identificación facial con triplet loss. Después introduce self-supervised learning (SimCLR, next token prediction) y weakly supervised learning, con embeddings compartidos entre modalidades como ImageBind.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Arquitectura y parámetros, Gradient descent y loss function, One-hot y multi-hot, Capacidad del modelo y overfitting, Feature learning vs feature engineering, Encoding vs embedding, Estrategia de labeling, Triplet loss, K-Nearest neighbors y K-Means, Contrastive learning (SimCLR), Next token prediction, Weakly supervised learning y embeddings multimodales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DNCn1BpCAUY) | **Presentación y agenda de la clase** | Kian se presenta, cuenta el enfoque industrial de las clases presenciales y adelanta los temas del curso y la estructura de la clase. |
| [03:14](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=194s) | **Repaso: aprendizaje supervisado y componentes** | Se repasa el setup de entrada, arquitectura y parámetros, loss function y gradient descent, y qué elementos pueden variar (inputs, outputs, arquitectura, loss). |
| [08:59](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=539s) | **Neuronas, multiclase y one-hot labels** | Se muestra la neurona como regresión logística y cómo extenderla a varios animales con más neuronas de salida y labels one-hot o multi-hot. |
| [13:09](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=789s) | **Capacidad, notación y qué aprenden las capas** | Se explica la notación de capas, la capacidad frente al tamaño del dataset y cómo las primeras capas codifican bordes y las profundas rasgos faciales complejos. |
| [17:25](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=1045s) | **Feature learning, encodings y embeddings** | Se contrasta feature engineering con feature learning end-to-end y se distingue encoding de embedding. |
| [18:29](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=1109s) | **Caso 1: clasificación día/noche** | Se discute cómo definir la tarea, qué datos juntar, casos difíciles, resolución (64x64x3 usando humanos como proxy), salida sigmoid y binary cross-entropy. |
| [34:03](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=2043s) | **Caso 2: trigger word detection y datos** | Se plantea la cascada de modelos de un asistente virtual, la diversidad de datos (acentos, edad, ruido) y un experimento humano sobre esquemas de labeling. |
| [46:48](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=2808s) | **Labeling secuencial y síntesis de datos** | Se detalla el etiquetado por time step, la generación sintética con ruido de fondo, palabras positivas y negativas, y la búsqueda de arquitectura con ayuda de expertos. |
| [55:08](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=3308s) | **Caso 3: face verification con encodings** | Se plantea verificar ID de estudiantes, por qué falla la comparación de píxeles y cómo usar encodings de una red entrenada con un umbral de distancia. |
| [1:05:13](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=3913s) | **Triplet loss y diseño de la loss function** | Se construyen triplets anchor/positive/negative, se vota qué distancia minimizar y se presenta FaceNet. |
| [1:12:47](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=4367s) | **Face identification y clustering** | Se extiende el encoder a identificación con K-Nearest neighbors y a face clustering con K-Means. |
| [1:20:39](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=4839s) | **Self-supervised learning y contrastive (SimCLR)** | Se pasa de supervisado a self-supervised, usando data augmentation para crear pares positivos sin labels. |
| [1:26:57](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=5217s) | **Next token prediction y comportamientos emergentes** | Se ven ejemplos de predicción de la próxima palabra y qué capacidades emergentes (hechos, razonamiento) aparecen a escala. |
| [1:32:48](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=5568s) | **Self-supervision en otras modalidades** | Se discuten audio, video y biología con enmascaramiento de partes de la entrada para predecirlas. |
| [1:34:25](https://www.youtube.com/watch?v=DNCn1BpCAUY&t=5665s) | **Weakly supervised y embeddings multimodales** | Se explican los pares naturales entre modalidades y ImageBind, con texto como pivote de un espacio compartido, y se cierra la clase. |
