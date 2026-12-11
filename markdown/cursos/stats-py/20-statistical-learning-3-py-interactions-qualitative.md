# Statistical Learning: 3.Py Interactions, Qualitative Predictors and Other Details

**STATS-PY — Statistical Learning with Python** · Clase 20 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=d0K2mDclyXM)

## Resumen

Lab de regresión con statsmodels y ModelSpec de ISLP: cómo especificar interacciones, efectos polinómicos y variables cualitativas en la matriz de diseño. Se compara un modelo lineal con uno cuadrático usando ANOVA (test F) y se muestra cómo ModelSpec genera automáticamente las dummies de una variable categórica, como ShelveLoc en el dataset Carseats.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** ModelSpec, matriz de diseño, interacción entre variables, efecto polinómico (poly), modelos anidados, test F y ANOVA (anova_lm), estadístico F vs t, variable cualitativa / categórica, variables dummy, aliasing con el intercepto, residuos vs valores ajustados, statsmodels

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=d0K2mDclyXM) | **Interacciones entre variables con ModelSpec** | Se especifica una interacción pasando una tupla de columnas (lstat, age), y el modelo multiplica entrada por entrada las variables cuantitativas. |
| [01:04](https://www.youtube.com/watch?v=d0K2mDclyXM&t=64s) | **Efectos polinómicos con la función poly** | Se agrega un término cuadrático para lstat con poly(), que genera dos columnas con coeficientes separados, y se menciona la posibilidad de interactuar el polinomio con age. |
| [02:36](https://www.youtube.com/watch?v=d0K2mDclyXM&t=156s) | **Comparación de modelos anidados con ANOVA** | Se usa anova_lm de statsmodels para hacer un test F entre modelos anidados y decidir si pasar de lineal a cuadrático mejora significativamente el ajuste, y se relaciona el F con el t al cuadrado. |
| [03:39](https://www.youtube.com/watch?v=d0K2mDclyXM&t=219s) | **Variables cualitativas: dataset Carseats** | Se presenta el dataset Carseats para predecir ventas de sillas de auto a partir de variables como el precio de la competencia, el ingreso de la zona y la ubicación en la góndola (ShelveLoc). |
| [05:14](https://www.youtube.com/watch?v=d0K2mDclyXM&t=314s) | **Dummies automáticas y referencia del intercepto** | ModelSpec detecta ShelveLoc como categórica (reconocida por Pandas), crea una dummy por nivel y hay que dejar uno afuera porque queda aliased con el intercepto. |
| [06:17](https://www.youtube.com/watch?v=d0K2mDclyXM&t=377s) | **Cierre del lab de regresión** | Se da por terminado el lab de regresión y se anuncia que la próxima clase será sobre clasificación. |
