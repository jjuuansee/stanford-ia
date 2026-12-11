# Lecture 6 - empirical risk minimization

**EE104 — Introduction to Machine Learning** · Clase 6 de 19 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=SwH0rs5TW_Q)

## Resumen

La clase explica el Empirical Risk Minimization (ERM), el método para elegir los parámetros de un predictor minimizando el riesgo empírico sobre los datos de entrenamiento. Luego introduce la regularización, que penaliza la sensibilidad del predictor para mejorar su generalización, y muestra cómo resolver mínimos cuadrados y ridge regression de forma analítica, con un ejemplo práctico sobre datos de diabetes.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Empirical risk minimization (ERM), Función de pérdida, Riesgo empírico, Regularización, Regularized ERM (RERM), Hiperparámetro λ, Regularization path, Mínimos cuadrados, Ridge regression, Norma de Frobenius, Sensibilidad del predictor, Validación para selección de λ

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SwH0rs5TW_Q) | **Predictores parametrizados y el rol central de ERM** | Se define el predictor ŷ = g(x, Θ), con g fija y Θ aprendido a partir de los datos, con ejemplos de regresión lineal y árboles. |
| [02:12](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=132s) | **Regresión lineal multivariada y datos de entrenamiento** | Se extiende el modelo lineal a salidas vectoriales usando una matriz Θ y se presenta el conjunto de n pares (x_i, y_i) para ajustar el modelo. |
| [03:50](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=230s) | **Mínimos cuadrados como criterio de ajuste** | Se plantea elegir Θ minimizando la suma de los errores cuadráticos de predicción, que es el punto de partida de ERM. |
| [05:00](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=300s) | **Funciones de pérdida: cuadrática, absoluta y fraccional** | Se define la función de pérdida como medida de qué tan mal aproxima ŷ a y, con ejemplos cuadrático, absoluto y fraccional o relativo y sus casos de uso. |
| [09:21](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=561s) | **Riesgo empírico frente a métrica de desempeño** | El riesgo empírico es la pérdida promedio sobre los datos usada para entrenar, mientras que la métrica de desempeño sirve para juzgar el modelo, y a veces coinciden. |
| [12:01](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=721s) | **ERM: solución analítica frente a optimización numérica** | Se explica que ERM puede resolverse en forma cerrada en casos como mínimos cuadrados, pero en general requiere optimización numérica que solo aproxima el mínimo. |
| [14:41](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=881s) | **Validación y motivación de la regularización** | Se indica que la pérdida y el regularizador se eligen por validación con una métrica externa, y se introduce la preocupación por el sobreajuste. |
| [15:45](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=945s) | **Sensibilidad del predictor y generalización** | Un predictor insensible a pequeños cambios en x tiende a generalizar mejor a datos nuevos, sobre todo cuando hay pocos datos de entrenamiento. |
| [18:24](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=1104s) | **Regularizador, cota de Cauchy-Schwarz y norma de Frobenius** | Se usa Cauchy-Schwarz para acotar la sensibilidad de un predictor lineal por la norma de Θ y se generaliza la cota al caso matricial con la norma de Frobenius. |
| [25:53](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=1553s) | **Ridge, norma 1 y tratamiento del término constante** | Se presentan los regularizadores ridge (norma 2 al cuadrado) y norma 1, y se explica que la fila del término constante no debe regularizarse. |
| [30:12](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=1812s) | **ERM regularizado (RERM) y el hiperparámetro λ** | Se define RERM como minimizar la pérdida más λ por el regularizador, y se analiza el efecto de λ desde 0 hasta valores muy grandes. |
| [34:38](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=2078s) | **Selección de λ y regularization path** | Se describe la búsqueda de λ en una grilla logarítmica, resolviendo RERM para cada valor y evaluando cada predictor en validación. |
| [36:47](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=2207s) | **Mínimos cuadrados en forma matricial** | Se escribe el riesgo como una norma de Frobenius de XΘ − Y y se resuelve la solución Θ = X†Y columna por columna. |
| [44:22](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=2662s) | **Ridge regression en forma analítica** | Se combinan el término de pérdida y el regularizador en una única expresión de mínimos cuadrados aumentados, cuya solución cerrada existe para λ > 0. |
| [49:19](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=2959s) | **Implementación en Julia de ridge sin regularizar la constante** | Se muestran implementaciones en Julia de ridge regression y de la variante que no regulariza la primera fila de Θ usando una matriz de selección E. |
| [52:02](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=3122s) | **Ejemplo práctico con datos de diabetes** | Se presenta el dataset de 442 pacientes con 10 indicadores, un split 80/20 para entrenamiento y validación, y un rango de λ entre 10^-5 y 10^4. |
| [54:17](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=3257s) | **Regularization path y shrinkage de parámetros** | Se analiza cómo cambian el riesgo empírico, el regularizador y los coeficientes de Θ al aumentar λ, hasta llegar a predictores constantes. |
| [58:38](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=3518s) | **Error de entrenamiento frente a validación según λ** | El error de entrenamiento sube con λ, pero el error de validación baja hasta un mínimo, lo que muestra el beneficio de regularizar. |
| [1:00:14](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=3614s) | **Elección práctica de λ y margen de insensibilidad** | Se sugiere elegir un λ algo mayor que el mínimo de validación para ganar más robustez, y se comenta que la mejora varía según el dataset. |
| [1:02:53](https://www.youtube.com/watch?v=SwH0rs5TW_Q&t=3773s) | **Resumen: ERM, RERM y mínimos cuadrados** | Se resumen los conceptos de riesgo empírico, ERM, RERM, validación de pérdida y regularizador, y las soluciones cerradas de least squares y ridge regression. |
