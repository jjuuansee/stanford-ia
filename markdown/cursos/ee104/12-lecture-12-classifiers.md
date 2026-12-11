# Lecture 12 - classifiers

**EE104 — Introduction to Machine Learning** · Clase 12 de 19 · 55 min · [Ver en YouTube](https://www.youtube.com/watch?v=_hfGEcA5zoA)

## Resumen

La clase introduce la clasificación como problema de predecir una variable objetivo categórica, a diferencia de la regresión. Explica el error rate, la matriz de confusión, las métricas derivadas y la métrica Neyman-Pearson para comparar clasificadores binarios y multiclase, con la noción de Pareto optimality y la curva ROC. Aún no se explica cómo construir los clasificadores, lo que queda para la próxima sección.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Clasificación: variable objetivo categórica, Label set y clases mutuamente excluyentes, Clasificación binaria vs. multiclase, Clasificador como partición del espacio de entrada, Error rate, Matriz de confusión, Falsos positivos y falsos negativos, Tasa de falsos positivos y falsos negativos, Métrica Neyman-Pearson, Pareto optimality, Curva ROC, Clases desbalanceadas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_hfGEcA5zoA) | **Transición de regresión a clasificación** | Se anuncia el cambio de tema y se señala que la clasificación se trata de forma similar a la regresión, pero con métricas y pérdidas distintas. |
| [00:35](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=35s) | **Definición de clasificación y label set** | Se define la variable objetivo categórica, el label set y la diferencia entre clasificación binaria y multiclase, con ejemplos de categorías posibles. |
| [03:59](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=239s) | **Clasificador como mapa y ejemplo en 2D** | Se formaliza el clasificador G como función de U a V y se ilustra con un conjunto de 100 puntos en el plano, mostrando regiones de decisión y errores en entrenamiento. |
| [11:42](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=702s) | **Aplicaciones típicas de clasificación** | Se repasan ejemplos como diagnóstico médico, publicidad, detección de fraude, clasificación de imágenes, filtro de spam, pronósticos deportivos, detección de temas y parsing de oraciones. |
| [18:17](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1097s) | **Error rate como métrica de desempeño** | Se define la tasa de error como fracción de predicciones incorrectas, aplicable tanto al conjunto de entrenamiento como al de prueba. |
| [19:52](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1192s) | **Clases positivas, negativas y tipos de error** | Se introducen los términos true positive, true negative, false positive (type I) y false negative (type II) para clasificación binaria. |
| [21:33](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1293s) | **Matriz de confusión binaria** | Se describe la matriz de confusión 2x2, cómo se arma con las predicciones y cómo se interpretan sus filas, columnas y diagonal. |
| [24:14](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1454s) | **Métricas derivadas de la matriz de confusión** | Se definen tasas como false positive rate, false negative rate, sensibilidad, specificity y precisión, y se aclara cuáles se usan en machine learning. |
| [26:57](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1617s) | **Clases desbalanceadas y elección de métrica** | Se muestra con el ejemplo de control de calidad que minimizar el error puede dar un clasificador inútil cuando la clase positiva es rara, y que conviene enfocarse en falsos positivos o falsos negativos. |
| [29:38](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=1778s) | **Métrica Neyman-Pearson y trade-off FNR-FPR** | Se define la métrica Neyman-Pearson como combinación ponderada de tasas de error con parámetro kappa, y se compara clasificadores en el plano FNR-FPR hasta llegar a la noción de Pareto optimality y la curva ROC. |
| [36:10](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=2170s) | **Interpretación geométrica del parámetro kappa** | Se interpreta la métrica Neyman-Pearson como una proyección sobre un vector en el plano de tasas de error, mostrando cómo kappa desplaza la preferencia entre falsos negativos y falsos positivos. |
| [40:48](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=2448s) | **Ejemplo comparativo con tres clasificadores binarios** | Se comparan tres clasificadores sobre el mismo conjunto de 100 puntos, con sus matrices de confusión, tasas de error y cuál domina a cuál en FNR y FPR. |
| [48:06](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=2886s) | **Matriz de confusión multiclase y tasas de error** | Se extiende la matriz de confusión a K por K, se define la tasa de error por par de clases y la tasa de error total como suma de todos los errores. |
| [51:17](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=3077s) | **Ejemplo de clasificación con tres clases** | Se analiza un clasificador de tres clases sobre el plano, contando aciertos y errores por tipo, y calculando la matriz de tasas de error. |
| [53:31](https://www.youtube.com/watch?v=_hfGEcA5zoA&t=3211s) | **Neyman-Pearson multiclase y cierre de la sección** | Se generaliza la métrica Neyman-Pearson a multiclase con pesos kappa por clase verdadera, y se cierra la sección anunciando que el próximo tema será cómo construir clasificadores. |
