# Lecture 18 - unsupervised learning

**EE104 — Introduction to Machine Learning** · Clase 18 de 19 · 43 min · [Ver en YouTube](https://www.youtube.com/watch?v=B3OimYsCH9w)

## Resumen

La clase introduce el aprendizaje no supervisado, en el que solo se dispone de datos sin etiquetas y el objetivo es modelar su estructura mediante una función de pérdida que mide cuán implausible es cada dato. Se presentan modelos como el punto representativo y K-means, y se usan para detectar anomalías, imputar valores faltantes (con ejemplos como sistemas de recomendación) y reinterpretar el aprendizaje supervisado como un caso particular de imputación. Por último se explican el algoritmo de K-means, su convergencia y cómo elegir el número de clusters k con validación.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** aprendizaje no supervisado, función de pérdida como modelo de datos, log-verosimilitud negativa, modelo de punto representativo, K-means, detección de anomalías por percentil, imputación de valores faltantes, riesgo empírico, asignación y actualización de centroides, convergencia de K-means, validación con RMSE, elección de k

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=B3OimYsCH9w) | **Introducción al aprendizaje no supervisado** | Se contrasta el aprendizaje supervisado, con pares de datos u y v, con el no supervisado, que solo dispone de los registros u y busca modelarlos. |
| [02:14](https://www.youtube.com/watch?v=B3OimYsCH9w&t=134s) | **Embeddings y función de pérdida como modelo** | Se define el embedding x = Phi(u) y la función de pérdida o implausibilidad l(x), que es pequeña para datos típicos y grande para datos inusuales. |
| [04:21](https://www.youtube.com/watch?v=B3OimYsCH9w&t=261s) | **Modelos de datos: punto fijo y K-means** | Se presentan como ejemplos un modelo con un único vector representativo theta, con pérdida cuadrática o L1, y el modelo K-means con k representantes. |
| [07:04](https://www.youtube.com/watch?v=B3OimYsCH9w&t=424s) | **Rol de la pérdida en supervisado y no supervisado** | En supervisado la pérdida sirve para elegir un predictor, mientras que en no supervisado la pérdida es el propio modelo de datos y el objetivo principal. |
| [07:41](https://www.youtube.com/watch?v=B3OimYsCH9w&t=461s) | **Detección de anomalías con umbral por percentil** | Se ajusta el modelo, se fija un umbral en el percentil 99 de las pérdidas observadas y se marcan como anómalos los nuevos datos que lo superan, con el ejemplo de monitoreo de tráfico de red. |
| [09:48](https://www.youtube.com/watch?v=B3OimYsCH9w&t=588s) | **Imputación de entradas faltantes** | Se define el conjunto de entradas conocidas y se completa x_hat en las faltantes eligiendo los valores que minimizan la pérdida. |
| [12:01](https://www.youtube.com/watch?v=B3OimYsCH9w&t=721s) | **Sistemas de recomendación y el Netflix Challenge** | Se ilustra la imputación con calificaciones de clientes a películas, donde las entradas imputadas altas se usan para recomendar títulos. |
| [14:12](https://www.youtube.com/watch?v=B3OimYsCH9w&t=852s) | **Imputación de features y detección de entradas anómalas** | Se usa la imputación para completar features faltantes antes de aplicar aprendizaje supervisado, en lugar de descartar registros, y para detectar entradas anómalas comparando cada valor con su imputación. |
| [16:49](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1009s) | **Aprendizaje supervisado como caso de imputación** | Se concatena x con y en un vector x tilde y se imputan las últimas componentes, que faltan en todos los registros, con lo cual la predicción queda formulada como imputación. |
| [18:27](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1107s) | **Ejemplo gráfico de imputación con modelo constante** | Con un modelo constante theta igual a la media de los datos, se imputa la componente faltante proyectando el punto sobre la recta de la componente conocida, lo que da x_hat_1 = 0.79. |
| [21:07](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1267s) | **Imputación con modelo K-means** | Se encuentra el representante más cercano usando solo las entradas conocidas, y las faltantes se completan copiando las componentes correspondientes de ese representante. |
| [26:44](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1604s) | **Validación de modelos e imputación** | Se separan train y test, se enmascaran entradas del conjunto de test, se imputan y se mide el error con RMSE para validar el método. |
| [27:47](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1667s) | **Ajuste del modelo por minimización del riesgo empírico** | Se elige theta minimizando la pérdida promedio; con pérdida cuadrática el óptimo es la media y con pérdida L1 es la mediana elemento a elemento. |
| [30:30](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1830s) | **Objetivo de K-means y asignaciones** | Se formula el objetivo de K-means como el promedio de la distancia al cuadrado entre cada x_i y su representante más cercano, introduciendo el vector de asignaciones c. |
| [31:37](https://www.youtube.com/watch?v=B3OimYsCH9w&t=1897s) | **Algoritmo de K-means: asignar y actualizar** | Se alterna entre asignar cada dato al centroide más cercano y mover cada centroide a la media de sus datos asignados, lo que es una heurística para minimizar el riesgo empírico. |
| [37:44](https://www.youtube.com/watch?v=B3OimYsCH9w&t=2264s) | **Ejemplo visual de convergencia de K-means** | Con tres centroides iniciales aleatorios se muestran las reasignaciones de colores y los movimientos de los centroides hasta converger en cuatro iteraciones. |
| [41:09](https://www.youtube.com/watch?v=B3OimYsCH9w&t=2469s) | **Elección de k con curvas de validación** | Se comparan la pérdida de entrenamiento, la de test y el error de imputación en función de k, y se concluye que k=3 es razonable porque los datos forman tres clusters naturales. |
