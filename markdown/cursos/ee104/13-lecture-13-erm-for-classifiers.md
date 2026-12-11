# Lecture 13 - erm for classifiers

**EE104 — Introduction to Machine Learning** · Clase 13 de 19 · 35 min · [Ver en YouTube](https://www.youtube.com/watch?v=jqTsIHFQOX8)

## Resumen

La clase explica cómo ajustar clasificadores mediante minimización del riesgo empírico (ERM). Se muestra cómo embeber la variable objetivo categórica en R^m, cómo desembeberla con el vecino más cercano y qué funciones de pérdida usar. Cierra con el caso de least squares y la ponderación de errores tipo Neyman-Pearson mediante κ.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Embedding de variables categóricas, Representantes y constelación de representantes, One-hot embedding, Reduced one-hot embedding, Unembedding por vecino más cercano, Regiones de decisión y argmax, Predictor paramétrico (árbol, red neuronal, lineal), Pérdida cuadrática por clase, ERM regularizado, Least squares classifier, Criterio Neyman-Pearson y pesos κ, Matriz de confusión

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jqTsIHFQOX8) | **Introducción a ERM para clasificadores** | Se presenta la sección como paralela a la de regresión por ERM y se anticipan los dos problemas a resolver para clasificar. |
| [00:35](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=35s) | **Embedding de categorías y representantes** | Se define la variable objetivo categórica, su embedding en R^m y el conjunto de representantes, con ejemplos binarios y tipo Word2vec. |
| [03:16](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=196s) | **Embeddings one-hot y reduced one-hot** | Se explican el one-hot embedding con vectores unitarios y su versión reducida con K−1 dimensiones, usando el caso booleano y el de yes/maybe/no. |
| [04:54](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=294s) | **Pipeline del predictor y necesidad de unembedding** | Se describe el flujo embed, predecir y desembeber, y se explica que la predicción debe volver a una categoría válida. |
| [08:11](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=491s) | **Unembedding por vecino más cercano** | Se define Psi dagger como la elección de la categoría cuyo representante está más cerca de y hat, con ejemplo booleano de signo. |
| [10:23](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=623s) | **Regiones de decisión y argmax en one-hot** | En el plano de one-hot se muestra cómo las regiones se separan por componentes, y se demuestra algebraicamente que el unembedding equivale a tomar el argmax. |
| [14:34](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=874s) | **Reduced one-hot y regiones en el plano** | Se aplica el reduced one-hot a yes/maybe/no y se generaliza a diagramas de Voronoi para embeddings en dimensiones mayores. |
| [16:47](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1007s) | **Predictores paramétricos: árboles, redes y lineal** | Se presenta g_θ como árbol de clasificación, red neuronal o predictor lineal, y cómo θ se elige por ERM con los datos de entrenamiento. |
| [19:33](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1173s) | **Funciones de pérdida para clasificadores** | Se explica que la pérdida depende de y hat y de la categoría verdadera, y que puede pensarse como K funciones de pérdida distintas. |
| [22:48](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1368s) | **Pérdida cuadrática y ERM regularizado** | Se muestra la pérdida cuadrática en el caso booleano, se define ERM y ERM regularizado con hiperparámetro λ y se advierte que suele requerirse optimización numérica. |
| [24:28](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1468s) | **Least squares classifier en casos booleano y 2D** | Se ajusta una recta a etiquetas ±1 por mínimos cuadrados, y se muestra en 2D cómo el borde de decisión es donde y hat es cero. |
| [29:28](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1768s) | **Criterio Neyman-Pearson con pérdida ponderada** | Se define el criterio ponderado κ por tipo de error y cómo escalar la pérdida cuadrática para penalizar más los falsos negativos. |
| [33:10](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=1990s) | **Efecto de κ sobre el borde y los errores** | Con curvas ROC y ejemplos de κ = 0.4 y κ = 4 se muestra cómo el borde se mueve según la preferencia por tipo de error. |
| [34:16](https://www.youtube.com/watch?v=jqTsIHFQOX8&t=2056s) | **Resumen del clasificador y ERM** | Se resumen las definiciones de clasificador binario y multiclase, la matriz de confusión, el embedding, el unembedding y se anticipa la siguiente sección sobre pérdidas especiales. |
