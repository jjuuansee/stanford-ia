# Machine Learning 10 - Differentiable Programming

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 13 de 60 · 37 min · [Ver en YouTube](https://www.youtube.com/watch?v=c5btEEisp_g)

## Resumen

La clase introduce la programación diferenciable como una forma de construir modelos de deep learning componiendo funciones reutilizables con parámetros que se ajustan por backpropagation. Recorre la red feedforward, las CNN (Conv, MaxPool, AlexNet), las RNN y LSTM, el mecanismo de attention y el TransformerBlock, y cierra con BERT, language modeling y sequence-to-sequence.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** programación diferenciable, composición de funciones, FeedForward, backpropagation, Conv y MaxPool, AlexNet, EmbedToken, RNN y LSTM, attention y self-attention, residual connection y LayerNorm, TransformerBlock, BERT, language modeling, sequence-to-sequence

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=c5btEEisp_g) | **Introducción a la programación diferenciable** | Se presenta la idea de construir modelos componiendo funciones y se la relaciona con el deep learning y las computation graphs. |
| [01:05](https://www.youtube.com/watch?v=c5btEEisp_g&t=65s) | **Red feedforward de tres capas y función FeedForward** | Se descompone la red de tres capas en una función reutilizable que aplica matriz, bias y activación, con parámetros ajustados por backpropagation. |
| [04:54](https://www.youtube.com/watch?v=c5btEEisp_g&t=294s) | **Convoluciones y MaxPool para imágenes** | Se explica por qué las redes densas ignoran la estructura espacial y se presentan Conv con filtros y MaxPool como bloques básicos de las CNN. |
| [09:06](https://www.youtube.com/watch?v=c5btEEisp_g&t=546s) | **AlexNet como composición de módulos** | Se arma la arquitectura AlexNet de 2012 combinando capas convolucionales, MaxPool y FeedForward, sin especificar parámetros ni hiperparámetros. |
| [10:38](https://www.youtube.com/watch?v=c5btEEisp_g&t=638s) | **Question answering y embeddings de tokens** | Se plantea un ejemplo de question answering sobre SQuAD y se define EmbedToken como la búsqueda de vectores para tokens discretos. |
| [13:49](https://www.youtube.com/watch?v=c5btEEisp_g&t=829s) | **RNN, simple RNN y LSTM** | Se describe la RNN como lectura secuencial que actualiza un estado oculto, junto con el problema del vanishing gradient y la solución de LSTM. |
| [17:30](https://www.youtube.com/watch?v=c5btEEisp_g&t=1050s) | **Collapse y clasificación de texto** | Se muestran formas de colapsar una secuencia de vectores en uno (primero, último o promedio) para armar un clasificador de texto. |
| [19:40](https://www.youtube.com/watch?v=c5btEEisp_g&t=1180s) | **Attention y self-attention** | Se explica el cálculo de attention con queries, keys y values, softmax, múltiples heads y self-attention para contextualizar cada vector de la secuencia. |
| [26:02](https://www.youtube.com/watch?v=c5btEEisp_g&t=1562s) | **AddNorm, residual connections y TransformerBlock** | Se introducen residual connections y LayerNorm para entrenar más fácilmente, y se arma el TransformerBlock con attention y FeedForward. |
| [29:43](https://www.youtube.com/watch?v=c5btEEisp_g&t=1783s) | **BERT como modelo preentrenado con TransformerBlocks** | Se describe BERT como una pila de 24 TransformerBlocks que sirve para clasificación y question answering. |
| [31:18](https://www.youtube.com/watch?v=c5btEEisp_g&t=1878s) | **GenerateToken y language modeling** | Se define GenerateToken como el inverso de EmbedToken y se construye un modelo de lenguaje que predice el siguiente token. |
| [33:27](https://www.youtube.com/watch?v=c5btEEisp_g&t=2007s) | **Sequence-to-sequence con modelos de lenguaje** | Se muestra cómo generar una secuencia de salida token a token condicionada por la entrada, aplicable a traducción, resumen y semantic parsing. |
| [35:37](https://www.youtube.com/watch?v=c5btEEisp_g&t=2137s) | **Resumen y cierre de la clase** | Se resumen los módulos vistos, se menciona el entrenamiento con SGD y se destaca la importancia de entender el type signature de cada función. |
