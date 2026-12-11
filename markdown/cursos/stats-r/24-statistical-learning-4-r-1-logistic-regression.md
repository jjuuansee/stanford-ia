# Statistical Learning: 4.R.1 Logistic Regression

**STATS-R — Statistical Learning with R** · Clase 24 de 104 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=QEUtuHSipNE)

## Resumen

El video muestra cómo ajustar un modelo de regresión logística en R con la función glm y family = binomial, usando el dataset Smarket para predecir si el mercado sube o baja. Se compara el desempeño en entrenamiento y en test, se detecta overfitting y se prueba un modelo más chico con menos predictores, que mejora la predicción.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** regresión logística, glm con family = binomial, dataset Smarket, predict con type = response, umbral de 0.5, matriz de confusión, deviance (nula y residual), p-values de los coeficientes, partición train/test por año, tasa nula, overfitting, selección de predictores

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QEUtuHSipNE) | **Carga de ISLR y exploración del dataset Smarket** | Se carga el paquete ISLR con require, se revisan las variables con names y summary, y se grafican las relaciones con pairs coloreadas por la respuesta Direction. |
| [02:42](https://www.youtube.com/watch?v=QEUtuHSipNE&t=162s) | **Ajuste de regresión logística con glm** | Se ajusta glm con Direction como respuesta, los lags y Volume como predictores, y family = binomial para obtener un modelo logístico. |
| [03:12](https://www.youtube.com/watch?v=QEUtuHSipNE&t=192s) | **Lectura del summary: coeficientes y deviance** | Se interpretan los coeficientes, sus errores estándar, z-scores y p-values, que no resultan significativos, junto con la null deviance y la residual deviance. |
| [04:17](https://www.youtube.com/watch?v=QEUtuHSipNE&t=257s) | **Probabilidades predichas con predict** | Se usa predict con type = response sobre los datos de entrenamiento para obtener probabilidades ajustadas, que quedan cerca de 50%. |
| [05:19](https://www.youtube.com/watch?v=QEUtuHSipNE&t=319s) | **Conversión de probabilidades a clases con ifelse** | Se aplica un umbral de 0.5 con ifelse para pasar las probabilidades a predicciones Up o Down, elemento por elemento. |
| [05:50](https://www.youtube.com/watch?v=QEUtuHSipNE&t=350s) | **Matriz de confusión y tasa de aciertos en entrenamiento** | Se cruzan las predicciones con la dirección real en una tabla y se calcula la proporción de aciertos, cercana a 0.52. |
| [06:55](https://www.youtube.com/watch?v=QEUtuHSipNE&t=415s) | **Partición train/test por año anterior a 2005** | Se crea un vector lógico train con year menor a 2005, se reajusta el modelo solo con esos datos y se prepara el conjunto de test con los años 2005 o posteriores. |
| [07:59](https://www.youtube.com/watch?v=QEUtuHSipNE&t=479s) | **Predicción en test y overfitting frente a tasa nula** | Se predicen las probabilidades del conjunto de test, con una tasa de aciertos de 0.48, peor que la tasa nula de 50%, lo que sugiere overfitting. |
| [09:03](https://www.youtube.com/watch?v=QEUtuHSipNE&t=543s) | **Modelo reducido con lag1 y lag2** | Se ajusta un modelo más chico que usa solo lag1 y lag2, cuya tasa de aciertos en test mejora a cerca de 56%. |
| [09:37](https://www.youtube.com/watch?v=QEUtuHSipNE&t=577s) | **Summary del modelo reducido y cierre** | Se revisa el summary del modelo chico, donde ningún coeficiente resulta significativo aunque la predicción mejora, y se cierra el tema de glm con family = binomial en R. |
