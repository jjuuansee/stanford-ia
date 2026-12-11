# Statistical Learning: 6.6 Shrinkage methods and ridge regression

**STATS-PY — Statistical Learning with Python** · Clase 45 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=lLlG5xkyqIA)

## Resumen

El video presenta los métodos de shrinkage, en particular ridge regression, como alternativa a least squares. Explica cómo la penalización L2 encoge los coeficientes hacia cero, cómo elegir lambda con validación cruzada y por qué es necesario estandarizar los predictores. Cierra mostrando que ridge reduce la varianza sin llevar coeficientes exactamente a cero, lo que motiva el lasso.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Ridge regression, Shrinkage penalty (penalización L2), Least squares y RSS, Tuning parameter lambda, Validación cruzada para elegir lambda, Norma L2 de los coeficientes, Estandarización de predictores, Trade-off sesgo-varianza, Error cuadrático medio (MSE), Ridge vs. selección de variables, Lasso (motivación)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lLlG5xkyqIA) | **Repaso de selección de modelos y límites de least squares** | Se recuerdan forward/backward stepwise y all subsets, todos ajustados por least squares, y se introduce la idea de shrinkage con ridge y lasso para datasets muy grandes. |
| [01:03](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=63s) | **Relevancia e historia de los métodos de shrinkage** | Se comenta que ridge fue propuesto en los 70 pero se popularizó recién con la computación rápida, y que estos métodos siguen siendo un área de investigación activa. |
| [01:35](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=95s) | **Definición de ridge regression: RSS más penalización** | Se compara la función objetivo de least squares (RSS) con la de ridge, que suma un término lambda por la suma de los coeficientes al cuadrado, y se explica el balance entre ajuste y tamaño de los coeficientes. |
| [02:38](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=158s) | **Rol de lambda y por qué encoger hacia cero** | Con lambda igual a cero se obtiene least squares, y al crecer lambda los coeficientes se acercan a cero; se justifica que cero es el valor natural porque equivale a sacar el predictor del modelo. |
| [03:42](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=222s) | **Trayectorias de coeficientes en el dataset Credit** | Se grafican los coeficientes estandarizados contra lambda en el dataset Credit y se explica cómo leer una sección vertical del gráfico para un lambda dado, por ejemplo lambda igual a 100. |
| [06:17](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=377s) | **Gráfico alternativo con la norma L2 normalizada** | Se presenta la misma información con el eje x como la razón entre la norma L2 de ridge y la de least squares, y se aclara por qué ese eje termina en 1. |
| [08:21](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=501s) | **Importancia de estandarizar los predictores** | Se explica que least squares es invariante a la escala, pero ridge no, porque los coeficientes compiten en una misma penalización, y se describe cómo estandarizar dividiendo por el desvío estándar. |
| [10:31](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=631s) | **Ejemplo simulado: sesgo, varianza y error de test** | En una simulación con 50 observaciones y 45 predictores se muestra que ridge reduce la varianza sin aumentar mucho el sesgo, bajando el MSE de test respecto de least squares en una zona intermedia de lambda. |
| [12:05](https://www.youtube.com/watch?v=lLlG5xkyqIA&t=725s) | **Limitación de ridge y motivación para el lasso** | Se señala que los coeficientes de ridge quedan cerca de cero pero casi nunca son exactamente cero, por lo que no hace selección de variables, y se anticipa que el lasso sí lo logra. |
