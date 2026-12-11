# Statistical Learning: 6.9 Dimension Reduction Methods

**STATS-PY — Statistical Learning with Python** · Clase 48 de 108 · 4 min · [Ver en YouTube](https://www.youtube.com/watch?v=bpto4g5l_go)

## Resumen

El video presenta la reducción de dimensión como una tercera familia de métodos para regresión lineal, junto a subset selection y ridge/lasso. La idea es construir m combinaciones lineales de los p predictores originales (con m < p) y ajustar un modelo por mínimos cuadrados sobre esos nuevos predictores. Luego explica que el modelo resultante sigue siendo lineal en los X originales, pero con coeficientes restringidos, lo que permite equilibrar sesgo y varianza.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** reducción de dimensión, combinaciones lineales de predictores, predictores Z, coeficientes phi, mínimos cuadrados, subset selection, ridge regression, lasso, restricción sobre los coeficientes beta, compromiso sesgo-varianza, condición m < p

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:02](https://www.youtube.com/watch?v=bpto4g5l_go&t=2s) | **Repaso de subset selection, ridge y lasso** | Se recuerda que subset selection usa un subconjunto de predictores y ridge/lasso usa todos con shrinkage, y se introduce la reducción de dimensión como el último método de la clase. |
| [00:33](https://www.youtube.com/watch?v=bpto4g5l_go&t=33s) | **Idea de la reducción de dimensión** | En lugar de usar los p predictores originales, se construyen m nuevos predictores como combinaciones lineales, con m menor que p, y se ajusta el modelo con mínimos cuadrados. |
| [01:05](https://www.youtube.com/watch?v=bpto4g5l_go&t=65s) | **Definición formal de los Z como combinaciones lineales** | Cada Z_m se define como la suma de los p predictores multiplicados por constantes phi_mj, que se verán más adelante de dónde salen. |
| [02:09](https://www.youtube.com/watch?v=bpto4g5l_go&t=129s) | **Reescritura del modelo en términos de los X** | Al reemplazar la definición de los Z y reordenar las sumas, el modelo termina siendo una combinación lineal de los X originales con coeficientes beta_j de una forma particular. |
| [03:12](https://www.youtube.com/watch?v=bpto4g5l_go&t=192s) | **Coeficientes beta con forma restringida** | El método da un modelo lineal en los X, pero los beta_j deben cumplir una forma muy específica, así que es una restricción distinta a la de ridge. |
| [03:44](https://www.youtube.com/watch?v=bpto4g5l_go&t=224s) | **Comparación con ridge y lasso** | Se explica que, como en ridge y lasso, hay una restricción sobre los coeficientes, pero aquí la restricción no es sobre la suma de los betas al cuadrado sino sobre su forma, con una interpretación de mínimos cuadrados sobre nuevas features. |
| [04:16](https://www.youtube.com/watch?v=bpto4g5l_go&t=256s) | **Sesgo-varianza y la condición m < p** | La ganancia viene del compromiso sesgo-varianza, con bajo sesgo y baja varianza frente a mínimos cuadrados comunes, y si m es igual a p el método se reduce a mínimos cuadrados sobre los datos originales. |
