# Lecture 2 - Word Vectors and Language Models

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 2 de 23 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=nBor4jfWetQ)

## Resumen

La clase repasa optimización con gradient descent y SGD, y después se centra en word vectors: word2vec (skip-gram y negative sampling), métodos basados en conteo y GloVe. También cubre cómo evaluar los vectores, el problema de los word senses y una introducción a clasificadores neuronales de ventana para named entity recognition.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Gradient descent, Stochastic gradient descent y mini-batches, Word2vec (skip-gram y CBOW), Negative sampling, Distribución unigrama elevada a 3/4, Matriz de co-ocurrencias y SVD, GloVe y ratios de co-ocurrencia, Analogías con vectores, Evaluación intrínseca vs. extrínseca, Word senses y superposición, Clasificador de ventana para NER, Cross entropy loss

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nBor4jfWetQ) | **Plan de la clase y logística del curso** | Se presenta el plan de la clase y se dan novedades sobre la tarea 1, la sesión de repaso de Python, office hours y turnos por Calendly. |
| [03:14](https://www.youtube.com/watch?v=nBor4jfWetQ&t=194s) | **Gradient descent, SGD y mini-batches** | Se explica el descenso por gradiente con learning rate, por qué SGD con mini-batches funciona mejor en redes y la necesidad de inicializar los vectores con valores aleatorios. |
| [10:13](https://www.youtube.com/watch?v=nBor4jfWetQ&t=613s) | **Word2vec como bag of words y demo de similitud** | Se describen los parámetros de word2vec y su carácter de bag of words, y se muestran en un notebook con GloVe las palabras más similares a un término dado. |
| [15:40](https://www.youtube.com/watch?v=nBor4jfWetQ&t=940s) | **Analogías con vectores: King - man + woman** | Se muestra cómo la aritmética de vectores resuelve analogías y se prueban ejemplos como pencil:sketching::camera:photographing y Obama:Clinton::Reagan. |
| [21:09](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1269s) | **Preguntas sobre analogías y dos vectores por palabra** | Se responden preguntas sobre el uso de diferencias de vectores para relaciones y por qué cada palabra tiene un vector de centro y otro de contexto, que suelen promediarse. |
| [25:25](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1525s) | **Word2vec: skip-gram, CBOW y naive softmax** | Se aclara por qué se usan vectores separados, se mencionan los dos métodos del paper de Mikolov y se describe la función de pérdida con softmax ingenuo. |
| [28:06](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1686s) | **Negative sampling y muestreo con potencia 3/4** | Se explica negative sampling con la función logística como alternativa al softmax completo y por qué conviene muestrear palabras negativas con la distribución unigrama elevada a 3/4. |
| [33:36](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2016s) | **Métodos basados en conteo y descomposición SVD** | Se propone armar una matriz de co-ocurrencias, reducir su dimensionalidad con SVD y se revisan LSA y el algoritmo COALS de Doug Rohde. |
| [41:01](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2461s) | **GloVe: ratios de co-ocurrencia y linealidad** | Se explica cómo los ratios de probabilidades de co-ocurrencia codifican componentes de significado lineales, lo que motiva el modelo GloVe. |
| [45:21](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2721s) | **Evaluación intrínseca vs. extrínseca de vectores** | Se comparan las evaluaciones de analogías y similitud contra juicios humanos con tareas downstream como named entity recognition. |
| [52:18](https://www.youtube.com/watch?v=nBor4jfWetQ&t=3138s) | **Word senses y polisemia** | Se discute que las palabras tienen varios sentidos, como pike o bank, cómo el clustering y el sparse coding permiten separarlos y la idea de superposición en un único vector. |
| [1:02:54](https://www.youtube.com/watch?v=nBor4jfWetQ&t=3774s) | **Clasificación de entidades nombradas con ventanas** | Se plantea decidir si una palabra en contexto es una location usando una ventana de palabras y aprendizaje supervisado con ejemplos etiquetados. |
| [1:08:11](https://www.youtube.com/watch?v=nBor4jfWetQ&t=4091s) | **Clasificadores lineales vs. clasificadores neuronales** | Se contrastan los clasificadores lineales sobre entradas fijas con los clasificadores neuronales, que además aprenden las representaciones distribuidas de las palabras. |
| [1:10:21](https://www.youtube.com/watch?v=nBor4jfWetQ&t=4221s) | **Red de ventana: embeddings concatenados y capa oculta** | Se describe la red que concatena cinco word vectors, aplica una capa oculta con no linealidad y una salida logística para la probabilidad de location. |
| [1:12:00](https://www.youtube.com/watch?v=nBor4jfWetQ&t=4320s) | **Cross entropy loss para PyTorch** | Se explica cross entropy desde information theory y por qué, con etiquetas 0/1, se reduce a la negative log likelihood que se usará en la assignment 2. |
| [1:14:14](https://www.youtube.com/watch?v=nBor4jfWetQ&t=4454s) | **Neuronas biológicas y regresión logística apiladas** | Se conecta el modelo con las neuronas humanas, muestra que una neurona equivale a una regresión logística y explica que apilar capas permite aprender representaciones útiles. |
