# Statistical Learning: 10.4 Recurrent Neural Networks

**STATS-PY — Statistical Learning with Python** · Clase 75 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=MexNVKPwu7g)

## Resumen

Se introducen las redes neuronales recurrentes (RNN) para modelar datos secuenciales, donde el orden importa, y se explica su arquitectura con estados ocultos y pesos compartidos. Luego se aplican al problema de sentiment en reseñas de IMDB, comparando una RNN simple, word embeddings preentrenados y una LSTM con métodos más simples como glmnet.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** RNN (redes neuronales recurrentes), Datos secuenciales, Estado oculto (hidden state), Pesos compartidos entre pasos, Padding de secuencias, One-hot encoding, Word embeddings preentrenados, word2vec y GloVe, LSTM (memoria de corto y largo plazo), Sentiment analysis en IMDB, Función de pérdida recursiva, Comparación con métodos simples

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MexNVKPwu7g) | **Motivación: datos que llegan como secuencias** | Se presentan ejemplos de secuencias como documentos, series de tiempo, habla y escritura, donde el orden de los elementos tiene significado y las RNN construyen una memoria del pasado. |
| [01:04](https://www.youtube.com/watch?v=MexNVKPwu7g&t=64s) | **Notación de secuencias y de la respuesta** | Se define la observación como una secuencia de vectores X1 a Xl y la respuesta Y, que puede ser un valor único o también una secuencia como en la traducción. |
| [02:04](https://www.youtube.com/watch?v=MexNVKPwu7g&t=124s) | **Arquitectura de la RNN simple y pesos compartidos** | Se muestra el diagrama con la entrada, la secuencia de activaciones A que se transmiten paso a paso y la salida, usando los mismos pesos en cada paso, de ahí el nombre recurrente. |
| [05:20](https://www.youtube.com/watch?v=MexNVKPwu7g&t=320s) | **Parámetros B, U y W y ecuación de activación** | Se identifican los parámetros a aprender (B, U y W) y se escribe la ecuación de la activación con sesgo, combinación lineal de la entrada y del estado anterior, y una no linealidad como ReLU. |
| [06:55](https://www.youtube.com/watch?v=MexNVKPwu7g&t=415s) | **Diferencias con el modelo bag of words** | Se responde una pregunta sobre cómo la RNN tiene en cuenta el orden de las palabras, a diferencia del modelo bag of words, y se mencionan variantes con más capas ocultas. |
| [08:01](https://www.youtube.com/watch?v=MexNVKPwu7g&t=481s) | **Pérdida y dependencia recursiva de los pasos** | Se plantea la pérdida de error cuadrático usando solo la última activación, y se explica que las activaciones se definen recursivamente, por lo que al estimar los parámetros hay que considerar toda la secuencia. |
| [09:04](https://www.youtube.com/watch?v=MexNVKPwu7g&t=544s) | **Preparación de reseñas IMDB con padding** | Se fija la longitud de cada reseña en 500 palabras mediante truncado o padding, y se representa cada palabra con un vector one-hot de dimensión 10.000, muy esparso. |
| [10:08](https://www.youtube.com/watch?v=MexNVKPwu7g&t=608s) | **Word embeddings como representación densa** | Se reemplaza el one-hot por embeddings preentrenados de dimensión mucho menor, que capturan relaciones semánticas y sinónimos, disponibles en word2vec y GloVe. |
| [12:47](https://www.youtube.com/watch?v=MexNVKPwu7g&t=767s) | **Resultados de la RNN simple y de la LSTM** | La RNN con embeddings da 76% de accuracy, decepcionante frente al 89% previo, y una LSTM con memoria de corto y largo plazo mejora a 87%, cerca del 88% de glmnet pero con entrenamiento mucho más lento. |
| [13:49](https://www.youtube.com/watch?v=MexNVKPwu7g&t=829s) | **IMDB como benchmark y leaderboard de RNN** | Se aclara que estas reseñas son un benchmark habitual para nuevas arquitecturas RNN, que el mejor resultado reportado ronda el 95% con redes mucho más complejas, y se remite a la sección 10.5.1 del libro. |
| [14:19](https://www.youtube.com/watch?v=MexNVKPwu7g&t=859s) | **Redes profundas versus métodos más simples** | Se advierte que las redes profundas no siempre superan a métodos más simples, que suelen ser igual de buenos y mucho más fáciles de entender, y que estos resultados se publican menos. |
