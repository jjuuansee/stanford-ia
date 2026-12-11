# Statistical Learning: 3.Py Linear Regression and statsmodels Package

**STATS-PY — Statistical Learning with Python** · Clase 18 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=mKalBNrxToU)

## Resumen

El video introduce la regresión lineal en Python con statsmodels y el paquete ISLP. Muestra cómo construir matrices de diseño con model spec, un transformer de scikit-learn, y cómo ajustar un modelo OLS sobre el dataset Boston Housing. Cierra con predicciones e intervalos de confianza en nuevos puntos.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Regresión lineal, statsmodels, OLS (mínimos cuadrados ordinarios), Matriz de diseño, model spec (ISLP), Transformers fit/transform, Intercepto, Boston Housing dataset, load_data (ISLP), Intervalos de confianza, Predicción en nuevos puntos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mKalBNrxToU) | **Introducción al capítulo y primeros imports** | Se presenta el capítulo de regresión lineal, las herramientas nuevas del paquete ISLP y se explica por qué se usa la librería statsmodels. |
| [01:37](https://www.youtube.com/watch?v=mKalBNrxToU&t=97s) | **Carga de Boston y regresión simple con OLS** | Se carga el dataset Boston con load_data, se arma una matriz de diseño a mano con intercepto y lstat, y se ajusta un OLS mostrando el resumen del modelo. |
| [03:41](https://www.youtube.com/watch?v=mKalBNrxToU&t=221s) | **Model spec como transformer de scikit-learn** | Se explica que model spec funciona como un transformer con los métodos fit y transform, se comparan los términos matriz de diseño y model matrix y se remarca lo tedioso que es armar las matrices a mano. |
| [05:17](https://www.youtube.com/watch?v=mKalBNrxToU&t=317s) | **Construcción de la matriz de diseño con model spec** | Se usa model spec con una sola variable pasada como lista de nombres de columnas, se llama a transform y se nota que el intercepto se agrega por defecto. |
| [06:52](https://www.youtube.com/watch?v=mKalBNrxToU&t=412s) | **Predicciones e intervalos en nuevos puntos** | Se aplica transform a un nuevo data frame con valores de lstat, y con get_prediction de statsmodels se obtienen valores ajustados e intervalos de confianza, cerrando con la regresión lineal simple y el paso a la regresión múltiple. |
