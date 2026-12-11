# Lecture 8: Attention and Transformers

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 8 de 18 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=RQowiOF_FvQ)

## Resumen

Clase de Stanford CS231N sobre attention y Transformers. Parte del cuello de botella del context vector en RNNs para traducción, deriva el operador de attention (queries, keys, values, self-attention, multi-head) y termina armando el bloque Transformer, con su uso en lenguaje e imágenes.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** context vector, cuello de botella en RNN, alignment scores, softmax, scaled dot product, queries, keys y values, cross-attention, self-attention, permutation equivariance, masked self-attention, multi-head attention, transformer block

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RQowiOF_FvQ) | **Repaso de RNNs y agenda de la clase** | Se recuerdan los problemas de secuencias de la clase anterior y se anuncia que hoy se ven attention y el Transformer, la arquitectura dominante actual. |
| [02:08](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=128s) | **Historia: attention nace de las RNNs** | Se explica que self-attention ya existía hace años y se desarrolló a partir de las RNNs, por lo que se arranca con traducción secuencia a secuencia. |
| [03:10](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=190s) | **Encoder-decoder con RNN y context vector** | Se arma la traducción inglés-italiano con un encoder RNN que resume la entrada en un context vector y un decoder RNN que genera la salida. |
| [07:23](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=443s) | **El cuello de botella del vector fijo** | Se plantea que comprimir secuencias largas en un único vector de tamaño fijo no escala y se propone dejar que el decoder mire la entrada en cada paso. |
| [09:26](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=566s) | **Attention en RNNs: scores, softmax y combinación** | Se calculan alignment scores entre el estado del decoder y cada estado del encoder, se pasan por softmax y se arma un context vector nuevo en cada paso. |
| [15:10](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=910s) | **Preguntas sobre inicialización y funcionamiento** | Se aclara cómo se inicializa el estado del decoder, qué entradas recibe la unidad recurrente y que nada de esto se supervisa directamente. |
| [20:59](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=1259s) | **Visualización de attention weights en traducción** | Se muestran matrices de attention inglés-francés donde aparecen alineaciones diagonales y reordenamientos aprendidos sin supervisión, y se cita el paper de 2015. |
| [26:19](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=1579s) | **Generalizar attention como operador: queries y datos** | Se separa attention de la RNN y se lo define como un operador que, dado un query vector, resume un conjunto de data vectors. |
| [32:04](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=1924s) | **Scaled dot product y múltiples queries** | Se reemplaza la función de similitud por un producto punto escalado por la raíz de la dimensión y se procesan varios queries a la vez con multiplicaciones de matrices. |
| [38:17](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=2297s) | **Keys y values con matrices aprendibles** | Se proyecta cada data vector en una key y un value con matrices aprendibles, con la analogía del buscador, y se obtiene el operador de cross-attention. |
| [45:31](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=2731s) | **Self-attention: query, key y value desde la misma entrada** | Se define self-attention proyectando un único conjunto de vectores a queries, keys y values, y se compara con cross-attention y con el trick de fusionar las matrices. |
| [50:41](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=3041s) | **Permutation equivariance y positional embeddings** | Se muestra que self-attention trabaja sobre conjuntos y no distingue el orden, por lo que se agregan positional embeddings cuando el orden importa. |
| [53:48](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=3228s) | **Masked y multi-headed self-attention** | Se ve cómo enmascarar con menos infinito para modelado de lenguaje causal y cómo correr varias heads en paralelo, todo reducido a cuatro multiplicaciones de matrices. |
| [58:26](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=3506s) | **RNN vs convolución vs self-attention** | Se comparan las tres primitivas en paralelización, campo receptivo y costo cuadrático de attention, y se discute por qué la paralelización permite escalar. |
| [1:02:36](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=3756s) | **El bloque Transformer** | Se arma el bloque con self-attention, conexiones residuales, layer normalization y un MLP por vector, y se apilan bloques desde 12 hasta cientos. |
| [1:04:43](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=3883s) | **Transformers para imágenes y cierre** | Se aplica el Transformer a imágenes dividiéndolas en patches, se resume la clase y se adelanta que la próxima trata detección y segmentación. |
