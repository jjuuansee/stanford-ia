# Statistical Learning: 8.R.2 Random Forests and Boosting

**STATS-R — Statistical Learning with R** · Clase 61 de 104 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=98mnFELJ8z8)

## Resumen

El video muestra cómo usar random forests y boosting en R para predecir la mediana del valor de las viviendas con el dataset Boston Housing. Compara el efecto de mtry en random forest con los árboles poco profundos y muchos de boosting con GBM, y cierra con las diferencias entre ambos métodos en overfitting y tuning.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** random forests, bagging, mtry, out-of-bag error, boosting, GBM, shrinkage, interaction depth, variable importance, partial dependence plots, bias-variance, overfitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=98mnFELJ8z8) | **Introducción a random forests y boosting en R** | Se presentan los dos métodos, la idea de promediar árboles para reducir varianza y los paquetes randomForest y GBM. |
| [00:34](https://www.youtube.com/watch?v=98mnFELJ8z8&t=34s) | **Partición train y test del Boston Housing** | Se carga el dataset MASS, se fija una semilla y se arma un conjunto de entrenamiento de 300 de las 506 observaciones. |
| [01:07](https://www.youtube.com/watch?v=98mnFELJ8z8&t=67s) | **Descripción del dataset Boston Housing** | Se explican las variables de los 506 suburbios de Boston, como criminalidad, habitaciones y antigüedad, y la respuesta medv del censo de 1970. |
| [01:39](https://www.youtube.com/watch?v=98mnFELJ8z8&t=99s) | **Ajuste inicial de random forest sobre medv** | Se ajusta un random forest con 500 árboles usando todas las variables como predictores y se leen el error y la varianza explicada. |
| [02:42](https://www.youtube.com/watch?v=98mnFELJ8z8&t=162s) | **Error out-of-bag y el parámetro mtry** | Se explica que el error OOB es una estimación casi insesgada del error de predicción y que mtry define cuántas variables se consideran en cada split para decorrelacionar los árboles. |
| [03:46](https://www.youtube.com/watch?v=98mnFELJ8z8&t=226s) | **Bucle sobre mtry de 1 a 13** | Se ajustan 13 random forests de 400 árboles cada uno, registrando el error OOB y el error de test para cada valor de mtry. |
| [04:49](https://www.youtube.com/watch?v=98mnFELJ8z8&t=289s) | **Gráfico de error OOB y test según mtry** | Se grafican ambos errores con matplot, con leyenda, y se comparan las curvas por mtry. |
| [06:23](https://www.youtube.com/watch?v=98mnFELJ8z8&t=383s) | **Variabilidad de los errores y plateau en mtry** | Se advierte que las estimaciones de error están muy correlacionadas y tienen variabilidad, y que mtry alrededor de 4 u 8 da el mejor rendimiento en una meseta. |
| [07:25](https://www.youtube.com/watch?v=98mnFELJ8z8&t=445s) | **Árbol único frente a random forest y bagging** | Se muestra que un árbol bushy tiene error cercano a 26 y que random forest lo reduce a la mitad, mientras que bagging usa las 13 variables en cada split. |
| [07:58](https://www.youtube.com/watch?v=98mnFELJ8z8&t=478s) | **Random forest y boosting: varianza frente a sesgo** | Se contrasta que random forest reduce varianza con árboles grandes, mientras que boosting ataca el sesgo con árboles chicos. |
| [08:30](https://www.youtube.com/watch?v=98mnFELJ8z8&t=510s) | **Ajuste de boosting con GBM y sus parámetros** | Se ajusta GBM con distribución gaussiana, 10000 árboles, interaction depth 4 y shrinkage 0.01, y se revisa su resumen. |
| [09:32](https://www.youtube.com/watch?v=98mnFELJ8z8&t=572s) | **Importancia de variables: rooms y lstat** | El gráfico de importancia muestra que rooms y lstat son las variables más influyentes, con el resto con un rol menor. |
| [10:35](https://www.youtube.com/watch?v=98mnFELJ8z8&t=635s) | **Gráficos de dependencia parcial de las variables top** | Se interpreta que más proporción de población de bajo estatus baja el precio y más habitaciones lo suben. |
| [11:07](https://www.youtube.com/watch?v=98mnFELJ8z8&t=667s) | **Tuning pendiente: cross-validation y shrinkage** | Se aclara que no se hace cross-validation para elegir la cantidad de árboles ni el shrinkage, y que boosting requiere más ajuste fino que random forest. |
| [11:38](https://www.youtube.com/watch?v=98mnFELJ8z8&t=698s) | **Predicciones de boosting por cantidad de árboles** | Se arma una grilla de 100 a 10000 árboles en pasos de 100 y se predice el test con predict sobre el modelo boosted. |
| [12:41](https://www.youtube.com/watch?v=98mnFELJ8z8&t=761s) | **Cálculo del error de test por cantidad de árboles** | Se usa apply y el reciclado de medv para calcular el error cuadrático medio de cada columna de predicciones. |
| [13:13](https://www.youtube.com/watch?v=98mnFELJ8z8&t=793s) | **Curva de error de boosting: sin overfitting** | El error de test baja y se estabiliza sin subir con más árboles, lo que muestra que boosting es reacio al overfitting. |
| [13:43](https://www.youtube.com/watch?v=98mnFELJ8z8&t=823s) | **Comparación gráfica de boosting contra random forest** | Se intenta superponer el error de boosting con el mejor error de random forest, con un error de graficado en el medio, y se observa que boosting queda por debajo. |
| [14:50](https://www.youtube.com/watch?v=98mnFELJ8z8&t=890s) | **Conclusiones: random forest simple y boosting con tuning** | Se concluye que boosting suele superar a random forest si se tuneán sus parámetros, mientras que random forest es fácil, no hace overfitting con más árboles y solo tiene mtry. |
