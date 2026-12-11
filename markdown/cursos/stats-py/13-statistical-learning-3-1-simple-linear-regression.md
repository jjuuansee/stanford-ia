# Statistical Learning: 3.1 Simple linear regression

**STATS-PY — Statistical Learning with Python** · Clase 13 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=vCHtY6Me5FI)

## Resumen

Introducción a la regresión lineal simple como primer método de aprendizaje supervisado. Explica el modelo con un solo predictor, cómo se estiman los coeficientes por mínimos cuadrados y cómo medir su precisión con errores estándar e intervalos de confianza. Usa como ejemplo el dataset Advertising, que relaciona ventas con la inversión en TV, radio y diarios.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** regresión lineal simple, supuesto de linealidad, coeficientes (beta 0 y beta 1), residuos y residual sum of squares, mínimos cuadrados, error estándar del coeficiente, intervalo de confianza, varianza del ruido, dataset Advertising, estimación con hat

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vCHtY6Me5FI) | **Presentación de la regresión lineal y simplicidad** | Se introduce la regresión lineal como un método simple de aprendizaje supervisado que sirve de base para los temas siguientes del curso. |
| [00:33](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=33s) | **Supuesto de linealidad y función de regresión real** | Con un ejemplo gráfico se muestra que una aproximación lineal puede funcionar bien aunque la función verdadera no sea lineal, sobre todo si hay mucho ruido. |
| [01:37](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=97s) | **Dataset Advertising y preguntas que responde el modelo** | Se analizan las ventas frente a TV, radio y diarios y se plantean preguntas sobre la relación, su fuerza, qué medio aporta, la predicción y la sinergia. |
| [03:43](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=223s) | **Modelo lineal simple y predicción con coeficientes** | Se define la ecuación con un predictor y ruido epsilon, se explican intercepto y pendiente, y se muestra cómo predecir con los coeficientes estimados (notación con sombrero). |
| [05:50](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=350s) | **Residuos, RSS y estimación por mínimos cuadrados** | Se define el residuo, se suma su cuadrado para obtener el residual sum of squares y se explica geométricamente la recta de mínimos cuadrados que minimiza esa suma. |
| [07:23](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=443s) | **Error estándar de la pendiente y la ordenada** | Se explica que la precisión de la pendiente depende de la varianza del ruido y de la dispersión de X, y por qué conviene elegir valores de X bien separados en un diseño experimental. |
| [09:58](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=598s) | **Intervalos de confianza e interpretación frecuentista** | Se construye el intervalo de confianza del 95% como estimación más o menos dos errores estándar y se interpreta qué significa que contenga el valor verdadero en muestreos repetidos. |
| [12:07](https://www.youtube.com/watch?v=vCHtY6Me5FI&t=727s) | **Intervalo para TV y cierre hacia el test de hipótesis** | Se interpreta el intervalo de la pendiente de TV en el dataset Advertising, que indica un efecto positivo sobre las ventas, y se anticipa el tema de hypothesis testing. |
