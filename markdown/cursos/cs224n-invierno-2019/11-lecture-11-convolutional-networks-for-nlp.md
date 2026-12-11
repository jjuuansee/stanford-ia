# Lecture 11 – Convolutional Networks for NLP

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 11 de 22 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=EAJoRA0KX7I)

## Resumen

La clase presenta las redes convolucionales (CNN) aplicadas a NLP como alternativa a las RNN: cómo funcionan las convoluciones 1D sobre secuencias de palabras, con qué variantes de pooling y dilatación se combinan, y cómo se usan en clasificación de oraciones. Se analizan dos papers, uno simple de 2014 (Yoon Kim) y otro más complejo de 2017 que usa CNN profundas a nivel de caracteres, y al final se menciona el QRNN como intento de combinar recurrencia con paralelismo.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Convolución 1D sobre secuencias de word embeddings, Filtros o kernels y canales, Padding y stride, Max pooling sobre el tiempo, Convolución dilatada y campo receptivo, K-max pooling, Arquitectura de Yoon Kim (2014) para clasificación de oraciones, Dropout y restricción L2 sobre los pesos, Residual blocks y highway blocks, Batch normalization, Convolución de tamaño 1, CNN profundas a nivel de caracteres (2017) y QRNN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EAJoRA0KX7I) | **Anuncios logísticos: encuesta, proyectos y poster** | Se recuerda la encuesta de mitad de cuatrimestre, los planes para el proyecto final y la fecha de la sesión de posters. |
| [02:39](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=159s) | **Segunda mitad del curso, debugging y libro recomendado** | Se explica que la segunda mitad es más orientada a investigación, que el debugging de redes neuronales es central y se recomienda un libro de NLP con PyTorch disponible en la biblioteca de Stanford. |
| [07:52](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=472s) | **Limitaciones de las RNN y motivación de las CNN** | Se muestra que las RNN solo dan representaciones de prefijos o sufijos y que la idea es calcular representaciones de todas las subsecuencias de una longitud fija. |
| [11:01](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=661s) | **Convoluciones: idea general y origen en visión** | Se introduce la convolución discreta con el ejemplo de detección de patrones en imágenes mediante un filtro que se desliza sobre la entrada. |
| [13:45](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=825s) | **Convolución 1D sobre texto con padding** | Se explica cómo un filtro de tamaño 3 se aplica sobre word vectors de un texto y cómo el zero padding preserva el largo de la secuencia. |
| [17:35](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=1055s) | **Múltiples filtros, canales y pooling sobre el tiempo** | Se muestra que varios filtros capturan features latentes distintos y que max, average y min pooling resumen la activación de cada canal. |
| [23:01](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=1381s) | **Conv1d en PyTorch, stride y pooling local** | Se describen los parámetros de nn.Conv1d y se comparan el stride, el local pooling y el k-max pooling como formas de compactar la representación. |
| [28:55](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=1735s) | **Convolución dilatada y campo receptivo** | Se explica cómo las convoluciones dilatadas y la profundidad de la red amplían el rango de palabras que ve cada posición sin aumentar muchos parámetros. |
| [32:39](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=1959s) | **Paper de Yoon Kim (2014): tareas y arquitectura** | Se presenta el modelo de clasificación de oraciones con filtros de tamaños 2, 3 y 4, max pooling sobre el tiempo y una softmax final, y se lo compara con los clasificadores de ventana de Collobert y Weston. |
| [40:06](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=2406s) | **Regularización: dropout y restricción L2** | Se explica el uso de dropout durante el entrenamiento y el escalado en test, junto con la restricción de norma L2 sobre la matriz de la softmax. |
| [42:43](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=2563s) | **Hiperparámetros, resultados y crítica del paper** | Se revisan los hiperparámetros finales y la tabla de resultados en varios datasets de clasificación, discutiendo si la comparación es justa al no usar dropout en los modelos anteriores. |
| [46:23](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=2783s) | **Resumen de herramientas: bag of vectors, ventanas y CNN** | Se resumen los modelos vistos hasta ahora, desde promediar word vectors hasta CNN y RNN, señalando ventajas y desventajas de cada uno. |
| [49:05](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=2945s) | **Gating vertical: residual y highway blocks** | Se introducen los bloques residuales, con skip connections sumadas, y los highway blocks, con compuertas explícitas, como ideas para entrenar redes profundas. |
| [54:58](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=3298s) | **Batch normalization en redes convolucionales** | Se explica que batch normalization estandariza las salidas de cada mini-batch, lo que hace el entrenamiento más estable y menos sensible a la inicialización y al learning rate. |
| [58:11](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=3491s) | **Convoluciones de tamaño 1 como red densa local** | Se muestra que una convolución de tamaño 1 actúa como una fully connected pequeña aplicada a cada posición, con muy pocos parámetros. |
| [1:00:20](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=3620s) | **CNN en traducción automática y convoluciones sobre caracteres** | Se menciona el primer modelo de NMT con encoder convolucional de Kalchbrenner y Blunsom y la idea de construir embeddings de palabras con CNN sobre caracteres, tema que se retoma en la asignación 5. |
| [1:03:01](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=3781s) | **Arquitectura profunda de CNN sobre caracteres (2017)** | Se describe el modelo de Facebook AI Research que trata el texto como caracteres, con bloques convolucionales residuales, pooling local y k-max pooling final. |
| [1:10:31](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=4231s) | **Experimentos: profundidad y estrategias de pooling** | Se presentan los resultados en datasets grandes, mostrando que las redes más profundas rinden mejor, que los residuales ayudan y que el max pooling simple es la mejor opción. |
| [1:16:22](https://www.youtube.com/watch?v=EAJoRA0KX7I&t=4582s) | **QRNN: recurrencia pseudo-paralela y próximos temas** | Se presenta el QRNN, que combina convoluciones con pooling para imitar la recurrencia de forma paralelizable, y se anuncia que la próxima clase trata transformers. |
