# Neural Networks 1 · Lecture 8

**CS229 — Machine Learning (Primavera 2022)** · Clase 8 de 19 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZMxfDWPXmjc)

## Resumen

Masha da la primera parte de la clase: repasa regresión lineal, kernels y gradient descent (batch, estocástico y mini-batch) como base para pasar a modelos no lineales. Después introduce las redes neuronales con ReLU, la notación vectorizada y redes de varias capas, y muestra su conexión con los kernels. Al final adelanta que backpropagation se verá en la próxima clase.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Regresión lineal y MSE, Kernel methods y feature map, Gradient descent, Stochastic gradient descent (SGD), Mini-batch gradient descent, Epoch, Función de activación ReLU, Hidden units y capas ocultas, Vectorización y pesos por capa, Representation learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZMxfDWPXmjc) | **Introducción y motivación con GPT-3 y DALL-E 2** | Presentación de la clase y ejemplos de modelos grandes como GPT-3 y DALL-E 2, junto con aplicaciones potenciales del deep learning. |
| [02:38](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=158s) | **Repaso de regresión lineal y modelos kernel** | Se recuerdan la predicción lineal, la función de costo y el rol del feature map en los modelos kernel, lineales en parámetros pero no en los inputs. |
| [08:36](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=516s) | **Función de costo MSE para modelos no lineales** | Se define el costo para un modelo no lineal como error cuadrático medio, promediado sobre todo el dataset, y se comenta la convención de la constante 1/n. |
| [11:19](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=679s) | **Gradient descent completo y stochastic gradient descent** | Se explica por qué la actualización de gradient descent usa todo el dataset, en contraste con SGD, que actualiza con un solo ejemplo por vez. |
| [15:09](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=909s) | **Epochs y muestreo con y sin reemplazo** | Se define qué es una epoch y se diferencia el muestreo con reemplazo del sin reemplazo en SGD, con preguntas de la clase sobre cada caso. |
| [18:33](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=1113s) | **Mini-batch gradient descent y elección del batch size** | Se presenta el cálculo de b gradientes en paralelo por GPU, la elección empírica del batch size y su relación con el rendimiento, con preguntas de los alumnos. |
| [23:57](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=1437s) | **Límites de la regresión lineal en precios de casas** | Se motiva el paso a redes con el ejemplo de precios de casas, señalando dos problemas del modelo lineal: la relación no lineal y la posibilidad de precios negativos. |
| [27:40](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=1660s) | **ReLU como función de activación no lineal** | Se define ReLU como max(0, wx+b), se explica que es una activación no lineal que da la expresividad a la red y se responden preguntas sobre las activaciones. |
| [33:24](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=2004s) | **Variables intermedias diseñadas con conocimiento previo** | Se construye una red de dos capas con variables intermedias como family size, walkability y school quality, usando conocimiento previo para definir la estructura. |
| [42:47](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=2567s) | **Red fully-connected y notación vectorial** | Cada hidden unit depende de todos los inputs, sin estructura a priori, y se escribe la capa en notación vectorial con dimensiones de la matriz de pesos. |
| [50:15](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=3015s) | **Dos capas, pre-activaciones y vectorización** | Se introducen las pre-activaciones z y se muestra cómo la ReLU se aplica elemento a elemento, reescribiendo la red de dos capas en forma matricial para aprovechar GPUs. |
| [56:16](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=3376s) | **Redes de r capas y dimensiones de matrices de pesos** | Se generaliza la red a r capas, se nombran las matrices de pesos y bias, y se practican las dimensiones de W1 y W2 con preguntas de los alumnos. |
| [1:00:26](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=3626s) | **Sin activaciones, la red colapsa en un modelo lineal** | Se demuestra algebraicamente que sin ReLU la composición de capas es lineal en x, y se comentan otras activaciones como sigmoid y tanh. |
| [1:04:40](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=3880s) | **Conexión entre redes neuronales y kernels** | Se muestra que la última capa de la red equivale a un modelo kernel sobre el penúltimo layer, que a diferencia del kernel fijo es aprendido, y se introduce representation learning. |
| [1:09:36](https://www.youtube.com/watch?v=ZMxfDWPXmjc&t=4176s) | **Cierre y adelanto de backpropagation** | Se resumen los dos temas vistos, supervised learning no lineal y construcción de redes, y se anuncia que la próxima clase cubrirá backpropagation para calcular gradientes. |
