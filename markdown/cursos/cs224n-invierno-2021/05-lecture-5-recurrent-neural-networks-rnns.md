# Lecture 5 - Recurrent Neural networks (RNNs)

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 5 de 23 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=PLryWeHPcBs)

## Resumen

La clase retoma el dependency parsing con redes neuronales, explicando el parser de Chen y Manning (2014) y por qué las representaciones densas y los clasificadores no lineales mejoran a los features simbólicos. Después repasa conceptos básicos de entrenamiento de redes (regularización, no linealidades, inicialización y optimizadores) y arranca con language modeling, n-gramas y las primeras RNN.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Transition-based dependency parsing, Chen y Manning parser (2014), Representaciones densas (word embeddings, POS y dependency embeddings), Softmax y clasificador feed-forward, Regularización L2 y overfitting, Dropout, ReLU y otras no linealidades, Inicialización Xavier y optimizador Adam, Learning rate y shuffling de datos, N-gram language model y smoothing, Ventana fija (Bengio 2003), Recurrent neural network (hidden state)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PLryWeHPcBs) | **Logística: Assignment 3 y PyTorch** | Se anuncia el Assignment 3, que consiste en implementar en PyTorch el parser neuronal, y se explican los cambios en el apoyo de los TAs. |
| [02:42](https://www.youtube.com/watch?v=PLryWeHPcBs&t=162s) | **Límites de los features simbólicos en parsers** | Se explica que los features indicadores son ralos e incompletos, y que calcularlos consume cerca del 95% del tiempo de parsing, lo que motiva una representación densa. |
| [05:52](https://www.youtube.com/watch?v=PLryWeHPcBs&t=352s) | **Chen y Manning 2014: resultados y velocidad** | Se muestran los resultados UAS y LAS del parser neuronal, que supera a los parsers simbólicos en precisión y también en velocidad, junto con la comparación con los graph-based parsers. |
| [08:26](https://www.youtube.com/watch?v=PLryWeHPcBs&t=506s) | **Embeddings de palabras, POS y etiquetas** | Se describe cómo se representan palabras, partes del discurso y etiquetas de dependencia como embeddings y se concatenan para formar la entrada del clasificador sobre la configuración del parser. |
| [11:37](https://www.youtube.com/watch?v=PLryWeHPcBs&t=697s) | **Softmax lineal y clasificador feed-forward** | Se presenta el clasificador softmax con cross-entropy, sus límites lineales, y cómo una capa oculta no lineal permite separar datos que una frontera recta no puede. |
| [17:25](https://www.youtube.com/watch?v=PLryWeHPcBs&t=1045s) | **Arquitectura y evolución de parsers neuronales** | Se describe la arquitectura del parser (capa de entrada, capa oculta y softmax), y los avances posteriores de Google como Parsey McParseface y los parsers graph-based neuronales. |
| [23:46](https://www.youtube.com/watch?v=PLryWeHPcBs&t=1426s) | **Regularización L2 y overfitting** | Se explica la función de pérdida regularizada con L2, el concepto de overfitting y por qué las redes grandes necesitan regularización para generalizar aunque memoricen el training set. |
| [30:40](https://www.youtube.com/watch?v=PLryWeHPcBs&t=1840s) | **Dropout como regularizador** | Se explica dropout como técnica para evitar la co-adaptación de features, su relación con ensambles y la interpretación de regularización dependiente de la feature. |
| [33:16](https://www.youtube.com/watch?v=PLryWeHPcBs&t=1996s) | **Vectorizar en lugar de usar for loops** | Se muestra con timeit que usar multiplicaciones de matrices es mucho más rápido que los for loops, y que en GPU la ventaja es aún mayor, seguido de una pregunta sobre el backprop con dropout. |
| [36:23](https://www.youtube.com/watch?v=PLryWeHPcBs&t=2183s) | **No linealidades: sigmoid, tanh y ReLU** | Se explica por qué hacen falta no linealidades, se comparan sigmoid, tanh y hard tanh, y se llega a ReLU como la opción por defecto por su entrenamiento rápido y su flujo de gradiente simple. |
| [43:21](https://www.youtube.com/watch?v=PLryWeHPcBs&t=2601s) | **Inicialización, optimizadores y learning rate** | Se recomienda inicializar con valores pequeños aleatorios (no con ceros), usar Xavier, elegir Adam como punto de partida, y ajustar el learning rate con decaimiento y shuffling de los datos. |
| [50:10](https://www.youtube.com/watch?v=PLryWeHPcBs&t=3010s) | **Qué es el language modeling** | Se define language modeling como predecir la siguiente palabra y asignar probabilidades a secuencias de texto, y se muestra por qué es la base de tecnologías como el autocompletado y la búsqueda. |
| [52:49](https://www.youtube.com/watch?v=PLryWeHPcBs&t=3169s) | **N-gramas: conteo, sparsidad y smoothing** | Se explica el modelo n-gram con la suposición de Markov, cómo se estiman las probabilidades por conteo, los problemas de sparsidad y el uso de smoothing y backoff, junto con el costo de almacenar las tablas. |
| [1:02:27](https://www.youtube.com/watch?v=PLryWeHPcBs&t=3747s) | **Demo: generación de texto con trigramas** | Se muestra un modelo trigram entrenado en una laptop que genera texto gramatical pero incoherente, lo que demuestra las limitaciones del enfoque clásico. |
| [1:05:32](https://www.youtube.com/watch?v=PLryWeHPcBs&t=3932s) | **Neural LM de ventana fija (Bengio 2003)** | Se presenta el modelo de lenguaje neuronal de ventana fija, que usa embeddings y softmax sobre el vocabulario, y se analiza por qué sigue teniendo un contexto limitado y no comparte pesos entre posiciones. |
| [1:11:51](https://www.youtube.com/watch?v=PLryWeHPcBs&t=4311s) | **RNN: ecuación, ventajas y limitaciones** | Se introduce la RNN con su hidden state que se realimenta en el tiempo, se describen sus dos matrices de pesos compartidos, y se señalan sus ventajas y sus problemas de lentitud y acceso imperfecto a contextos lejanos. |
