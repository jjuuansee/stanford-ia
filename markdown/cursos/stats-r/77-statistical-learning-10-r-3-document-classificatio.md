# Statistical Learning: 10.R.3 Document Classification

**STATS-R — Statistical Learning with R** · Clase 77 de 104 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=SFHNg2X9o60)

## Resumen

El video plantea la clasificación de reseñas de IMDb (sentimiento favorable o desfavorable) como un problema de clasificación de documentos. Se representa cada reseña con un modelo bag of words binario sobre un diccionario de 10.000 palabras, usando matrices dispersas. Después se comparan un lasso logistic regression con glmnet (alrededor de 88% de accuracy en validación) y una red neuronal de dos capas que hace overfitting rápido.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Clasificación de documentos, Bag of words binario, Diccionario de 10.000 palabras, One-hot encoding, Matriz dispersa (sparse matrix), Lasso logistic regression, glmnet y parámetro lambda, Conjunto de validación, Red neuronal de dos capas ocultas, Overfitting, Dropout, Accuracy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SFHNg2X9o60) | **Planteo del problema: reseñas de IMDb** | Se presenta el dataset de reseñas de IMDb como una tarea de clasificación de documentos según el sentimiento. |
| [00:34](https://www.youtube.com/watch?v=SFHNg2X9o60&t=34s) | **Modelo bag of words con diccionario de 10.000** | Se explica la representación binaria de cada documento según qué palabras del diccionario aparecen, limitado a las 10.000 más usadas. |
| [01:04](https://www.youtube.com/watch?v=SFHNg2X9o60&t=64s) | **Carga del dataset y decodificación de reseñas** | Se cargan los datos desde Keras, se miran los índices de las primeras palabras y se escribe una función para traducirlos a texto, considerando los tokens de padding. |
| [02:11](https://www.youtube.com/watch?v=SFHNg2X9o60&t=131s) | **One-hot encoding en formato de matriz dispersa** | Se escribe la función que convierte cada documento en un vector binario y se almacena en formato sparse porque casi todos los valores son cero. |
| [03:48](https://www.youtube.com/watch?v=SFHNg2X9o60&t=228s) | **Dimensiones, densidad y conjunto de validación** | Se verifican las dimensiones de la matriz (25.000 por 10.000), que solo tiene cerca de 1,3% de valores no nulos, y se separa una validación de 2.000 documentos. |
| [04:20](https://www.youtube.com/watch?v=SFHNg2X9o60&t=260s) | **Lasso logistic regression con glmnet y su accuracy** | Se ajusta una regresión logística con penalización lasso usando glmnet sobre la matriz sparse, se grafica la accuracy de validación según lambda y se llega a cerca de 88%. |
| [07:00](https://www.youtube.com/watch?v=SFHNg2X9o60&t=420s) | **Red neuronal de dos capas y overfitting temprano** | Se entrena una red neuronal con dos capas ocultas de 16 unidades, que alcanza cerca de 88-89% pero empieza a hacer overfitting rápido, y se discute que el dropout podría haber ayudado. |
| [08:06](https://www.youtube.com/watch?v=SFHNg2X9o60&t=486s) | **Evaluación en test y cierre** | Se aclara que hasta ahora se mostró la accuracy de validación y que la de test se obtiene corriendo el mismo programa con los datos de test. |
