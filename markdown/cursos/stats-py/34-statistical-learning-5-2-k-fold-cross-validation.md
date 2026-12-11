# Statistical Learning: 5.2 K-fold Cross Validation

**STATS-PY — Statistical Learning with Python** · Clase 34 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=AMfvd_hLssE)

## Resumen

En este video, el profesor explica la validación cruzada de k pliegues (k-fold cross-validation) como una forma más robusta de estimar el error de predicción que la validación simple. Compara leave-one-out con k=5 o 10, muestra por qué k=5 o 10 suele ser una buena compromiso entre sesgo y varianza, y cierra mencionando el error estándar y por qué la validación cruzada separa datos de entrenamiento y validación, a diferencia del bootstrap.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** k-fold cross-validation, validación cruzada, leave-one-out cross-validation, error de predicción, trade-off sesgo-varianza, hat matrix, mean squared error, error de clasificación, error estándar de la validación cruzada, suavizado con splines, bootstrap

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=AMfvd_hLssE) | **Introducción a la validación cruzada de k pliegues** | Se presenta k-fold cross-validation como una técnica central y flexible para estimar el error de predicción y la complejidad del modelo. |
| [00:34](https://www.youtube.com/watch?v=AMfvd_hLssE&t=34s) | **Mecánica del k-fold con k=5** | Se explica cómo se dividen los datos en k partes, se entrena con k-1 y se valida en la parte restante, repitiendo el proceso y promediando los errores. |
| [02:39](https://www.youtube.com/watch?v=AMfvd_hLssE&t=159s) | **Formulación matemática del error de CV** | Se formaliza el error de validación cruzada como promedio ponderado de los errores de mean squared error por pliegue. |
| [03:45](https://www.youtube.com/watch?v=AMfvd_hLssE&t=225s) | **Leave-one-out cross-validation y su atajo computacional** | Se define LOOCV como caso especial con n pliegues y se muestra que, en mínimos cuadrados, puede calcularse sin reajustar el modelo usando la hat matrix. |
| [05:50](https://www.youtube.com/watch?v=AMfvd_hLssE&t=350s) | **Por qué elegir k igual a 5 o 10** | Se explica el trade-off sesgo-varianza: LOOCV tiene poco sesgo pero alta varianza porque los conjuntos de entrenamiento se parecen mucho entre sí. |
| [06:54](https://www.youtube.com/watch?v=AMfvd_hLssE&t=414s) | **Comparación de LOOCV y 10-fold en datos Auto** | Se muestran curvas de error sobre el dataset Auto y cómo 10-fold da resultados más consistentes que dividir en dos mitades. |
| [08:28](https://www.youtube.com/watch?v=AMfvd_hLssE&t=508s) | **Simulación con smoothing splines y error de prueba real** | Se comparan las curvas de CV con el error de prueba verdadero en datos simulados, mostrando que los mínimos son cercanos. |
| [10:31](https://www.youtube.com/watch?v=AMfvd_hLssE&t=631s) | **Sesgo y varianza en la validación cruzada** | Se resume que el error de CV tiene sesgo hacia arriba por usar menos datos y que k=5 o 10 es un buen compromiso. |
| [11:02](https://www.youtube.com/watch?v=AMfvd_hLssE&t=662s) | **CV para clasificación con error de clasificación** | Se explica que el procedimiento es igual pero usando misclassification error y una media ponderada por el tamaño de cada pliegue. |
| [12:04](https://www.youtube.com/watch?v=AMfvd_hLssE&t=724s) | **Error estándar de la validación cruzada** | Se explica cómo calcular el error estándar del promedio de CV y por qué conviene graficarlo como banda alrededor de la curva, aunque no sea estrictamente válido. |
| [12:35](https://www.youtube.com/watch?v=AMfvd_hLssE&t=755s) | **Independencia de pliegues y diferencia con bootstrap** | Se aclara que los errores por pliegue no son independientes, pero el estimador funciona bien, y que CV separa entrenamiento y validación a diferencia del bootstrap. |
