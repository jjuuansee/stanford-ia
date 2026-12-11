# Statistical Learning: 5.1 Cross Validation

**STATS-PY — Statistical Learning with Python** · Clase 33 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=6eWODQJrMKs)

## Resumen

El video introduce cross-validation y bootstrap como métodos de remuestreo para estimar el test error de un modelo y la variabilidad de un estimador, sin contar con datos nuevos. Explica por qué el training error es optimista, cómo se relaciona con el overfitting y el bias-variance trade-off, y muestra el enfoque de validación simple (holdout) con su ejemplo en el dataset Auto, junto con sus limitaciones.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** cross-validation, bootstrap, remuestreo, training error, test error, overfitting, bias-variance trade-off, validation set (holdout), CP, AIC y BIC, error de validación, grado del polinomio, varianza del estimador

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6eWODQJrMKs) | **Presentación de cross-validation y bootstrap** | Trevor y Rob anticipan que cross-validation sirve para estimar el error de predicción y el bootstrap para estimar desvíos estándar usando una sola muestra. |
| [01:33](https://www.youtube.com/watch?v=6eWODQJrMKs&t=93s) | **Qué es el remuestreo y para qué se usa** | Se define el remuestreo como muestrear de los datos para aprender sobre la cantidad de interés: cross-validation busca el test error y el bootstrap la variabilidad y el bias. |
| [02:34](https://www.youtube.com/watch?v=6eWODQJrMKs&t=154s) | **Training error frente a test error** | Se compara el error sobre los datos de entrenamiento, que es optimista, con el error sobre datos nuevos que el modelo nunca vio. |
| [04:13](https://www.youtube.com/watch?v=6eWODQJrMKs&t=253s) | **Complejidad del modelo y overfitting** | Con la curva de error según la complejidad se muestra que el training error baja siempre, mientras que el test error sube después de cierto punto por overfitting. |
| [05:48](https://www.youtube.com/watch?v=6eWODQJrMKs&t=348s) | **Bias-variance trade-off** | El error de predicción se descompone en bias y varianza: al aumentar la complejidad baja el bias pero sube la varianza, y el mínimo del test error está en un punto intermedio. |
| [06:50](https://www.youtube.com/watch?v=6eWODQJrMKs&t=410s) | **Ajustar el training error: CP, AIC y BIC** | Se mencionan métodos que corrigen el training error por la cantidad de ajuste para estimar el test error, que se verán más adelante en el curso. |
| [07:55](https://www.youtube.com/watch?v=6eWODQJrMKs&t=475s) | **Enfoque de validación: partir los datos en dos** | Se divide la muestra al azar en training set y validation set, se ajusta el modelo en la mitad de entrenamiento y se mide el error en la mitad de validación, y se señala que esto desperdicia datos. |
| [10:02](https://www.youtube.com/watch?v=6eWODQJrMKs&t=602s) | **Ejemplo en Auto: error según el grado del polinomio** | Con los datos Auto se comparan polinomios de distinto grado en un único split, y el mínimo aparece alrededor del grado 2. |
| [12:10](https://www.youtube.com/watch?v=6eWODQJrMKs&t=730s) | **Limitaciones de validación: varianza y menos datos** | Repetir el split muestra mucha variabilidad en el error, y como el training set queda a la mitad, el error estimado resulta mayor que el del modelo con todos los datos. |
