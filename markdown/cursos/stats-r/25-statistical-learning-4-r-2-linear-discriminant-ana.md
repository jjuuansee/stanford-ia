# Statistical Learning: 4.R.2 Linear Discriminant Analysis

**STATS-R — Statistical Learning with R** · Clase 25 de 104 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=WXhku-ISml8)

## Resumen

El video muestra una sesión en RStudio para aplicar linear discriminant analysis (LDA) con el dataset Smarket: se intenta predecir si el mercado sube o baja un día usando los retornos de los dos días previos. Después se ajusta el modelo con datos anteriores a 2005, se generan predicciones para ese año y se evalúa la tasa de clasificación correcta con una matriz de confusión.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Linear discriminant analysis (LDA), lda.fit y paquete MASS, Dataset Smarket (ISLR), Prior probabilities, Posterior probabilities, Función predict(), Subset de datos por año, Matriz de confusión, Tasa de clasificación correcta, Predicción de dirección del mercado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WXhku-ISml8) | **Bienvenida y carga de paquetes ISLR y MASS** | Se presenta la sesión en RStudio y se cargan los paquetes ISLR (datasets) y MASS (con la función de LDA), consultando la ayuda de la función. |
| [01:05](https://www.youtube.com/watch?v=WXhku-ISml8&t=65s) | **Planteo: predecir la dirección del mercado** | Se define la variable respuesta Direction y los predictores basados en los retornos de los dos días anteriores, con la idea de que el mercado es casi un random walk. |
| [01:39](https://www.youtube.com/watch?v=WXhku-ISml8&t=99s) | **Ajuste de lda.fit con datos anteriores a 2005** | Se ajusta el modelo con lda.fit usando una fórmula y un subset de years menores a 2005, reservando 2005 para la evaluación. |
| [02:41](https://www.youtube.com/watch?v=WXhku-ISml8&t=161s) | **Interpretación del resumen y del gráfico LDA** | Se leen las prior probabilities, las medias de grupo y los coeficientes LDA, y se observa en el gráfico que los histogramas de Up y Down casi se superponen. |
| [03:45](https://www.youtube.com/watch?v=WXhku-ISml8&t=225s) | **Subset de 2005 y predicciones con predict** | Se crea un data frame de test con las observaciones de 2005 usando subset() y se llama al método predict sobre el modelo ajustado. |
| [05:22](https://www.youtube.com/watch?v=WXhku-ISml8&t=322s) | **Depuración del error y estructura de la lista predict** | El primer intento de imprimir las predicciones falla por suponer un formato matriz; se revisa la clase del objeto, que es una lista que puede verse como data frame. |
| [06:24](https://www.youtube.com/watch?v=WXhku-ISml8&t=384s) | **Posterior probabilities, clase predicha y score LDA** | Se analizan las componentes del objeto predicho: la clase, la matriz de probabilidades posteriores Up/Down y los valores del score LDA, quedándose con la columna class. |
| [06:54](https://www.youtube.com/watch?v=WXhku-ISml8&t=414s) | **Matriz de confusión y tasa de aciertos** | Se arma una tabla entre la clase predicha y la real, y se calcula la tasa de clasificación correcta como la media de los aciertos, cerca de 0.56. |
| [07:56](https://www.youtube.com/watch?v=WXhku-ISml8&t=476s) | **Cierre y referencias al libro** | Se cierra la sesión remarcando que en la industria cualquier pequeña ventaja cuenta y se recomienda revisar más ejemplos y otros métodos en el libro. |
