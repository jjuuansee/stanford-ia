# Statistical Learning: 6.1 Introduction and Best Subset Selection

**STATS-PY — Statistical Learning with Python** · Clase 40 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=nsv5rEV3mVI)

## Resumen

Clase del curso Statistical Learning con Daniela Witten como invitada, sobre selección de modelos y regularización en regresión lineal. Se presenta el motivo de ajustar el modelo lineal de otra manera y se explica en detalle el método de best subset selection, con un ejemplo sobre el dataset Credit. El cierre plantea por qué RSS y R2 no sirven para comparar modelos de distinto tamaño.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Modelo lineal, Least squares, Interpretabilidad, Alta dimensionalidad (p mayor que n), Subset selection, Best subset selection, Modelo nulo M0, Combinaciones p choose k, Residual sum of squares (RSS), R cuadrado, Test error vs training error, Cross-validation, Cp, BIC y R cuadrado ajustado, Dataset Credit

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nsv5rEV3mVI) | **Bienvenida y presentación de Daniela Witten** | Se presenta a la invitada, exestudiante de posgrado del profesor, que cuenta su trayectoria desde matemática y biología hasta su doctorado en estadística en Stanford. |
| [01:02](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=62s) | **Modelo lineal y por qué sigue siendo útil** | Se recuerda el modelo lineal con predictores X1 a Xp y se explica que, por ser simple e interpretable, merece formas alternativas de ajuste más allá de least squares. |
| [02:06](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=126s) | **Alta dimensionalidad y necesidad de reducir features** | Cuando p es mucho mayor que n, least squares no tiene solución definida, así que hay que seleccionar o regularizar para predecir mejor y evitar sobreajuste. |
| [03:40](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=220s) | **Tres familias de métodos de selección y reducción** | Se presentan subset selection, shrinkage (ridge y lasso) y reducción de dimensión (PCR y partial least squares), y se aclara que todo se explica en regresión lineal pero aplica también a logística y otros modelos. |
| [05:46](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=346s) | **Best subset selection: la idea general** | Se plantea elegir el mejor modelo entre todos los subconjuntos posibles de p predictores, empezando por el modelo nulo M0 que solo predice la media. |
| [06:47](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=407s) | **Combinaciones p choose k y modelos de tamaño dos** | Se introduce la notación p choose k, con su fórmula factorial, para contar cuántos modelos hay con k predictores y elegir el mejor de cada tamaño hasta Mp. |
| [07:18](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=438s) | **Cómo elegir el mejor modelo de cada tamaño** | Dentro de cada tamaño se elige el de menor RSS o mayor R cuadrado, pero para elegir entre tamaños distintos hace falta cuidado porque el error de entrenamiento no alcanza. |
| [08:19](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=499s) | **Criterios para el modelo final: CV, Cp, BIC y R2 ajustado** | Se mencionan cross-validation, Cp de Mallows, BIC y R cuadrado ajustado como formas de estimar el error de test y elegir un único modelo entre M0 y Mp. |
| [08:49](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=529s) | **Ejemplo con el dataset Credit y sus 10 predictores** | Se presenta el dataset Credit, con 10 predictores (una categórica con tres niveles codificada con dummies) para predecir el balance de la tarjeta, y se plantea evaluar todos los submodelos. |
| [09:22](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=562s) | **Frontera de RSS sobre 2^10 submodelos** | Se grafica el RSS de los 2^10 submodelos posibles contra su cantidad de predictores, y la línea roja marca el mejor modelo de cada tamaño. |
| [10:25](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=625s) | **RSS y R cuadrado según el tamaño del modelo** | Se comparan los gráficos de RSS y de R cuadrado contra el número de predictores, y se observa que al crecer el modelo el RSS baja y el R cuadrado sube. |
| [11:27](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=687s) | **Por qué el RSS nunca empeora al agregar variables** | Rob explica que un modelo más grande puede igualar al anterior poniendo en cero el coeficiente nuevo, así que la curva puede quedar plana pero nunca subir. |
| [12:30](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=750s) | **Por qué comparar modelos de distinto tamaño es delicado** | Comparar un modelo de cuatro predictores con uno de ocho es como comparar manzanas con naranjas, porque el de más variables siempre tiene menor RSS, y por eso hace falta un criterio que penalice la complejidad. |
| [13:33](https://www.youtube.com/watch?v=nsv5rEV3mVI&t=813s) | **Adelanto del criterio para elegir el modelo** | Se cierra anticipando que en los próximos minutos se explicará cómo elegir de forma significativa entre modelos con distinto conjunto de predictores. |
