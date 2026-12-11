# Statistical Learning: 2.2 Dimensionality and Structured Models

**STATS-PY — Statistical Learning with Python** · Clase 6 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=uFwbrdvrAJs)

## Resumen

El video explica por qué el promedio de vecinos cercanos (y los smoothers en general) deja de funcionar cuando crece la cantidad de variables, por la maldición de la dimensionalidad. Después presenta los modelos estructurados, como el lineal y las thin-plate splines, junto con los compromisos al elegir entre ellos. Cierra con un mapa de los métodos del curso según su interpretabilidad y flexibilidad.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** maldición de la dimensionalidad, smoothers, vecinos más cercanos (nearest neighbor averaging), modelo lineal, término cuadrático (regresión polinómica), thin-plate splines, sobreajuste (overfitting), subajuste (underfitting), parsimonia vs black-box, interpretabilidad vs flexibilidad, subset selection y lasso, bagging, boosting y SVM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uFwbrdvrAJs) | **Cuándo falla el promedio de vecinos cercanos** | Explica que el promedio de vecinos cercanos y los smoothers funcionan con pocas variables y N grande, pero pueden fallar cuando p crece. |
| [01:02](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=62s) | **Maldición de la dimensionalidad: vecinos lejanos** | En altas dimensiones los vecinos quedan lejos, así que un vecindario del 10% deja de ser local y la estimación pierde sentido. |
| [02:04](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=124s) | **Vecindarios del 10% en 1 a 10 dimensiones** | Con datos uniformes en un cubo, muestra que el radio necesario para captar el 10% de los puntos crece con p, hasta casi cubrir todo el espacio en 10 dimensiones. |
| [04:15](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=255s) | **Modelos estructurados y el modelo lineal** | Introduce los modelos con estructura para evitar la maldición, con el modelo lineal de p+1 parámetros, que casi nunca es correcto pero sirve como aproximación interpretable. |
| [05:21](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=321s) | **Aproximación lineal y término cuadrático** | Compara un ajuste lineal con otro que suma un término cuadrático, lineal en valores transformados de X, que ajusta mejor los datos de ejemplo. |
| [06:27](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=387s) | **Superficie 2D: lineal frente a thin-plate splines** | Con datos simulados de ingreso según educación y antigüedad, compara una regresión lineal de tres parámetros con thin-plate splines, más flexibles y suaves. |
| [07:59](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=479s) | **Suavidad ajustable y sobreajuste** | Muestra cómo un parámetro de suavidad controla la complejidad y que, llevado a cero, la superficie pasa por todos los puntos, lo que es sobreajuste. |
| [08:29](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=509s) | **Compromisos: precisión, interpretabilidad y ajuste** | Presenta los trade-offs al construir modelos: precisión frente a interpretabilidad, buen ajuste frente a sobreajuste o subajuste, y parsimonia frente a black-box. |
| [10:02](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=602s) | **Mapa de métodos por interpretabilidad y flexibilidad** | Repasa un esquema de los métodos del curso ordenados por flexibilidad: subset selection y lasso, mínimos cuadrados, modelos aditivos, bagging, boosting y SVM. |
| [11:06](https://www.youtube.com/watch?v=uFwbrdvrAJs&t=666s) | **Cierre: hace falta un criterio para elegir** | Resume lo visto sobre regresión lineal y vecinos cercanos, y anticipa que hace falta un criterio para elegir entre los métodos, que es el tema del próximo segmento. |
