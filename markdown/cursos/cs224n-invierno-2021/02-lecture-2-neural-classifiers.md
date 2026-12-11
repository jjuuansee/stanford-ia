# Lecture 2 - Neural Classifiers

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 2 de 23 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=gqaHkPEZAew)

## Resumen

Clase de Stanford CS224N (Winter 2021, lección 2) que repasa word vectors: el modelo word2vec (skip-gram y negative sampling), el descenso por gradiente estocástico, la matriz de co-ocurrencia y SVD, el modelo GloVe y cómo evaluar embeddings de forma intrínseca y extrínseca. Cierra con el problema de los word senses y la idea de que un vector por palabra es una superposición de sus sentidos.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** word2vec, skip-gram, negative sampling, softmax, descenso por gradiente estocástico, matriz de co-ocurrencia, SVD, GloVe, evaluación intrínseca y extrínseca, analogías de palabras, word senses, superposición de vectores

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gqaHkPEZAew) | **Objetivos de la clase y repaso de word2vec** | Se presentan los objetivos del día y se recuerda la idea de predecir palabras de contexto con vectores de centro y de contexto usando softmax y un modelo de bolsa de palabras. |
| [06:29](https://www.youtube.com/watch?v=gqaHkPEZAew&t=389s) | **Gradiente descendente y SGD** | Se explica por qué el descenso por gradiente completo es inviable y se usa SGD con mini-lotes, con notas sobre el tamaño del paso y el gradiente disperso. |
| [13:20](https://www.youtube.com/watch?v=gqaHkPEZAew&t=800s) | **Familia word2vec, CBOW y negative sampling** | Se comparan skip-gram y CBOW, por qué se usan dos vectores por palabra y cómo negative sampling reemplaza al softmax con regresión logística binaria. |
| [21:28](https://www.youtube.com/watch?v=gqaHkPEZAew&t=1288s) | **Muestreo negativo y preguntas de la clase** | Se explica la distribución unigram elevada a 3/4 para muestrear palabras negativas y se responde por qué hay un solo término positivo. |
| [23:02](https://www.youtube.com/watch?v=gqaHkPEZAew&t=1382s) | **Matrices de co-ocurrencia y reducción con SVD** | Se construye una matriz de co-ocurrencia como alternativa basada en conteos y se reduce su dimensionalidad con SVD, con problemas de frecuencias extremas y escalado. |
| [36:17](https://www.youtube.com/watch?v=gqaHkPEZAew&t=2177s) | **COALS y relaciones lineales de significado** | Se muestra cómo el modelo COALS de Rohde captura componentes lineales de significado como de verbo a agente en espacios de conteo. |
| [37:51](https://www.youtube.com/watch?v=gqaHkPEZAew&t=2271s) | **GloVe: razones de co-ocurrencia y log-bilineal** | Se motiva GloVe con razones de probabilidades de co-ocurrencia, la función de pérdida log-bilineal con términos de sesgo y la función f que limita palabras muy frecuentes. |
| [46:11](https://www.youtube.com/watch?v=gqaHkPEZAew&t=2771s) | **Evaluación intrínseca de word vectors** | Se describen las analogías de palabras, el truco de excluir las palabras de entrada y las comparaciones de SVD, word2vec y GloVe. |
| [55:19](https://www.youtube.com/watch?v=gqaHkPEZAew&t=3319s) | **Dimensionalidad, datos de entrenamiento y similitud humana** | Se muestra que 300 dimensiones es un buen punto y que los datos (Wikipedia frente a noticias o web) pesan más que el algoritmo; luego se evalúa contra juicios humanos de similitud. |
| [57:25](https://www.youtube.com/watch?v=gqaHkPEZAew&t=3445s) | **Aclaración de la función objetivo de GloVe** | Se re-explica la función objetivo de GloVe, qué significa log-bilineal y el rol del término de sesgo y de f. |
| [1:01:49](https://www.youtube.com/watch?v=gqaHkPEZAew&t=3709s) | **Evaluación extrínseca: reconocimiento de entidades** | Se muestra que los word vectors mejoran el reconocimiento de entidades nombradas frente a features discretos, y se anticipa su uso en el assignment 3. |
| [1:03:02](https://www.youtube.com/watch?v=gqaHkPEZAew&t=3782s) | **Word senses y el problema de un vector por palabra** | Se muestra que palabras como pike tienen muchos sentidos y que el vector único es una superposición ponderada de ellos, con clusters de sentidos para bank y jaguar. |
| [1:10:30](https://www.youtube.com/watch?v=gqaHkPEZAew&t=4230s) | **Desambiguación de sentidos por descomposición de vectores** | Se presenta el trabajo de Arora et al. que separa los sentidos de un vector superpuesto usando ideas de sparse coding, con el ejemplo de tie. |
