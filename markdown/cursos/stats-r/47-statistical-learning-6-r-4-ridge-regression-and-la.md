# Statistical Learning: 6.R.4 Ridge Regression and Lasso

**STATS-R — Statistical Learning with R** · Clase 47 de 104 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=KUIIgUwxGxs)

## Resumen

El video es la última sesión del capítulo de selección de modelos en R: muestra cómo ajustar ridge regression y lasso con el paquete glmnet, cómo se leen sus rutas de coeficientes y cómo elegir lambda con validación cruzada o un validation set. Cierra con un resumen de los métodos vistos y con la forma de generar un reporte con R Markdown.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** ridge regression, lasso, regularización L2 y L1, parámetro lambda, paquete glmnet, ruta de coeficientes, validación cruzada k-fold, regla de un error estándar, selección de variables, deviance explicada, validation set, matriz dispersa (sparse matrix)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KUIIgUwxGxs) | **Presentación y el paquete glmnet** | Se introduce la sesión, el uso de R Markdown y el paquete glmnet para ajustar lasso, ridge y otros modelos lineales generalizados. |
| [01:06](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=66s) | **Matriz de predictores y vector de respuesta** | Se explica que glmnet no usa fórmulas, por lo que hay que armar una matriz x de predictores y un vector y con la respuesta. |
| [01:37](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=97s) | **Argumento alpha: ridge, lasso y elastic net** | Se muestra que alpha = 0 corresponde a ridge, alpha = 1 a lasso y valores intermedios a elastic net, y se ajusta el modelo ridge. |
| [02:13](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=133s) | **Ruta de coeficientes de ridge y su penalidad** | Se grafican los coeficientes contra log(lambda) y se explica que ridge penaliza la suma de cuadrados de los coeficientes, encogiéndolos hacia cero. |
| [04:51](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=291s) | **Elegir lambda para ridge con cv.glmnet** | Se usa cv.glmnet con 10-fold cross-validation para graficar el error cuadrático medio y comparar el mínimo con la regla de un error estándar. |
| [05:51](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=351s) | **Teoría del lasso: penalidad por valor absoluto** | Se compara la penalidad del lasso con la de ridge y se destaca que el valor absoluto puede llevar algunos coeficientes exactamente a cero. |
| [06:52](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=412s) | **Ruta del lasso y selección de variables** | Se ajusta el lasso sobre la grilla de lambda y se observa cómo los coeficientes entran al modelo uno a uno, con el número de variables no nulas arriba del gráfico. |
| [07:59](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=479s) | **Deviance explicada y lectura alternativa de la ruta** | Se grafica la ruta contra la fracción de deviance explicada (equivalente a R²) y se interpreta que el final de la ruta puede estar sobreajustando. |
| [09:00](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=540s) | **Validación cruzada del lasso y elección del modelo** | Se compara el mínimo del error de validación cruzada con el modelo dentro de un error estándar, que es más parsimonioso. |
| [09:33](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=573s) | **Extraer coeficientes del modelo elegido por CV** | Se usa la función coef sobre el objeto cv para obtener el vector de coeficientes del modelo seleccionado dentro de un error estándar. |
| [10:39](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=639s) | **Selección del lasso con un validation set** | Se ajusta la ruta del lasso solo con los datos de entrenamiento y se revisa el resumen del ajuste: grados de libertad, deviance explicada y lambda. |
| [11:43](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=703s) | **Predicciones en validación y cálculo del RMSE** | Se predicen las observaciones de validación para todos los valores de lambda, se calcula el error por reciclado de vectores y se obtiene el RMSE por columna. |
| [13:17](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=797s) | **Curva de validación y mejor lambda** | Se grafica el RMSE contra lambda, se identifica el punto óptimo entre sobreajuste y subajuste y se extrae el lambda mínimo, de 19.98. |
| [14:19](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=859s) | **Coeficientes finales en formato disperso** | Se muestran los coeficientes correspondientes al mejor lambda en formato de matriz dispersa, donde solo se registran los valores no nulos. |
| [14:52](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=892s) | **Resumen de métodos de selección de modelos** | Se repasan best subset, forward y stepwise, ridge, lasso, validation sets, Cp y k-fold cross-validation vistos en el capítulo. |
| [15:22](https://www.youtube.com/watch?v=KUIIgUwxGxs&t=922s) | **Reporte con R Markdown y cierre del capítulo** | Se muestra cómo generar un reporte HTML con Knit, se mencionan PCR y PLS como temas no cubiertos y se deja el lab final para resolver por cuenta propia. |
