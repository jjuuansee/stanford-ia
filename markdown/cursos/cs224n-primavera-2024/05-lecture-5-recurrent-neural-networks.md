# Lecture 5 - Recurrent Neural Networks

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 5 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=fyc0Jzr74y4)

## Resumen

La clase repasa conceptos de redes neuronales que aparecen en la assignment 2 (regularización, dropout, vectorización, inicialización y optimizadores) y después introduce los language models, desde los n-gramas hasta las redes neuronales de ventana fija. El tramo principal trata las recurrent neural networks: su arquitectura, el entrenamiento con teacher forcing y backpropagation through time, y ejemplos de generación de texto.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** language model, n-gramas, suposición de Markov, smoothing y backoff, ventana fija, recurrent neural network, estado oculto, teacher forcing, backpropagation through time, dropout, regularización L2, inicialización de pesos, Adam

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fyc0Jzr74y4) | **Plan de la clase y temas a cubrir** | Se anuncia el recorrido: algunos conceptos de redes neuronales de la assignment 2, después language models y RNN, y al final sus problemas y los transformers para más adelante. |
| [01:10](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=70s) | **Perfil del alumnado de CS224N** | El docente muestra estadísticas de carreras y años de los inscriptos, con el grupo de grad students de computación como el más grande. |
| [02:47](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=167s) | **Escala de los modelos y historia del deep learning** | Se describe el tamaño de los modelos actuales, después se recorre la historia de las redes con capas ocultas y por qué las redes profundas tardaron tanto en funcionar. |
| [07:35](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=455s) | **Regularización y sobreajuste en redes modernas** | Se explica la regularización L2 y la visión clásica del overfitting, y se contrasta con el enfoque actual, donde las redes enormes pueden memorizar el entrenamiento y aun así generalizar. |
| [13:23](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=803s) | **Dropout como regularización** | Se presenta dropout como enmascarar entradas al azar durante el entrenamiento y se discuten sus interpretaciones: evitar la co-adaptación de features, ensamble de modelos y regularización dependiente de features. |
| [17:29](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=1049s) | **Vectorización en lugar de bucles for** | Se insiste en usar operaciones con vectores, matrices y tensores para aprovechar la velocidad de CPU, GPU y NPU, en lugar de for loops. |
| [19:05](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=1145s) | **Inicialización de pesos y optimizadores como Adam** | Se explica por qué los pesos deben inicializarse con valores chicos y aleatorios, y después se repasan SGD, Adagrad, Adam y otras ideas como momentum. |
| [24:53](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=1493s) | **Qué es un language model** | Se define el language model como una distribución de probabilidad sobre la siguiente palabra, equivalente a asignar probabilidad a cualquier texto mediante la regla de la cadena. |
| [28:35](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=1715s) | **N-gramas, suposición de Markov y suavizado** | Se explican los modelos de n-gramas construidos contando frecuencias, la suposición de Markov, los problemas de sparsity y de storage, y las soluciones de smoothing y backoff. |
| [39:11](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=2351s) | **Generación de texto con n-gramas y límites de escala** | Se muestra cómo generar texto muestreando desde las probabilidades de un trigram model, y se compara la idea de que escalar los datos resuelve todo con la historia de los n-gramas. |
| [43:27](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=2607s) | **Modelo de lenguaje neuronal de ventana fija** | Se describe el modelo de Bengio, que concatena embeddings de una ventana fija y los pasa por una capa oculta y un softmax, con sus ventajas sobre los n-gramas y sus limitaciones. |
| [50:50](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=3050s) | **Arquitectura de RNN, ventajas y limitaciones** | Se describe la RNN con un único conjunto de pesos aplicado en cada paso, un estado oculto que actualiza la memoria del texto y la softmax de salida, y se discuten su lentitud secuencial y el olvido de contexto lejano. |
| [58:43](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=3523s) | **Entrenamiento con cross-entropy y teacher forcing** | Se define la pérdida como la negative log likelihood promedio de cada palabra y se explica teacher forcing, que siempre alimenta la palabra correcta en lugar de la generada. |
| [1:03:01](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=3781s) | **Segmentos de texto y backpropagation through time** | Se explica cortar el corpus en segmentos para entrenar por lotes, cómo se suman los gradientes de los pesos repetidos y el truncated backpropagation through time. |
| [1:08:29](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=4109s) | **Generación por rollout y ejemplos con Obama** | Se describe la generación paso a paso con tokens de inicio y fin, se muestra un ejemplo entrenado con discursos de Obama y se responde la pregunta sobre el límite del contexto. |
| [1:13:50](https://www.youtube.com/watch?v=fyc0Jzr74y4&t=4430s) | **Ejemplos con Harry Potter, recetas y nombres de colores** | Se muestran textos generados a partir de Harry Potter y de recetas, y un modelo a nivel de caracteres que inicializa el estado oculto con valores RGB para inventar nombres de colores de pintura. |
