# Statistical Learning: 10.3 Document Classification

**STATS-PY — Statistical Learning with Python** · Clase 74 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=Zw3L-0ZP_DA)

## Resumen

La clase presenta la clasificación de documentos con el corpus IMDb de 50.000 reseñas etiquetadas como positivas o negativas. Explica la representación bag of words con un vocabulario de 10.000 palabras y compara un lasso logístico con una red neuronal de dos capas, que rinden casi igual. Cierra con la observación de que glmnet es mucho más rápido porque aprovecha la sparsity de la matriz X.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Clasificación de sentimiento, Corpus IMDb, Bag of words, Matriz sparse, Unigrams y bigrams, Lasso logístico, Regularización y camino de lambda, glmnet, Red neuronal de dos capas, Gradient descent y epochs, Overfitting, Sparsity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Zw3L-0ZP_DA) | **Corpus IMDb y clasificación de sentimiento** | Se presenta el corpus IMDb de 50.000 reseñas etiquetadas como positivas o negativas y la dificultad de captar sarcasmo y matices del lenguaje. |
| [02:06](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=126s) | **Representación bag of words** | Cada reseña se convierte en un vector binario de 10.000 posiciones según las palabras más frecuentes, formando una matriz X sparse de n por p. |
| [03:40](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=220s) | **Unigrams y bigrams** | Se explica que el bag of words usa unigrams y que los bigrams y m-grams generan muchas más variables, aunque no se usan en la clase. |
| [04:44](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=284s) | **Resultados del lasso logístico con glmnet** | Se muestran las curvas de accuracy de entrenamiento, validación y test en función de -log(lambda), con una precisión cercana al 90%. |
| [05:44](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=344s) | **Entrenamiento de la red neuronal por epochs** | Se describe el entrenamiento con gradient descent a lo largo de 20 epochs, donde la validación empieza a sobreajustar y el error de entrenamiento sube como forma de regularización. |
| [06:47](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=407s) | **Lasso vs red neuronal: interacciones y sobreajuste** | Se discute si la red supera al lasso, concluyendo que rinden prácticamente igual, y se explica que la red captura no linealidades e interacciones de palabras. |
| [07:20](https://www.youtube.com/watch?v=Zw3L-0ZP_DA&t=440s) | **Eficiencia de glmnet por la sparsity** | Se concluye que glmnet es mucho más rápido que la red porque explota los ceros de la matriz X. |
