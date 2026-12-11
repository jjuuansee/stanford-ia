# Lecture 2 – Word Vectors and Word Senses

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 2 de 22 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=kEMJRjEdNzM)

## Resumen

Clase de Stanford CS224N sobre word vectors: se repasan analogías y visualizaciones con GloVe y el modelo Word2Vec (skip-gram, negative sampling y optimización por SGD). Luego se presentan los métodos basados en conteo (SVD, GloVe), cómo evaluar los embeddings de forma intrínseca y extrínseca, y el problema de la polisemia.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** word vectors, analogías vectoriales, Word2Vec, skip-gram, negative sampling, softmax, stochastic gradient descent, mini-batch, co-occurrence matrix, SVD / LSA, GloVe, evaluación intrínseca vs extrínseca, polisemia, sparse coding

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kEMJRjEdNzM) | **Repaso de analogías con word vectors** | Se muestran ejemplos de analogías (king - man + woman, Australia:beer, tall:tallest) y los problemas de ambigüedad como el caso de Clinton. |
| [07:06](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=426s) | **Visualización PCA de embeddings y sus límites** | Se proyectan los vectores a 2D con PCA y se discute cuánta información se pierde en la proyección. |
| [10:26](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=626s) | **Plan de la clase y objetivos del curso** | Se anuncia lo que se verá (Word2Vec, optimización, conteos, evaluación y word senses) y el objetivo de poder leer papers sobre word vectors. |
| [12:36](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=756s) | **Repaso de Word2Vec y frecuencia de palabras** | Se explican las dos matrices de vectores (centro y contexto), la distribución de predicción con softmax y el efecto de las palabras muy frecuentes. |
| [18:24](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=1104s) | **Optimización: gradiente descendente** | Se explica el descenso por gradiente, el uso del gradiente de la función de costo y el rol del learning rate. |
| [22:08](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=1328s) | **SGD, mini-batches y actualizaciones sparse** | Se justifica el uso de stochastic gradient descent y mini-batches (potencias de dos por la GPU) y por qué las actualizaciones son dispersas. |
| [25:52](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=1552s) | **Dos matrices de vectores y variantes de Word2Vec** | Se explica por qué hay dos vectores por palabra y se comparan skip-gram con CBOW y el naive softmax. |
| [29:03](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=1743s) | **Negative sampling y función sigmoide** | Se reemplaza el softmax completo por regresiones logísticas binarias con muestras negativas y la distribución unigrama elevada a 3/4. |
| [33:52](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=2032s) | **Preguntas sobre normalización, ventana y entrenamiento** | Se aclara la constante Z, el tamaño de ventana como hiperparámetro, y el shuffling de datos entre epochs. |
| [38:42](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=2322s) | **Métodos basados en conteo y co-ocurrencia** | Se construye una matriz de co-ocurrencias palabra-palabra y se discuten sus problemas de tamaño y sparsity. |
| [41:55](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=2515s) | **Reducción de dimensionalidad con SVD y LSA** | Se describe la singular value decomposition, el truncamiento a k dimensiones y la técnica LSA usada en recuperación de información. |
| [46:17](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=2777s) | **Doug Rohde y transformaciones de conteos** | Se muestra cómo ajustar los conteos (log, ceiling, correlaciones de Pearson) produce espacios con direcciones semánticas lineales. |
| [51:04](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=3064s) | **Motivación de GloVe: unir conteos y predicción** | Se presentan las dos escuelas (conteo y predicción) y la idea de combinar sus ventajas en un mismo modelo. |
| [53:13](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=3193s) | **Ratios de co-ocurrencia y objetivo de GloVe** | Se usa el ejemplo ice/steam para mostrar cómo los ratios codifican significado y se presenta la función objetivo con sesgos y función de peso. |
| [57:36](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=3456s) | **Evaluación intrínseca, extrínseca y analogías** | Se comparan evaluaciones intrínsecas y extrínsecas, el uso de distancia coseno en analogías y el dataset de Mikolov con resultados de GloVe. |
| [1:03:25](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=3805s) | **Dimensionalidad, ventana y tamaño del corpus** | Se muestra cómo afectan a la performance la dimensión de los vectores, el tamaño de la ventana y la cantidad de texto de entrenamiento. |
| [1:05:00](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=3900s) | **Trabajos recientes: dimensionalidad y bias-variance** | Se presenta un paper que muestra que aumentar mucho la dimensionalidad no degrada el rendimiento, y el efecto de entrenar más tiempo. |
| [1:08:12](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=4092s) | **Corpus de entrenamiento: Wikipedia vs noticias** | Se comparan los corpus usados y por qué Wikipedia, con texto expositivo, genera mejores vectores que las noticias. |
| [1:10:20](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=4220s) | **Similitud humana y WordSim-353** | Se evalúa la correlación entre distancias en el espacio y juicios de similitud dados por humanos. |
| [1:11:52](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=4312s) | **Polisemia, sentidos múltiples y superposición** | Se muestra el problema de palabras como pike o jaguar, el intento de crear múltiples sentidos y cómo sparse coding permite recuperar los sentidos a partir de un promedio. |
| [1:19:49](https://www.youtube.com/watch?v=kEMJRjEdNzM&t=4789s) | **Uso de embeddings en tareas extrínsecas** | Se muestra que agregar word vectors a sistemas como el reconocimiento de entidades nombradas mejora los resultados en casi cualquier tarea de NLP. |
