# Lecture 7 – Vanishing Gradients, Fancy RNNs

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 7 de 22 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=QEw0qEa0E50)

## Resumen

La clase explica el problema del vanishing gradient en las RNN: por qué los gradientes se achican al propagarse hacia atrás y por qué eso impide aprender dependencias de largo alcance, como la concordancia sintáctica. A partir de ahí presenta soluciones como el gradient clipping, las compuertas de LSTM y GRU, las skip connections, y termina con RNN bidireccionales y multicapa.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Vanishing gradient, Exploding gradient, Regla de la cadena en RNN, Norma de la matriz de pesos Wh, Gradient clipping, LSTM y cell state, Compuertas forget, input y output, GRU y update gate, Recencia sintáctica vs. secuencial, Skip connections y residual connections, RNN bidireccional, RNN multicapa (stacked RNN)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QEw0qEa0E50) | **Anuncios del curso y plan de la clase** | Se presentan los anuncios sobre el assignment 4 (NMT en Azure), los proyectos finales y el esquema general de la clase. |
| [04:50](https://www.youtube.com/watch?v=QEw0qEa0E50&t=290s) | **Gradientes que se achican al propagarse hacia atrás** | Se usa la regla de la cadena sobre una RNN de cuatro pasos para mostrar cómo el producto de gradientes intermedios puede volverse muy pequeño. |
| [08:00](https://www.youtube.com/watch?v=QEw0qEa0E50&t=480s) | **Rol de la matriz de pesos Wh en el gradiente** | Se analiza cómo Wh elevada a la cantidad de pasos y las normas de las matrices controlan el encogimiento exponencial del gradiente. |
| [11:08](https://www.youtube.com/watch?v=QEw0qEa0E50&t=668s) | **Por qué el vanishing gradient es un problema** | Se explica que la señal de las dependencias lejanas queda opacada por la de los pasos cercanos, y que no se puede distinguir si no hay relación o si el modelo no la captura. |
| [16:25](https://www.youtube.com/watch?v=QEw0qEa0E50&t=985s) | **Ejemplos de dependencias largas en modelado de lenguaje** | Se ilustra con el caso de 'tickets' y con la concordancia 'the writer of the books is', mostrando el conflicto entre recencia sintáctica y secuencial. |
| [20:34](https://www.youtube.com/watch?v=QEw0qEa0E50&t=1234s) | **Exploding gradients y gradient clipping** | Se explica por qué gradientes enormes generan actualizaciones de SGD desastrosas (NaNs) y cómo el clipping reescala la norma del gradiente sin cambiar su dirección. |
| [29:34](https://www.youtube.com/watch?v=QEw0qEa0E50&t=1774s) | **Motivación del LSTM y sus compuertas** | Se propone una memoria separada (cell state) que se lee, escribe y borra mediante compuertas dinámicas entre 0 y 1. |
| [33:22](https://www.youtube.com/watch?v=QEw0qEa0E50&t=2002s) | **Ecuaciones del LSTM y diagrama paso a paso** | Se recorren las ecuaciones de forget, input y output gate, la actualización del cell state y el diagrama de Chris Olah de un timestep. |
| [40:41](https://www.youtube.com/watch?v=QEw0qEa0E50&t=2441s) | **Cómo el LSTM mitiga el vanishing gradient** | Se explica que con la compuerta de olvido en 'recordar' el cell state funciona como una conexión de atajo que preserva información y gradientes. |
| [44:24](https://www.youtube.com/watch?v=QEw0qEa0E50&t=2664s) | **LSTM en la práctica y auge de los transformers** | Se muestran los logros de LSTM entre 2013 y 2015 y, usando los reportes de WMT 2016 y 2018, cómo los transformers reemplazaron a las RNN. |
| [46:29](https://www.youtube.com/watch?v=QEw0qEa0E50&t=2789s) | **GRU como alternativa más simple al LSTM** | Se describen las compuertas update y reset, la combinación de olvido y escritura en una sola compuerta, y la comparación práctica con LSTM. |
| [52:48](https://www.youtube.com/watch?v=QEw0qEa0E50&t=3168s) | **Vanishing gradient en redes profundas y skip connections** | Se muestra que el problema existe en feed-forward y CNN, y se presentan residual connections, DenseNet y highway connections como soluciones. |
| [58:29](https://www.youtube.com/watch?v=QEw0qEa0E50&t=3509s) | **RNN bidireccionales y contexto izquierdo-derecho** | Se motiva con 'terribly exciting' para usar contexto a ambos lados, se describe la arquitectura forward-backward con concatenación y se aclara cuándo no aplica (modelado de lenguaje). |
| [1:06:59](https://www.youtube.com/watch?v=QEw0qEa0E50&t=4019s) | **RNN multicapa o apiladas** | Se explica cómo apilar capas de RNN para obtener representaciones más complejas, con el orden de cómputo y las limitaciones de profundidad por la secuencialidad. |
| [1:12:11](https://www.youtube.com/watch?v=QEw0qEa0E50&t=4331s) | **Recomendaciones prácticas para los proyectos** | Se resumen los consejos: preferir LSTM o GRU, hacer clipping de gradientes, usar bidireccionalidad cuando sea posible y considerar skip connections en RNN profundas. |
