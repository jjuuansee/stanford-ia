# Statistical Learning: 2.3 Model Selection and Bias Variance Tradeoff

**STATS-PY — Statistical Learning with Python** · Clase 7 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=pvcEQfcO3pk)

## Resumen

El video explica cómo elegir entre modelos de regresión usando el error de test en lugar del error de entrenamiento, que tiende a engañar por overfitting. Muestra con ejemplos simulados cómo cambia el error según la flexibilidad del modelo. Por último, descompone el error de predicción en sesgo, varianza y error irreducible, y presenta el bias-variance trade-off.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Error cuadrático medio (MSE) de entrenamiento, Error cuadrático medio de test, Overfitting, Conjunto de test held-out, Flexibilidad del modelo, Bias-variance trade-off, Sesgo (bias) de f hat, Varianza (variance) de f hat, Error irreducible, Función de regresión f, Conjunto de validación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pvcEQfcO3pk) | **Necesidad de evaluar y elegir modelos** | Se plantea que hace falta una forma de medir la precisión de un modelo para saber cuándo es adecuado y cuándo conviene mejorarlo. |
| [00:30](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=30s) | **Error de entrenamiento y su sesgo hacia el overfitting** | Se define el MSE sobre los datos de entrenamiento y se explica que favorece a modelos sobreajustados que pueden ajustar los datos exactamente. |
| [01:34](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=94s) | **Uso de un conjunto de test separado** | Se propone calcular el error sobre datos nuevos e independientes del entrenamiento, que reflejan mejor el desempeño real del modelo. |
| [02:07](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=127s) | **Primer ejemplo: tres modelos de complejidad creciente** | Sobre una función simulada se comparan un modelo lineal, uno flexible y uno muy flexible, y se ve que el error de test tiene un mínimo en el modelo intermedio. |
| [04:20](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=260s) | **Ejemplos con funciones suaves y muy onduladas** | Se muestra que con una función verdadera suave el modelo lineal funciona bien, mientras que con una función muy ondulada el lineal falla y el más flexible es el mejor. |
| [05:25](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=325s) | **Estimar el error de test con datos held-out** | Se explica que una forma práctica de estimar el error de test es reservar un conjunto de datos para evaluar los distintos modelos, tema que se verá más adelante en el curso. |
| [05:59](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=359s) | **Descomposición del error de predicción esperado** | Para un punto de test x0 se separa el error esperado en error irreducible y dos componentes reducibles, la varianza y el sesgo de f hat. |
| [07:03](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=423s) | **Definición de varianza y sesgo de f hat** | La varianza mide cuánto cambia la predicción al cambiar el conjunto de entrenamiento, y el sesgo mide la diferencia entre el promedio de predicciones y la función verdadera. |
| [08:07](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=487s) | **Trade-off: al aumentar la flexibilidad** | Se explica que al crecer la flexibilidad la varianza sube y el sesgo baja, por lo que elegir la flexibilidad según el error de test implica un equilibrio entre ambos. |
| [08:37](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=517s) | **Ilustración del trade-off en los tres ejemplos** | Se muestran las curvas de sesgo, varianza y error de test de los tres ejemplos, que forman una curva en U y cuyo punto óptimo depende del problema. |
| [09:40](https://www.youtube.com/watch?v=pvcEQfcO3pk&t=580s) | **Cierre: elegir flexibilidad y pasar a clasificación** | Se resume que la elección de la flexibilidad es un trade-off que se resuelve con un conjunto de validación, y se anuncia que el siguiente segmento verá el mismo tema en problemas de clasificación. |
