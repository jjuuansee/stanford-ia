# Statistical Learning: 6.2 Stepwise Selection

**STATS-PY — Statistical Learning with Python** · Clase 41 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=ynXq-Gw1xfE)

## Resumen

La clase compara best subset selection con los métodos stepwise para elegir predictores en regresión lineal. Explica por qué buscar entre todos los modelos no escala y puede sobreajustar, y cómo forward stepwise recorre solo una parte del espacio de modelos. Cierra con un ejemplo de datos de crédito que muestra por qué el mejor RSS en entrenamiento no siempre da el mejor modelo en test.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** best subset selection, forward stepwise selection, backward stepwise selection, RSS, deviance, sobreajuste (overfitting), varianza, modelos anidados, correlación entre predictores, AIC, BIC y validación cruzada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ynXq-Gw1xfE) | **Deviance como generalización del RSS** | Se explica que para otros modelos se usa la deviance (-2 por el log-likelihood), que en mínimos cuadrados equivale al RSS. |
| [00:31](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=31s) | **Cantidad de submodelos: 2^p** | Con p predictores hay 2^p submodelos posibles, por ejemplo 2^10 puntos grises en la figura de crédito. |
| [01:03](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=63s) | **Límites computacionales de best subset** | Con 40 predictores son alrededor de un billón de modelos, y los paquetes suelen cortar cerca de 30 o 40 porque no pueden evaluarlos todos. |
| [02:08](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=128s) | **Sobreajuste al revisar demasiados modelos** | Al mirar tantos modelos es fácil elegir uno que luce bien en los datos de entrenamiento por azar y no generaliza a un test set. |
| [02:39](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=159s) | **Stepwise: menos modelos, menos varianza** | Stepwise evalúa del orden de p² modelos, y explorar un subconjunto puede ser mejor que buscar el óptimo exacto porque reduce la varianza. |
| [03:42](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=222s) | **Cuándo conviene best subset** | Se sugiere usar best subset solo con un puñado de predictores, quizás no más de 10 o 20. |
| [04:12](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=252s) | **Forward y backward: punto de partida** | Forward arranca con un modelo sin predictores (solo intercepto) y backward con todos los predictores, y ambos son parecidos salvo ese punto de partida. |
| [04:44](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=284s) | **Algoritmo de forward stepwise** | En cada paso se agrega al modelo anterior el predictor que más mejora el ajuste, partiendo del modelo nulo M0 hasta llegar a Mp. |
| [06:20](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=380s) | **Modelos anidados y criterios de elección** | Los modelos generados son anidados, y como RSS y R² no sirven para comparar tamaños distintos, se elige con validación cruzada, AIC o BIC. |
| [07:25](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=445s) | **Ventaja computacional: p² contra 2^p** | Forward evalúa p + (p-1) + ... modelos, que es mucho menos que los 2^p de best subset. |
| [08:29](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=509s) | **Curvas de RSS: stepwise frente a best subset** | Las dos curvas coinciden en el modelo nulo y en el modelo completo, pero la de stepwise queda por encima en los tamaños intermedios. |
| [09:33](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=573s) | **Stepwise no garantiza el mejor modelo** | El mejor modelo de k predictores puede no contener al mejor de k-1, y forward no puede capturar esa combinación. |
| [10:38](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=638s) | **Ejemplo con datos de crédito** | Hasta M3 ambos métodos eligen las mismas variables, pero en M4 best subset elige cards, income, student y limit, mientras forward conserva rating. |
| [11:42](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=702s) | **Entrenamiento no garantiza buen test** | Un modelo con menor RSS en entrenamiento puede rendir peor en datos de test independientes, que son los que realmente importan. |
| [12:12](https://www.youtube.com/watch?v=ynXq-Gw1xfE&t=732s) | **Correlación entre predictores como causa** | Si los predictores no estuvieran correlacionados, ambos métodos elegirían las mismas variables, pero la correlación típica entre features genera la diferencia. |
