# Lecture 8 - non quadratic losses

**EE104 — Introduction to Machine Learning** · Clase 8 de 19 · 39 min · [Ver en YouTube](https://www.youtube.com/watch?v=ED8ufzNGuag)

## Resumen

La clase presenta pérdidas no cuadráticas para regresión y cómo cambian los predictores que se obtienen con empirical risk minimization. Se analizan las funciones de penalidad (cuadrática, absoluta, inclinada), la penalidad de Huber y log-Huber para tratar outliers, y la regresión cuantílica, que permite estimar cuantiles condicionales.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Empirical risk minimization (ERM), Función de pérdida como función de penalidad, Residuo (y_hat - y), Penalidad cuadrática vs. valor absoluto, Penalidad absoluta inclinada (tilted), Histograma de residuos, Outliers y métodos para eliminarlos, Penalidad robusta, Penalidad de Huber, Log-Huber, Regresión cuantílica, Función de distribución acumulada de residuos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:06](https://www.youtube.com/watch?v=ED8ufzNGuag&t=6s) | **Introducción a pérdidas no cuadráticas en regresión** | Se recuerda que hasta ahora se trabajó con regresión y se anuncia el estudio de otras funciones de pérdida y su efecto en el predictor. |
| [00:36](https://www.youtube.com/watch?v=ED8ufzNGuag&t=36s) | **ERM y pérdida como función de penalidad** | Se define el empirical risk como promedio de la pérdida y se expresa la pérdida como penalidad del residuo y_hat - y. |
| [03:52](https://www.youtube.com/watch?v=ED8ufzNGuag&t=232s) | **Penalidad cuadrática frente a penalidad absoluta** | Se comparan ambas penalidades y se muestra que la absoluta crece más lento para errores grandes. |
| [04:58](https://www.youtube.com/watch?v=ED8ufzNGuag&t=298s) | **Penalidad absoluta inclinada según tau** | Se introduce la penalidad inclinada, que pesa distinto la sobrestimación y la subestimación según el valor de tau. |
| [06:35](https://www.youtube.com/watch?v=ED8ufzNGuag&t=395s) | **Forma del histograma de residuos según la penalidad** | Se explica que la elección de la penalidad cambia la distribución de los residuos que produce el predictor. |
| [07:09](https://www.youtube.com/watch?v=ED8ufzNGuag&t=429s) | **Experimento con datos aleatorios: cuadrática vs. inclinada** | Con datos sintéticos de 30 dimensiones, se muestra que la pérdida inclinada produce menos residuos positivos, tanto en train como en test. |
| [09:49](https://www.youtube.com/watch?v=ED8ufzNGuag&t=589s) | **Outliers: origen y eliminación iterativa** | Se describen las causas de los outliers y un método que ajusta, detecta residuos grandes, elimina esos puntos y reajusta. |
| [12:26](https://www.youtube.com/watch?v=ED8ufzNGuag&t=746s) | **Penalidades robustas frente a outliers** | Se define una penalidad robusta como aquella que crece más lentamente que la cuadrática para residuos grandes. |
| [14:05](https://www.youtube.com/watch?v=ED8ufzNGuag&t=845s) | **Penalidad de Huber** | Se presenta la penalidad de Huber, cuadrática para residuos chicos y lineal para grandes, con transición en alpha. |
| [15:39](https://www.youtube.com/watch?v=ED8ufzNGuag&t=939s) | **Ajuste lineal con outliers: cuadrados vs. Huber** | Con un ejemplo unidimensional se muestra que los mínimos cuadrados se distorsionan por los outliers y que Huber los influye mucho menos. |
| [19:25](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1165s) | **Penalidad log-Huber para descontar residuos grandes** | Se introduce la penalidad log-Huber, cuadrática en el centro y logarítmica en las colas, que ignora mejor los outliers. |
| [21:38](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1298s) | **Histogramas de residuos para identificar outliers** | Se comparan los residuos de cuadrados, Huber y log-Huber en train y test, y se explica cómo detectar outliers en dimensiones altas usando la norma de los residuos. |
| [24:27](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1467s) | **Introducción a la regresión cuantílica** | Se plantea hacer ERM con la pérdida inclinada: tau mayor a un medio genera predicciones altas y tau menor a un medio, predicciones bajas. |
| [25:32](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1532s) | **Predictor con término constante no regularizado** | Se formula el predictor como Theta_1 más una función arbitraria de x, con Theta_1 sin regularizar, y se enuncia que el cuantil de residuos es tau. |
| [27:14](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1634s) | **Derivación del cuantil con la pérdida inclinada** | Se muestra por qué Theta_1 resulta ser el cuantil tau de y_i menos la parte no constante, y por eso la fracción de sobrestimaciones es tau. |
| [30:28](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1828s) | **Ejemplos de cuantiles con tau 0.1, 0.5 y 0.9** | Se verifica en datos aleatorios que la fracción de residuos negativos coincide con 1 menos tau. |
| [31:41](https://www.youtube.com/watch?v=ED8ufzNGuag&t=1901s) | **Ajuste de una recta con pérdida inclinada** | Con datos 1D de train y test se ajustan rectas para tres valores de tau y se observa cómo cambia la tendencia a sobrestimar o subestimar. |
| [33:28](https://www.youtube.com/watch?v=ED8ufzNGuag&t=2008s) | **Gráficos de valor predicho contra valor real** | Se muestra cómo se ubican los puntos respecto de la diagonal según tau, y que con tau 0.1 o 0.9 aproximadamente 90% o 10% quedan de un lado. |
| [35:07](https://www.youtube.com/watch?v=ED8ufzNGuag&t=2107s) | **Distribución acumulada de residuos por cuantil** | Se usa la función de distribución acumulada de residuos para verificar que los cuantiles en train y test son los esperados. |
| [37:57](https://www.youtube.com/watch?v=ED8ufzNGuag&t=2277s) | **Resumen: penalidades, robustez y regresión cuantílica** | Se recapitula que la función de pérdida define las preferencias del predictor, y que sirven para robustez a outliers o para controlar la fracción de sobrestimaciones. |
