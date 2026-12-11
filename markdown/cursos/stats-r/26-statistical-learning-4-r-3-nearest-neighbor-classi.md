# Statistical Learning: 4.R.3 Nearest Neighbor Classification

**STATS-R — Statistical Learning with R** · Clase 26 de 104 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=JRxKBj5ArgU)

## Resumen

El video presenta k-nearest neighbors (KNN) para clasificación en R, usando el paquete class y el dataset de mercado de acciones. Se construye una matriz con los rezagos lag 1 y lag 2, se separa entrenamiento (años anteriores a 2005) y prueba, y se ajusta un KNN con k=1, que obtiene una precisión de 0.5, es decir, no es mejor que tirar una moneda. Termina proponiendo probar distintos valores de k.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** k-nearest neighbors (KNN), Clasificación por vecino más cercano, Distancia euclidiana, Paquete class en R, Matriz de predictores (Xlag), Partición train / test por año, Variable de respuesta direction, Matriz de confusión, Hiperparámetro k, Desempeño igual al azar (0.5)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JRxKBj5ArgU) | **Introducción al clasificador KNN** | Se presenta KNN como una regla de clasificación muy simple y, según el orador, muchas veces efectiva, por lo que conviene tenerla en la caja de herramientas. |
| [00:32](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=32s) | **Carga de librería class y ayuda** | Se carga el paquete class en RStudio y se consulta el archivo de ayuda de knn, que tiene un formato distinto al de LDA porque no usa fórmulas. |
| [01:05](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=65s) | **Argumentos de knn y attach del dataset** | Se explican los argumentos de knn (x de entrenamiento, x de prueba, etiquetas de entrenamiento y valor de k) y se hace attach de stock market para acceder a las variables por nombre. |
| [02:06](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=126s) | **Armado de la matriz Xlag y partición** | Se crea la matriz Xlag con cbind usando lag 1 y lag 2, se verifican las primeras cinco filas y se define la variable train como year menor a 2005. |
| [03:09](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=189s) | **Llamada a knn con k igual a 1** | Se llama a knn indexando Xlag con train para entrenar y con not train para probar, usando direction como respuesta y k=1. |
| [03:42](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=222s) | **Cómo funciona el vecino más cercano** | Se explica el algoritmo: para clasificar un punto nuevo se busca en el espacio de features el observación de entrenamiento más cercana por distancia euclidiana y se le asigna su clase. |
| [04:14](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=254s) | **Matriz de confusión y desempeño de 0.5** | Se cruzan las predicciones de knn.pred con la respuesta real de los datos de prueba, y la tasa de aciertos da exactamente 0.5, es decir, el modelo no aporta nada respecto de tirar una moneda. |
| [04:48](https://www.youtube.com/watch?v=JRxKBj5ArgU&t=288s) | **Próximos pasos: probar distintos valores de k** | Se sugiere probar KNN con múltiples valores de k como ejercicio, y se remite a los ejemplos al final del capítulo. |
