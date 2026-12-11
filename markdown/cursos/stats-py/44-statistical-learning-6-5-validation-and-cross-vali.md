# Statistical Learning: 6.5 Validation and cross validation

**STATS-PY — Statistical Learning with Python** · Clase 44 de 108 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=mzb5Xs58bb0)

## Resumen

El video repasa cómo elegir el tamaño óptimo de un modelo usando validation y cross-validation, en lugar de ajustar el RSS o criterios como Cp, AIC y BIC. Explica el procedimiento de cada método, sus ventajas (no requieren estimar sigma cuadrado ni el número de parámetros d) y cómo aplicarlos al ejemplo de los datos de Credit, con la regla del error estándar para elegir un modelo más simple.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Selección del tamaño del modelo (k), Validation set, Cross-validation de k folds, Error de validación y error de cross-validation, Estimación de sigma cuadrado, Número de parámetros d, Penalización de BIC, Datos Credit, Regla del error estándar, Modelos de subset selection (forward/backward stepwise)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mzb5Xs58bb0) | **Repaso del problema de elegir el tamaño del modelo** | Se recuerda que se tiene una secuencia de modelos (forward o backward stepwise) con tamaño k y que hay que elegir el mejor, y que validation y cross-validation lo hacen de forma directa. |
| [00:33](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=33s) | **Validation set: división entrenamiento y validación** | Se divide aleatoriamente los datos en un conjunto de entrenamiento (por ejemplo 3/4) y uno de validación, se ajustan modelos de cada tamaño k sobre el entrenamiento y se mide el error sobre la validación. |
| [01:36](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=96s) | **K-fold cross-validation y error estimado por k** | Se explica el cross-validation de cinco folds: en cada vuelta cuatro partes entrenan y una valida, y luego se promedian los errores para obtener la curva de error en función de k y tomar su mínimo. |
| [02:07](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=127s) | **Selección del k con menor error y ventajas generales** | Se resume que, tanto con validation como con cross-validation, se elige el k de menor error de prueba, y se introduce que este enfoque tiene varias ventajas frente a los métodos anteriores. |
| [02:39](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=159s) | **Ventaja: no hace falta estimar sigma cuadrado** | Estimar sigma cuadrado es muy difícil cuando p es mayor que n, un problema abierto en la investigación estadística, y el cross-validation evita tener que usarlo. |
| [04:11](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=251s) | **Ventaja: no hace falta conocer el número de parámetros d** | Contar los parámetros es claro en regresión lineal por mínimos cuadrados, pero no en ridge o lasso, por lo que el cross-validation tampoco necesita un valor de d. |
| [05:17](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=317s) | **Ejemplo con los datos Credit: validation vs. cross-validation vs. BIC** | Se comparan las curvas de error sobre los datos Credit con validation (3/4 y 1/4), con cross-validation de 5 o 10 folds y con BIC, que tiende a elegir modelos más chicos, notando que la curva es muy plana entre 3 y 11 predictores. |
| [06:52](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=412s) | **La regla del error estándar** | Se explica que, en lugar de elegir el mínimo exacto de la curva de cross-validation, se elige el modelo más simple que esté a no más de un error estándar del mínimo, ya que el error es una variable aleatoria. |
| [08:26](https://www.youtube.com/watch?v=mzb5Xs58bb0&t=506s) | **Justificación de la regla y cierre** | Si los modelos están dentro de un error estándar entre sí no se pueden distinguir con los datos, así que conviene quedarse con el más simple y fácil de interpretar. |
