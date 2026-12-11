# Lecture 6 - Sequence to Sequence Models

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 6 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw)

## Resumen

Segunda parte de la clase sobre modelos de lenguaje y redes recurrentes: se evalúa el modelo con perplexity, se explican los problemas de vanishing y exploding gradients en RNN y cómo el LSTM los mitiga con compuertas y una memoria aditiva. Termina con la traducción automática, desde los enfoques estadísticos hasta la arquitectura encoder-decoder (seq2seq).

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** language models, perplexity, cross-entropy, vanishing gradients, exploding gradients, gradient clipping, LSTM, forget / input / output gates, cell state, residual connections, bidirectional RNN, encoder-decoder, neural machine translation, statistical machine translation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw) | **Repaso de language models y RNN** | Se recuerda qué es un language model y qué es una RNN, y se anticipa el plan de LSTM y traducción automática. |
| [02:10](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=130s) | **Evaluación de modelos de lenguaje con perplexity** | Se explica que un buen modelo asigna alta probabilidad a texto humano y que perplexity es la exponencial de la cross-entropy. |
| [05:20](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=320s) | **Origen histórico de la perplexity y progreso** | Se cuenta por qué se usa perplexity desde la época de IBM y se comparan números de n-gramas, RNN y LSTM. |
| [08:25](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=505s) | **Vanishing gradients en RNN simples** | Se muestra con la regla de la cadena por qué el gradiente se achica al propagarse hacia atrás y por qué eso impide aprender dependencias largas. |
| [17:28](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1048s) | **Exploding gradients y gradient clipping** | Se explica el problema de los gradientes que explotan y la solución práctica de recortar la norma del gradiente. |
| [20:09](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1209s) | **Por qué el RNN simple no retiene memoria** | Se explica que el hidden state se reescribe en cada paso, lo que hace difícil conservar información, y se discuten preguntas sobre las no linealidades. |
| [22:49](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1369s) | **Historia del LSTM y sus creadores** | Se presentan Hochreiter, Schmidhuber, Gers, Graves e Hinton y cómo el LSTM llegó a dominar a mediados de los 2010. |
| [28:43](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1723s) | **Arquitectura del LSTM: compuertas y cell state** | Se describen las compuertas forget, input y output, el cell state y el hidden state, con las ecuaciones de actualización. |
| [36:55](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2215s) | **Visualización del LSTM y preguntas sobre compuertas** | Se muestra el diagrama de la celda LSTM y se responde por qué hace falta la output gate y la tanh. |
| [41:18](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2478s) | **Actualización aditiva y flujo de gradientes** | Se explica que la suma en el cell state permite preservar información y evita el vanishing gradient. |
| [43:31](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2611s) | **Gradientes en redes profundas y conexiones residuales** | Se muestra que el mismo problema aparece en redes profundas y se presentan residual networks, DenseNet y HighwayNet como soluciones. |
| [48:18](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2898s) | **Usos de RNN en NLP: tagging, clasificación y bidireccionales** | Se repasan aplicaciones como POS tagging, NER, clasificación de sentimiento, bidirectional LSTM y RNN apiladas. |
| [55:10](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=3310s) | **Historia de la traducción automática y sus fracasos** | Se cuenta cómo la traducción automática nació en la Guerra Fría y por qué los primeros enfoques basados en reglas no funcionaron. |
| [59:26](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=3566s) | **Traducción estadística y descomposición con Bayes** | Se explica el modelo de traducción estadística que separa el modelo de traducción del modelo de lenguaje del idioma destino, y se muestra un ejemplo de error de Google Translate. |
| [1:05:21](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=3921s) | **Neural machine translation con arquitectura seq2seq** | Se presenta la traducción neuronal como un sistema end-to-end con un encoder LSTM y un decoder LSTM condicionado por el estado final. |
| [1:10:08](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4208s) | **Encoder-decoder frente a redes profundas y entrenamiento** | Se explica el entrenamiento con corpus paralelo y por qué un encoder-decoder maneja mejor los cambios de orden y longitud que una red profunda. |
| [1:13:52](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4432s) | **NMT como primer gran éxito del deep learning en NLP** | Se describe cómo la NMT superó en pocos años a los sistemas estadísticos y se desplegó en Google y otras empresas. |
| [1:16:31](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4591s) | **Cierre y resumen de la clase** | Se resumen las ideas clave: LSTM, gradient clipping, bidirectional LSTM y encoder-decoder para NMT. |
