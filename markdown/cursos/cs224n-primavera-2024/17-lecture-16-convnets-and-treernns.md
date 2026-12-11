# Lecture 16 - ConvNets and TreeRNNs

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 17 de 23 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=S8d-7v3f5MQ)

## Resumen

Clase de Stanford CS224N (2024) sobre dos arquitecturas de redes neuronales menos usadas hoy en NLP: las CNNs aplicadas a texto, desde la convolución 1D y el max pooling hasta los modelos de Yoon Kim y VDCNN a nivel de caracteres. La segunda mitad presenta las tree RNNs y la Recursive Neural Tensor Network, con ejemplos de composicionalidad y negación en análisis de sentimiento, y cierra con por qué los transformers las reemplazaron.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Convolución 1D sobre n-gramas, Max pooling y average pooling, Padding, stride y dilated convolution, k-max pooling, CNN para sentiment analysis (Yoon Kim, 2014), Fine-tuning de word vectors y canales duplicados, VDCNN: CNN profunda a nivel de caracteres, Layer normalization vs batch normalization, Tree RNN y composicionalidad, Recursive Neural Tensor Network, Stanford Sentiment Treebank, Negación en análisis de sentimiento

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=S8d-7v3f5MQ) | **Introducción y plan de la clase** | El profesor anuncia que hoy va a ver dos técnicas de redes neuronales para lenguaje que hoy se usan poco: CNNs y tree recursive neural networks. |
| [01:38](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=98s) | **Logística del curso: encuestas, office hours y cómputo** | Se comentan los resultados de las encuestas de mitad de curso, los problemas con office hours y las opciones para tener acceso a GPUs (Colab Pro, créditos de GCP, Kaggle y Modal). |
| [04:17](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=257s) | **Motivación: CNNs frente a RNNs para representar frases** | Se explica que las RNNs codifican la frase de izquierda a derecha, mientras que las CNNs construyen representaciones de n-gramas de palabras, como un modelo n-gram pero con vectores. |
| [06:24](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=384s) | **Convolución 1D sobre n-gramas y max pooling** | Se explica cómo funciona la convolución en visión y su versión 1D para texto, con filtros de trigramas, padding, bias, no linealidad y max pooling como detector de features. |
| [13:57](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=837s) | **Stride, dilation y k-max pooling en conv1d** | Se ven los parámetros de conv1d en PyTorch (output channels, kernel size) y variantes como stride, pooling local, k-max pooling y dilated convolutions. |
| [18:13](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=1093s) | **Yoon Kim (2014): arquitectura CNN para sentiment** | Se presenta el modelo de Yoon Kim para clasificar sentimiento: filtros de bigramas, trigramas y 4-gramas, max pooling por filtro y un softmax final. |
| [21:25](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=1285s) | **Fine-tuning de word vectors y canales duplicados** | Se explica el problema de hacer backprop sobre word vectors preentrenados (palabras fuera del entrenamiento quedan mal ubicadas) y la solución de Kim con dos canales, uno fijo y otro ajustado. |
| [27:00](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=1620s) | **Resultados de Kim y comparación de familias de modelos** | Se revisan los resultados de Kim en varios datasets de clasificación, el efecto de dropout en la comparación y un repaso de ventana, CNN, RNN y transformers. |
| [30:10](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=1810s) | **Layer norm, batch norm y convoluciones de tamaño 1** | Se comparan layer normalization y batch normalization por la dimensión sobre la que calculan estadísticas, y se explica que una convolución de tamaño 1 equivale a una capa fully connected por posición. |
| [33:22](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=2002s) | **VDCNN: CNN profunda a nivel de caracteres** | Se describe la arquitectura de Conneau et al. (2017), una CNN profunda con residual connections y pooling que procesa caracteres crudos para clasificación de texto, con resultados competitivos. |
| [42:33](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=2553s) | **Recursión del lenguaje y motivación de tree RNNs** | Se presenta la idea de Chomsky sobre la recursión como propiedad central del lenguaje humano y se muestra un árbol del Penn Treebank con frases verbales anidadas. |
| [48:29](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=2909s) | **Composicionalidad y parser greedy con una matriz W** | Se explica cómo componer vectores de palabras según la estructura de frases para representar significados de frases, y cómo un parser greedy arma el árbol usando una única matriz W y un score de constituyente. |
| [53:19](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=3199s) | **Recursive Neural Tensor Network y neural tensor layer** | Se explican las limitaciones de una única W y se introduce la neural tensor layer, que permite interacciones multiplicativas distintas según el tipo de par de palabras (adjetivo-sustantivo frente a verbo-objeto). |
| [59:21](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=3561s) | **Stanford Sentiment Treebank: anotaciones por frase y resultados** | Se describe el Stanford Sentiment Treebank, con sentimiento anotado en cada nodo del árbol, y se comparan los resultados de bigram Naive Bayes con las tree RNNs. |
| [1:03:03](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=3783s) | **Ejemplos de composición y negación en sentimiento** | Se muestran ejemplos donde la RNTN captura bien cómo modifican las palabras (por ejemplo, incredibly dull o not dull) y cómo la negación cambia el sentimiento de una frase. |
| [1:10:01](https://www.youtube.com/watch?v=S8d-7v3f5MQ&t=4201s) | **Limitaciones de las tree RNNs frente a transformers y cierre** | Se explica que las tree RNNs perdieron porque su flujo de información sigue un backbone libre de contexto, a diferencia de la atención de los transformers, y se plantea la pregunta de combinar ambas ideas. |
