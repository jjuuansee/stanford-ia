# Statistical Learning: 4.Py K-Nearest Neighbors (KNN)

**STATS-PY — Statistical Learning with Python** · Clase 32 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=yLEx1FnYyOo)

## Resumen

El video presenta el clasificador K-Nearest Neighbors (KNN) con scikit-learn y muestra cómo su rendimiento depende del número de vecinos, con riesgo de overfitting en datasets chicos. Luego aplica el método al dataset Caravan, un problema muy desbalanceado, usando features estandarizadas y un for loop para elegir el valor de K. Cierra el lab con una tarea offline sobre regresión de Poisson.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** K-Nearest Neighbors (KNN), Número de vecinos (K), Overfitting y varianza, Test accuracy, Dataset desbalanceado, Estandarización de features, StandardScaler, Transformer (fit / transform), Train / test split, Matriz de confusión, Tuning parameter, Baseline sin features

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yLEx1FnYyOo) | **KNN en sklearn con un solo vecino** | Se introduce KNN como último clasificador del lab, con la misma estructura de fit, predict y matriz de confusión que LDA y QDA, y con 1 vecino se obtiene cerca de 50% de test accuracy. |
| [00:32](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=32s) | **Flexibilidad, varianza y prueba con tres vecinos** | Se explica que KNN con pocos vecinos es muy flexible y puede sufrir overfitting, y al probar con tres vecinos la accuracy sube a unos 53%, aunque sigue por debajo de los métodos discriminantes. |
| [01:36](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=96s) | **Dataset Caravan y su fuerte desbalance** | Se presenta el dataset Caravan del paquete ISLP, que busca predecir la compra de seguro, y se señala que solo el 6% de los casos son compras, a diferencia del dataset de mercado bursátil. |
| [02:06](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=126s) | **Por qué estandarizar features antes de KNN** | Como KNN usa distancias entre puntos, las variables en unidades muy distintas dominan la distancia, por lo que se justifica escalar todas las features. |
| [02:37](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=157s) | **StandardScaler como transformer de sklearn** | Se muestra el StandardScaler como ejemplo de transformer que aprende medias y varianzas con fit sobre las features y luego las transforma a media 0 y varianza 1 con transform, con referencia al capítulo 3. |
| [03:40](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=220s) | **Split train/test con features estandarizadas** | Se aplica KNN a las features ya estandarizadas, separando train y test, para probar distintos números de vecinos sobre los datos de Caravan. |
| [04:11](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=251s) | **Resultado inicial frente al baseline del 6%** | Con un vecino la accuracy ronda el 11%, por encima del 6% que daría un modelo solo con intercept, pero la mejora todavía es modesta. |
| [04:43](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=283s) | **Elegir K con un for loop sobre tuning parameter** | Se presenta la elección del número de vecinos como ejemplo de tuning parameter, recorriendo K de 1 a 5 con un for loop que ajusta, predice, arma la matriz de confusión e imprime la accuracy. |
| [06:17](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=377s) | **Comparación de accuracy por K y caso anómalo** | La mayoría de los valores de K logra entre 14% y 15% de accuracy, mientras que con cuatro vecinos aparece una anomalía que solo predice la clase forward rent, lo que se atribuye al carácter ruidoso de KNN. |
| [06:47](https://www.youtube.com/watch?v=yLEx1FnYyOo&t=407s) | **Cierre del lab y tarea offline** | Se resume lo visto en el lab y se deja como tarea para hacer por fuera de clase la sección de regresión de Poisson y otras secciones del material. |
