# Statistical Learning: 10.Py Document Classification and Recurrent Neural Networks

**STATS-PY — Statistical Learning with Python** · Clase 82 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=RM-MkwkGUSI)

## Resumen

La clase compara modelos para clasificar reseñas de películas de IMDb como positivas o negativas. Empieza con un bag of words y un perceptrón multicapa, lo contrasta con regresión logística con LASSO y termina con una red recurrente LSTM con embeddings. La conclusión es que los modelos más complejos no siempre rinden mejor que los lineales.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** bag of words, clasificación binaria, IMDb sentiment, red neuronal con una capa oculta, LASSO, matrices sparse, solution path, regularización, embeddings, one-hot encoding, padding y truncado de secuencias, LSTM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RM-MkwkGUSI) | **Problema IMDb y representación bag of words** | Se presenta la clasificación de reseñas de películas usando un bag of words con un diccionario de 10.000 palabras. |
| [01:03](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=63s) | **Red neuronal con una capa oculta** | Se especifica una red de una capa oculta con 16 unidades y entrada de 10.000 features, adaptada a clasificación binaria en Torch. |
| [02:41](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=161s) | **Resultados del bag of words y matrices sparse** | El modelo alcanza unos 85% de accuracy y se explica por qué conviene usar matrices sparse con datos anchos y mayormente en cero. |
| [04:15](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=255s) | **LASSO frente a la red neuronal según lambda** | Se compara el solution path del LASSO con la curva de épocas de la red, mostrando que la red no siempre aporta una mejora clara. |
| [05:51](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=351s) | **Introducción a LSTM y representación secuencial** | Se presenta la LSTM como red recurrente y se explica que los documentos deben representarse como secuencias de 500 palabras con padding o truncado. |
| [07:26](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=446s) | **Embedding y LSTM implementados en código** | Se describe la capa de embedding de 10.000 a 32 dimensiones, con unos 320.000 parámetros, seguida de la LSTM y la salida binaria. |
| [08:28](https://www.youtube.com/watch?v=RM-MkwkGUSI&t=508s) | **Resultados de la LSTM y conclusión sobre complejidad** | La LSTM logra unos 85% de accuracy en test, similar al bag of words, y se concluye que los modelos complejos no siempre superan a los lineales. |
