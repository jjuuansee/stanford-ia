# sst.py

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 16 de 63 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=_T5q5fIfzww)

## Resumen

Christopher Potts presenta el módulo sst.py del curso CS224U, que reúne herramientas para trabajar con el Stanford Sentiment Treebank. Explica cómo cargar los datos, definir feature functions y wrappers de modelos, usar sst.experiment para correr experimentos completos y convertir features a matrices con DictVectorizer.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Stanford Sentiment Treebank, sst.train_reader, include_subtrees, dedup, feature function (unigrams_phi), model wrapper (fit_softmax_classifier), LogisticRegression, sst.experiment, macro F1, DictVectorizer, fit_transform vs. transform, tratamiento de features no vistas en test

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_T5q5fIfzww) | **Introducción: objetivos y buenas prácticas de código** | Potts plantea que el objetivo es familiarizar con sst.py para la tarea y mostrar cómo armar una infraestructura que permita correr muchos experimentos sin introducir bugs. |
| [01:08](https://www.youtube.com/watch?v=_T5q5fIfzww&t=68s) | **Carga del train set con sst.train_reader** | Se explican los parámetros include_subtrees y dedup y cómo cambian el tamaño y la composición del conjunto de entrenamiento. |
| [01:41](https://www.youtube.com/watch?v=_T5q5fIfzww&t=101s) | **Inspección de registros y distribución de etiquetas** | Se muestra un registro como diccionario con ID, texto, etiqueta e is_subtree, y se revisa cómo varía la distribución de etiquetas según los flags, incluyendo el dev reader. |
| [02:44](https://www.youtube.com/watch?v=_T5q5fIfzww&t=164s) | **Feature function unigrams_phi y su contrato** | Una feature function recibe un string y devuelve un diccionario de conteos de unigramas con tokenización simple (minúsculas y split por espacios). |
| [03:48](https://www.youtube.com/watch?v=_T5q5fIfzww&t=228s) | **Model wrapper fit_softmax_classifier con LogisticRegression** | Se envuelve el fit de un LogisticRegression de scikit-learn en una función que deja espacio para extender el flujo experimental. |
| [04:50](https://www.youtube.com/watch?v=_T5q5fIfzww&t=290s) | **sst.experiment: entradas y parámetros opcionales** | Se describen los argumentos principales (datos de entrenamiento, feature function, wrapper, assess_dataframes, score, verbose y vectorize) y cuándo conviene desactivar la vectorización. |
| [05:54](https://www.youtube.com/watch?v=_T5q5fIfzww&t=354s) | **Macro F1 como métrica principal del curso** | Se justifica el macro F1 porque pesa todas las clases por igual y equilibra precision y recall, y se reporta un valor de 51.3 para el experimento. |
| [06:56](https://www.youtube.com/watch?v=_T5q5fIfzww&t=416s) | **Diccionario de resultados y datos crudos del experimento** | El retorno de sst.experiment guarda modelo, features, datos de entrenamiento y evaluación, predicciones, métricas y los ejemplos originales para análisis de errores. |
| [07:59](https://www.youtube.com/watch?v=_T5q5fIfzww&t=479s) | **Resumen visual de sst.experiment como flujo completo** | Se recapitulan las piezas necesarias: carga de librerías, puntero a los datos, feature function y model wrapper. |
| [08:29](https://www.youtube.com/watch?v=_T5q5fIfzww&t=509s) | **DictVectorizer: de diccionarios a matrices de features** | Se muestra cómo fit_transform convierte una lista de diccionarios de conteos en una matriz donde cada columna es una feature única. |
| [10:14](https://www.youtube.com/watch?v=_T5q5fIfzww&t=614s) | **Transform sobre datos de test y features no vistas** | Se explica que transform alinea los datos de test con el espacio de entrenamiento y descarta las features nuevas, como la D del ejemplo. |
| [11:16](https://www.youtube.com/watch?v=_T5q5fIfzww&t=676s) | **Error frecuente: no volver a llamar fit_transform** | Llamar fit_transform sobre los datos de test cambia el espacio de features y rompe el modelo entrenado, por eso la regla es fit_transform en train y transform en test. |
