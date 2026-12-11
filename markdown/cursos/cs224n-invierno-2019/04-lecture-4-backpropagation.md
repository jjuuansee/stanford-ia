# Lecture 4 – Backpropagation

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 4 de 22 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=yLYHDSv-288)

## Resumen

La clase retoma el cálculo de gradientes para la capa lineal de una red neuronal y luego presenta backpropagation como aplicación de la regla de la cadena sobre computation graphs, con un ejemplo numérico y el modo de implementar forward y backward por nodo. Después cubre word vectors preentrenados, regularización, vectorización, funciones de activación, inicialización de pesos y optimizadores, que son los tips prácticos para entrenar redes.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** backpropagation, computation graph, regla de la cadena, gradiente local y upstream gradient, Jacobiano y producto externo, word vectors y fine-tuning, vectorización de código, ReLU y funciones de activación, inicialización Xavier, regularización L2 y sobreajuste, optimizadores adaptativos (Adam), chequeo numérico de gradientes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yLYHDSv-288) | **Plan de la clase, avisos y deep learning como oficio** | Se presenta el plan de la clase, se anuncian los horarios de office hours y se plantea que entrenar redes neuronales requiere muchos tips prácticos que no se aprenden solos. |
| [04:44](https://www.youtube.com/watch?v=yLYHDSv-288&t=284s) | **Gradiente de la capa lineal respecto de W** | Se termina el ejemplo de la ventana de cinco palabras calculando la derivada de la capa Z = Wx + b respecto de W mediante un análisis elemento a elemento y su forma matricial con producto externo. |
| [12:06](https://www.youtube.com/watch?v=yLYHDSv-288&t=726s) | **Consejos de cálculo matricial y convención de forma** | Se dan pautas para resolver la tarea: llevar la cuenta de las dimensiones, separar el softmax en el caso correcto y los incorrectos, y entregar las derivadas con la forma de la variable original. |
| [14:12](https://www.youtube.com/watch?v=yLYHDSv-288&t=852s) | **Gradientes sobre word vectors y actualización dispersa** | Se explica cómo la ventana de entrada se divide en vectores de palabra para actualizar la matriz de embeddings, lo que produce actualizaciones muy dispersas. |
| [16:19](https://www.youtube.com/watch?v=yLYHDSv-288&t=979s) | **Word vectors preentrenados: fine-tuning y tamaño de datos** | Se analiza cuándo conviene actualizar los word vectors con el gradiente de la tarea (fine-tuning) y cuándo dejarlos fijos según el tamaño del dataset, y se aclara que congelar parámetros nunca empeora la log-verosimilitud. |
| [24:53](https://www.youtube.com/watch?v=yLYHDSv-288&t=1493s) | **Backpropagation como regla de la cadena sobre grafos** | Se presenta backpropagation como la regla de la cadena generalizada, definiendo forward propagation, gradiente local y gradiente upstream, y la regla downstream = upstream × local. |
| [31:50](https://www.youtube.com/watch?v=yLYHDSv-288&t=1910s) | **Ejemplo numérico en grafo y reglas de gradiente por nodo** | Se recorre el grafo de (x+y)·max(y+z) en forward y backward, se verifica el resultado con variaciones pequeñas de las entradas y se resumen las reglas de suma, max y producto. |
| [41:31](https://www.youtube.com/watch?v=yLYHDSv-288&t=2491s) | **Eficiencia del algoritmo: orden topológico y reutilización** | Se explica por qué backprop reutiliza las señales de error en vez de repetir la regla de la cadena, con un recorrido por orden topológico inverso que tiene la misma complejidad que el forward. |
| [47:28](https://www.youtube.com/watch?v=yLYHDSv-288&t=2848s) | **Diferenciación automática y frameworks como PyTorch** | Se comparan la diferenciación simbólica, los frameworks como Theano y los actuales TensorFlow y PyTorch, que piden implementar forward y backward locales y automatizan el resto. |
| [52:08](https://www.youtube.com/watch?v=yLYHDSv-288&t=3128s) | **Implementar nodos y verificar gradientes numéricamente** | Se muestra qué guardar en el forward para usarlo en el backward, y se propone el chequeo numérico de gradientes con diferencias centradas, aclarando que es costoso y sirve solo para depurar. |
| [1:00:45](https://www.youtube.com/watch?v=yLYHDSv-288&t=3645s) | **Regularización y sobreajuste en modelos profundos** | Se explica por qué los modelos profundos sobreparametrizados memorizan el entrenamiento y se introduce la regularización L2 como penalización de los pesos alejados de cero. |
| [1:06:09](https://www.youtube.com/watch?v=yLYHDSv-288&t=3969s) | **Vectorización de operaciones y uso de GPUs** | Se muestra que reemplazar bucles por multiplicaciones matriciales acelera mucho el código en CPU y es indispensable para aprovechar GPUs. |
| [1:08:15](https://www.youtube.com/watch?v=yLYHDSv-288&t=4095s) | **Funciones de activación: sigmoid, tanh y ReLU** | Se repasan sigmoid y tanh, sus problemas de gradiente, hard tanh, y se explica por qué ReLU es hoy la opción por defecto, junto con variantes como leaky ReLU y PReLU. |
| [1:16:18](https://www.youtube.com/watch?v=yLYHDSv-288&t=4578s) | **Inicialización de pesos y Xavier** | Se explica que los pesos deben inicializarse con valores aleatorios pequeños para romper la simetría, y se presenta la inicialización Xavier, que escala los pesos según la cantidad de entradas y salidas. |
| [1:19:03](https://www.youtube.com/watch?v=yLYHDSv-288&t=4743s) | **Optimizadores adaptativos y learning rate** | Se comparan SGD con optimizadores adaptativos como Adagrad, RMSprop y Adam, y se dan pautas para elegir y decaer el learning rate durante el entrenamiento. |
