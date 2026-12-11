# Transformers that Transform Well Enough to Support Near-Shallow Architectures

**CS25 — Transformers United** · Clase 30 de 50 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=zL9B3eXq0gY)

## Resumen

Jake Williams, de Drexel University, presenta una arquitectura "near-shallow" de self-attention alternativa, en la que los pesos de atención se predicen con una capa feedforward y no con las matrices de query y key. Propone inicializar la red sin backpropagation con un método warm start basado en coocurrencias y embeddings bit-cipher, y muestra un caso de uso con un modelo pequeño que aprende a encender una lámpara desde la voz en un microcontrolador.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** self-attention, arquitectura near-shallow, softmax como activación, embeddings bit-cipher, warm start sin backpropagation, lottery ticket hypothesis, coocurrencias, perplexity, modelos de contexto por bloque, radial y documento, caching de comparaciones, packing y batching dinámico, wav2vec

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zL9B3eXq0gY) | **Presentación del orador y enfoque cuantitativo** | Se presenta a Jake Williams y su background en matemática, física y lingüística cuantitativa, y se plantea el enfoque no convencional del trabajo. |
| [02:45](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=165s) | **Planteo del self-attention alternativo y arquitectura near-shallow** | Se propone predecir los pesos de atención con una capa feedforward sobre vectores de baja dimensión y se describe la arquitectura de solo dos capas efectivas. |
| [09:07](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=547s) | **Embeddings, dimensionalidad y lottery ticket hypothesis** | Se relacionan las matrices de query y key con embeddings, la indeterminación de las dimensiones y la dificultad de entrenar la capa de embeddings. |
| [12:53](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=773s) | **Bit-cipher y hipótesis de discernibilidad** | Se presenta el algoritmo bit-cipher, que asigna vectores binarios de baja dimensión dando más claridad a los tokens más frecuentes. |
| [15:37](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=937s) | **Warm start sin backpropagation y su extensión a self-attention** | Se deriva una inicialización no aleatoria basada en coocurrencias con softmax, y se extiende a self-attention definiendo targets ocultos. |
| [21:25](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1285s) | **Warm start frente a cold start en perplexity** | Se muestra que la inicialización warm start arranca con menor perplexity y converge más rápido que el entrenamiento desde cero. |
| [24:35](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1475s) | **Reformulación de self-attention: producto de Wk y Wq** | Se argumenta que multiplicar las matrices Wk y Wq equivale a una sola matriz paramétrica, y que los vectores deben ser comparables para el producto interno. |
| [29:26](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1766s) | **Requisitos de no negatividad y normas en MNIST** | Se explica que el método exige features no negativas y cómo ajustar el valor de k a la norma promedio de las entradas, con ejemplos de imágenes. |
| [32:04](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1924s) | **Contexto largo, modelos de contexto y coocurrencias** | Se comparan los modelos de contexto por bloque, radial y documento, y se construyen embeddings con coocurrencias sobre vectores bit-cipher. |
| [39:22](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=2362s) | **Eficiencia: caching de comparaciones con embeddings estáticos** | Con embeddings estáticos en la primera capa, las comparaciones cuadráticas se precalculan y el costo de inferencia se reduce a lineal. |
| [42:01](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=2521s) | **Padding, batching dinámico y packing de documentos** | Se comparan el packing de documentos con el batching dinámico por longitud, que preserva el modelo de contexto sin contaminar información entre documentos. |
| [45:44](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=2744s) | **Usos potenciales: edge computing y entrenamiento desde cero** | Se plantea que el modelo puede entrenarse localmente en dispositivos pequeños sin preentrenamiento, con foco en edge computing. |
| [48:19](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=2899s) | **Entrenamiento en tres fases y escala de cómputo** | Se describe el pipeline con warm start, entrenamiento con embeddings congelados y finetuning, usando el dataset de baby language model challenge y una GPU chica. |
| [55:08](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=3308s) | **Caso de uso: lámpara que aprende de la voz** | Se describe un sistema con micrófono, wav2vec, un anticipador que genera datos de entrenamiento y un operador que controla el interruptor de la lámpara. |
| [1:00:01](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=3601s) | **Resultados en microcontrolador, límites y trabajo futuro** | Se muestran resultados con 20 minutos de datos en un microcontrolador, la latencia que todavía tiene el sistema y los pasos pendientes de optimización. |
| [1:07:23](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4043s) | **Preguntas del público: warm start, IoT e imágenes** | Se aclara que el experimento warm vs cold no usa self-attention, se discute su aplicación a IoT y a datos de imagen con capas convolucionales, y se responde sobre el reconocimiento de voz. |
| [1:16:20](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4580s) | **Preguntas sobre packing, código y cierre** | Se responde sobre la eficiencia del packing frente al batching dinámico, la generalidad del warm start a otras redes y la disponibilidad futura de la implementación. |
