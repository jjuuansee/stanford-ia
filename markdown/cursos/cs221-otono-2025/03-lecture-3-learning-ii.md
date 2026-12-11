# Lecture 3: Learning II

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 3 de 20 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=Mbe5ICIUw5Q)

## Resumen

Clase de CS221 sobre clasificación lineal, continuación de regresión lineal. Se explica por qué la 0-1 loss no se puede optimizar con gradient descent y se pasa a la logistic loss (maximum likelihood), luego se extiende a multiclase con softmax y cross-entropy. Cierra con la representación de texto como tensores: tokenización, one-hot y bag of words.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** clasificación binaria, decision boundary, logit, margin, 0-1 loss, logistic function, logistic loss, maximum likelihood, softmax, cross-entropy, tokenización, bag of words

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Mbe5ICIUw5Q) | **Introducción a la clasificación lineal** | Se repasa la regresión lineal y se define la tarea de clasificación con ejemplos como imágenes y sentiment, y la salida binaria con -1/+1. |
| [02:46](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=166s) | **Predictores y decision boundary** | Se muestra un predictor lineal a mano con su logit, y cómo la decision boundary separa las clases positivas y negativas en el espacio de entrada. |
| [05:58](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=358s) | **Datos de entrenamiento y las tres preguntas** | Se plantea el problema de aprendizaje y las tres preguntas: hypothesis class, función de pérdida y algoritmo de optimización. |
| [08:34](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=514s) | **Hypothesis class: clasificadores lineales** | Se parametriza el clasificador con weight vector y bias, y se discute por qué los clasificadores lineales son expresivos en alta dimensión. |
| [12:45](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=765s) | **Squared loss y 0-1 loss** | Se explica por qué la squared loss no encaja bien en clasificación y se define la 0-1 loss como error de clasificación. |
| [20:06](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=1206s) | **Margin y training loss como error rate** | Se reescribe la 0-1 loss en términos del margin y se resume la relación entre logit, margin y training loss. |
| [25:57](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=1557s) | **Por qué falla gradient descent con 0-1 loss** | El gradiente de la 0-1 loss es cero casi en todos lados, así que hay que pasar a clasificadores probabilísticos. |
| [31:54](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=1914s) | **La función logística** | Se presenta la función logística que mapea logits a probabilidades, con sus propiedades, interpretación como log-odds y su derivada. |
| [38:16](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=2296s) | **Maximum likelihood y logistic loss** | Se interpreta la salida como distribución sobre clases y se deriva la logistic loss como menos log de la probabilidad del target. |
| [46:19](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=2779s) | **Gradiente y entrenamiento con logistic loss** | Se calcula el gradiente de la logistic loss, se corre gradient descent y se observa la learning curve y el decision boundary final. |
| [53:25](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=3205s) | **Clasificación multiclase y softmax** | Se extiende a K clases con un weight vector por clase y se usa softmax para convertir los logits en una distribución. |
| [59:51](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=3591s) | **Cross-entropy y cross-entropy loss** | Se define cross-entropy entre distribución target y predicha, y se ve que con one-hot equivale a la logistic loss generalizada. |
| [1:05:50](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=3950s) | **Tokenización y one-hot para texto** | Se convierten strings en tensores mediante vocabulario, tokenización (incluido BPE) y representación one-hot. |
| [1:09:37](https://www.youtube.com/watch?v=Mbe5ICIUw5Q&t=4177s) | **Bag of words y resumen** | Se promedian los vectores one-hot en un bag of words, con sus pros y contras, y se resume la clase. |
