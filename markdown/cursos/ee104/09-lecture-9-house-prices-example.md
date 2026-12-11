# Lecture 9 - house prices example

**EE104 — Introduction to Machine Learning** · Clase 9 de 19 · 38 min · [Ver en YouTube](https://www.youtube.com/watch?v=zpD4omYRleA)

## Resumen

El video es un ejemplo práctico de regresión sobre el dataset de precios de casas de Ames, Iowa (Kaggle), donde se predice el logaritmo del precio a partir de features numéricas, ordinales y categóricas. Se muestran la preparación de los datos (embeddings, split train/test y estandarización), la regresión Ridge con selección de lambda, y el recorrido del código en Julia que implementa todo el proceso.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Regresión Ridge, Regularized empirical risk minimization, Embedding de features, One-hot encoding, Escala Likert, Estandarización sin data leakage, Split train/test 80/20, Error RMS sobre log del precio, Regularization path, Selección de lambda, Outliers, Broadcasting en Julia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zpD4omYRleA) | **Objetivo del ejemplo práctico integrador** | Se presenta la idea de recorrer un ejemplo simple que usa los temas vistos en el curso, con resultados esperables y el código necesario. |
| [00:37](https://www.youtube.com/watch?v=zpD4omYRleA&t=37s) | **Dataset de Kaggle y precios de casas en Ames** | Se describe Kaggle como plataforma de competencias y el dataset de 1.456 casas vendidas en Ames, Iowa, entre 2006 y 2010. |
| [01:45](https://www.youtube.com/watch?v=zpD4omYRleA&t=105s) | **Objetivo: predecir el log del precio** | Se define la meta de predecir el logaritmo del precio porque importa más el precio relativo, y la métrica de error RMS sobre el log en el test set. |
| [03:25](https://www.youtube.com/watch?v=zpD4omYRleA&t=205s) | **Variabilidad de precios y features del dataset** | Se muestra cómo el área habitable por sí sola explica poco el precio, y se decide usar unas 20 de las 80 features disponibles. |
| [03:57](https://www.youtube.com/watch?v=zpD4omYRleA&t=237s) | **Embedding de la variable objetivo y features numéricas** | Se define y como log del precio y se embeben sin cambios los campos numéricos como años y áreas en pies cuadrados. |
| [04:58](https://www.youtube.com/watch?v=zpD4omYRleA&t=298s) | **Features ordinales, Likert y one-hot** | Se codifican como enteros las variables ordinales, la calidad de cocina en escala Likert y se aplica one-hot a tipo de edificio y barrio, dando dimensión 48 más la constante. |
| [07:35](https://www.youtube.com/watch?v=zpD4omYRleA&t=455s) | **Split train/test y estandarización sin leakage** | Se separa 80/20 al azar, se calculan medias y desvíos solo con train y se aplican al test, manejando columnas con desvío cero. |
| [09:45](https://www.youtube.com/watch?v=zpD4omYRleA&t=585s) | **Regresión Ridge con pérdida cuadrática** | Se plantea minimizar el error cuadrático medio del log del precio con regularización cuadrática, sin regularizar el término constante. |
| [10:53](https://www.youtube.com/watch?v=zpD4omYRleA&t=653s) | **Barrido logarítmico de lambda** | Se eligen lambdas logarítmicamente espaciados entre 10^-3 y 10^3 y se resuelve el problema para cada uno para obtener los theta. |
| [12:30](https://www.youtube.com/watch?v=zpD4omYRleA&t=750s) | **Error de train vs test: sin sobreajuste** | Con este volumen de datos frente a la cantidad de features, la regularización aporta poco porque no hay riesgo serio de overfitting, con error mínimo de test cerca de 0,12. |
| [13:33](https://www.youtube.com/watch?v=zpD4omYRleA&t=813s) | **Regularization path y elección de lambda** | El camino de regularización muestra que los coeficientes empiezan a encogerse sin pérdida de performance, y se sugiere un lambda entre 0,1 y 1. |
| [14:37](https://www.youtube.com/watch?v=zpD4omYRleA&t=877s) | **Predicciones vs valores reales y outliers** | El gráfico de predicción contra verdad se agrupa cerca de la diagonal, con algunos outliers donde el modelo sobrestima mucho el precio. |
| [16:14](https://www.youtube.com/watch?v=zpD4omYRleA&t=974s) | **Importancia de features y efecto del barrio** | Los theta más grandes corresponden a áreas, año de construcción, condición y calidad, y el cambio de barrio puede variar el precio cerca de 4%. |
| [18:29](https://www.youtube.com/watch?v=zpD4omYRleA&t=1109s) | **Estructura de los archivos y ejecución del código** | Se explican house.jl para el cálculo y houseplots.jl para graficar, y se muestra que cada corrida cambia levemente por el split aleatorio. |
| [20:37](https://www.youtube.com/watch?v=zpD4omYRleA&t=1237s) | **Exploración de datos crudos y outliers grandes** | Se visualizan área habitable y tamaño de lote contra precio, y se observan casas extremadamente grandes que son outliers. |
| [21:42](https://www.youtube.com/watch?v=zpD4omYRleA&t=1302s) | **Carga de datos y eliminación de outliers en Julia** | La función load_data carga el CSV con la librería correspondiente y quita cuatro casas con más de 4.000 pies cuadrados de living. |
| [23:22](https://www.youtube.com/watch?v=zpD4omYRleA&t=1402s) | **Embedding de Y y broadcasting con dot** | Se convierten strings a números con stringtonumber aplicado elemento a elemento usando el operador punto y luego se toma el log del precio. |
| [26:34](https://www.youtube.com/watch?v=zpD4omYRleA&t=1594s) | **Construcción de X: numéricos, Likert y one-hot** | La función embedx arma la matriz de 1.456 por 48 usando closures para acceder a los datos y combinando las codificaciones con hcat. |
| [31:28](https://www.youtube.com/watch?v=zpD4omYRleA&t=1888s) | **Split de filas y estandarización en código** | Se generan índices aleatorios de train y test, se separan X_train0 e Y, y se calculan medias y desvíos, con la función que agrega la columna de unos. |
| [34:41](https://www.youtube.com/watch?v=zpD4omYRleA&t=2081s) | **Lambdas, Ridge en lote y list comprehension** | Se generan los lambdas con rangos y potencias de 10, se aplica ridge_regression a cada uno con list comprehension y se obtienen 50 vectores theta. |
| [36:42](https://www.youtube.com/watch?v=zpD4omYRleA&t=2202s) | **Cálculo de errores y mejor lambda en código** | Se calculan los errores RMS de train y test para cada theta y se identifica el mínimo de error de test, cerca de 0,122. |
| [37:47](https://www.youtube.com/watch?v=zpD4omYRleA&t=2267s) | **Cierre y extensiones: features más complejas** | Se mencionan posibles mejoras como features producto, más one-hot, eliminar outliers, y se anticipa que en este dataset no cambian mucho los resultados. |
