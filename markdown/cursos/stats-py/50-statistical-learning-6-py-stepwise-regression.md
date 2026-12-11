# Statistical Learning: 6.Py Stepwise Regression

**STATS-PY — Statistical Learning with Python** · Clase 50 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=EJ-haQArGzU)

## Resumen

La clase es el laboratorio del capítulo 6 sobre selección de modelos con forward stepwise sobre el dataset Hitters, con la respuesta salary. Se muestra cómo definir una métrica propia (Cp) para sklearn y cómo comparar los modelos con error de entrenamiento, validación cruzada de 5 folds y un único validation set. El video termina anticipando ridge regression y lasso.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Forward stepwise selection, Estadístico Cp, Métrica personalizada (scorer) en sklearn, neg_Cp (negar para maximizar), Estimación de sigma cuadrado, Criterio de primer pico (first peak), full_path con pasos fijos, Validación cruzada de 5 folds, cross_val_predict, Error estándar del MSE, Validation set, Valores faltantes en la respuesta (dropna)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EJ-haQArGzU) | **Introducción al laboratorio del capítulo 6** | Se presenta el lab de modelos lineales y métodos de regularización, se importan las librerías y se instala un paquete al vuelo desde Jupyter. |
| [01:02](https://www.youtube.com/watch?v=EJ-haQArGzU&t=62s) | **Eliminar filas con respuesta faltante** | Se quitan 59 filas de Hitters sin valor de salary con dropna, porque a diferencia de los predictores, los valores faltantes en la respuesta no se pueden imputar. |
| [02:05](https://www.youtube.com/watch?v=EJ-haQArGzU&t=125s) | **Definir Cp como métrica personalizada en sklearn** | Como sklearn no trae Cp, se escribe una función con la firma de un scorer, negada para que se maximice, y se fija el sigma cuadrado estimado con el modelo completo usando partial. |
| [03:39](https://www.youtube.com/watch?v=EJ-haQArGzU&t=219s) | **Estrategia stepwise hacia adelante hasta el primer pico** | Se define la estrategia forward stepwise con first peak y, al no especificar score, se usa por defecto el MSE de entrenamiento o R², así que el proceso incluye todas las variables. |
| [06:16](https://www.youtube.com/watch?v=EJ-haQArGzU&t=376s) | **Ajuste de la secuencia completa de 20 modelos** | Con pasos fijos se ajusta full_path usando OLS, que genera 20 modelos (el nulo más 19 variables agregadas de a una) y sus predicciones en una matriz. |
| [07:52](https://www.youtube.com/watch?v=EJ-haQArGzU&t=472s) | **Graficar el error de entrenamiento según los pasos** | Se arma el gráfico del MSE de entrenamiento en función del número de variables y se explica que el RSS siempre baja al agregar predictores. |
| [09:25](https://www.youtube.com/watch?v=EJ-haQArGzU&t=565s) | **Validación cruzada de 5 folds con cross_val_predict** | Se usa cross_val_predict para obtener predicciones honestas en cada fold, se calcula el MSE por fold y se promedia para estimar el error y su error estándar. |
| [12:03](https://www.youtube.com/watch?v=EJ-haQArGzU&t=723s) | **Sumar la curva de CV y elegir seis términos** | Se agrega el MSE de validación cruzada al gráfico, se observa que la curva se aplana y se propone un modelo de seis términos considerando los errores estándar. |
| [13:04](https://www.youtube.com/watch?v=EJ-haQArGzU&t=784s) | **Validation set frente a validación cruzada** | Se calcula el error con un único validation set aleatorio del 20% y se compara con CV, que es más estable y da error estándar; luego se anticipa que la próxima sección es ridge y lasso. |
