# Statistical Learning: 8.Py Tree-Based Methods

**STATS-PY — Statistical Learning with Python** · Clase 65 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=AVTfC5WnDTo)

## Resumen

El video es el lab del capítulo 8 sobre métodos basados en árboles con scikit-learn. Parte de un árbol de regresión con poda por cost complexity y después compara bagging, random forest y boosting sobre el dataset Boston, usando el error cuadrático medio en test.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** árbol de regresión, cost complexity pruning, GridSearchCV, bagging, bootstrap, random forest, max_features, importancia de variables, boosting, residuos, staged_predict, learning rate, trade-off sesgo-varianza, random_state

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=AVTfC5WnDTo) | **Objetivos del lab del capítulo 8** | Se presenta el plan: árboles individuales como punto de partida y luego random forest y boosting como métodos de ensamble. |
| [00:31](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=31s) | **Regresión con árboles en scikit-learn** | Se aclara que se usará regresión, con RandomForestRegressor, GradientBoostingRegressor y DecisionTreeRegressor en lugar de los clasificadores. |
| [01:02](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=62s) | **Uso de fit y predict en estimadores sklearn** | Se explica que los árboles usan la misma interfaz fit y predict que en el capítulo 4, y que la validación cruzada funciona igual que en el capítulo 6. |
| [01:33](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=93s) | **Dataset Boston y matriz de diseño sin intercepto** | Se arma la matriz de diseño del dataset Boston sin columna de intercepto y se convierte a array, porque ese es el formato preferido para el árbol. |
| [02:34](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=154s) | **Ajuste y visualización de un árbol de regresión** | Se hace el split train/test, se ajusta el árbol y se muestra con plot_tree cómo una observación recorre las ramas hasta una hoja. |
| [04:06](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=246s) | **Poda por cost complexity con validación** | Se optimiza el parámetro de poda con GridSearchCV en los datos de entrenamiento y se evalúa el mejor árbol en test, con un MSE cercano a 28. |
| [05:40](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=340s) | **Bagging y la idea del bootstrap** | Se repasa que bagging promedia árboles ajustados sobre muestras bootstrap, y que random forest agrega muestreo aleatorio de features en cada split. |
| [06:45](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=405s) | **Random forest en sklearn y random_state** | Se ajusta RandomForestRegressor en train, se evalúa en test con MSE de 14 y se explica por qué random_state fija la reproducibilidad. |
| [08:18](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=498s) | **Bagging versus random forest con max_features** | Se muestra que usar todas las features en cada split equivale a bagging y que bajar max_features convierte el modelo en random forest; los defaults difieren entre regresión y clasificación. |
| [09:24](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=564s) | **Número de árboles y max_features reducido** | Se observa que subir a 500 árboles casi no mejora el error porque los árboles promedian a un límite, y que fijar max_features en 6 empeora el MSE de 14.6 a 20. |
| [10:29](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=629s) | **Importancia de variables en random forest** | Se usan las medidas de importancia por mejora promedio en MSE y se concluye que lstat y rooms son las variables más relevantes, coherente con el árbol simple. |
| [11:06](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=666s) | **Boosting: árboles ajustados a residuos** | Se contrasta boosting, que ajusta cada árbol sobre los residuos del modelo previo, con random forest, y se introduce el trade-off sesgo-varianza en la cantidad de árboles. |
| [12:42](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=762s) | **Error de train y test según número de árboles** | Se usa staged_predict para graficar el error de entrenamiento y de test en función de los árboles; el error de test llega a 14.5, apenas mejor que random forest. |
| [14:15](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=855s) | **Learning rate y otros hiperparámetros de boosting** | Se cambia el learning rate para mostrar que el estimador tiene muchos parámetros de ajuste, aunque en este caso no cambia el resultado. |
| [14:46](https://www.youtube.com/watch?v=AVTfC5WnDTo&t=886s) | **Cierre: diferencias entre bagging y boosting** | Se resume que random forest ajusta árboles idénticos sobre datos aleatorizados y boosting ajusta árboles sobre residuos, y se menciona BART como tema que no se cubre. |
