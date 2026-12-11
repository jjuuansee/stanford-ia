# Statistical Learning: 6.Py Ridge Regression and the Lasso

**STATS-PY — Statistical Learning with Python** · Clase 51 de 108 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=dI7xi5kRwwM)

## Resumen

Clase de STATS-PY (Statistical Learning with Python) sobre ridge regression y lasso usando ElasticNet de scikit-learn. Se muestra cómo calcular paths de regularización, combinar escalado y modelo con Pipeline, ajustar lambda con GridSearchCV y ElasticNetCV, y comparar ridge con lasso, que además de encoger coeficientes puede anularlos y hacer selección de variables.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Ridge regression, Lasso, ElasticNet (l1_ratio), Solution path, Regularización (lambda / alpha), Escalado de datos, Pipeline, Validación cruzada (KFold y ShuffleSplit), GridSearchCV, ElasticNetCV, Selección de variables, Error de test

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dI7xi5kRwwM) | **Introducción a ridge regression y lasso** | Se presentan ridge y lasso como alternativas a la selección forward stepwise, y se explica que lasso además selecciona modelo. |
| [00:30](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=30s) | **ElasticNet, escalado de datos y l1_ratio** | Se usa ElasticNet de scikit-learn porque interpola entre ridge (l1_ratio=0) y lasso (l1_ratio=1), y se justifica escalar las variables antes de penalizar. |
| [02:01](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=121s) | **Solution path del ridge en función de lambda** | Se calcula el path de coeficientes con ElasticNet.path sobre 100 valores de lambda y se grafica cómo se encogen los coeficientes. |
| [05:11](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=311s) | **Pipeline para escalar dentro de cada fold** | Se combinan escalado y estimador en un Pipeline para que la estandarización se haga solo con los datos de entrenamiento de cada fold, evitando fuga de información. |
| [07:22](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=442s) | **Validación con test-train split y ridge** | Se evalúa ridge con ShuffleSplit al 50% y se compara el error contra el modelo nulo (≈230.000 vs ≈134.000). |
| [09:25](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=565s) | **Búsqueda de lambda con GridSearchCV** | Se usa GridSearchCV sobre el pipeline para barrer alpha, obtener best_params y best_estimator, y graficar el error de validación contra la regularización. |
| [12:07](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=727s) | **Métricas: MSE vs R cuadrado y sobreajuste** | Se explica por qué neg_mean_squared_error es la métrica a maximizar, cómo cambia el resultado con R cuadrado y que en estos datos casi no hay sobreajuste visible. |
| [13:43](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=823s) | **ElasticNetCV y evaluación honesta en test** | Se presenta ElasticNetCV como método rápido de validación cruzada y se separa train y test para obtener un error final sin sesgo por la selección de lambda. |
| [15:18](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=918s) | **Lasso: solution path y coeficientes en cero** | Con l1_ratio=1 se obtiene el path del lasso, donde algunos coeficientes son exactamente cero para lambdas grandes y entran o salen del modelo de a uno. |
| [17:29](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=1049s) | **Comparación de error: ridge contra lasso** | Ambos métodos dan un error de test muy parecido (≈115.000), pero el lasso anula cinco o seis coeficientes mientras ridge deja todos distintos de cero. |
| [18:32](https://www.youtube.com/watch?v=dI7xi5kRwwM&t=1112s) | **Cierre y tarea de principal components** | Se muestra el MSE por validación cruzada con el lambda elegido por 5-fold y se deja como tarea offline principal components regression y partial least squares. |
