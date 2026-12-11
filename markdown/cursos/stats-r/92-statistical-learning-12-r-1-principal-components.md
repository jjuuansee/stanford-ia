# Statistical Learning: 12.R.1 Principal Components

**STATS-R — Statistical Learning with R** · Clase 92 de 104 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=YCwSrtSoZ9M)

## Resumen

El video es una demostración práctica de Principal Components (PCA) en R usando el dataset USArrests: se explica por qué hay que estandarizar las variables, cómo leer los loadings y los scores, y cómo interpretar un biplot. Se muestra que el primer componente mide el nivel total de crimen y el segundo el porcentaje de población urbana.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Principal Components Analysis (PCA), Varianza y linear combination, Estandarización (scale = TRUE), Loadings (rotation), Scores de componentes principales, Biplot, Componentes no correlacionados, USArrests dataset, prcomp(), Interpretación de componentes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=YCwSrtSoZ9M) | **Introducción a métodos no supervisados** | Se presenta la clase sobre PCA, K-means y clustering jerárquico, y se abre RStudio con R Markdown. |
| [00:32](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=32s) | **Exploración del dataset USArrests** | Se describe la estructura de los datos: 50 estados y variables de crimen más porcentaje de población urbana. |
| [01:05](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=65s) | **Por qué estandarizar antes de PCA** | Se explica que PCA depende de la varianza y que las diferencias de unidades y varianzas harían dominar a una sola variable, por lo que se estandarizan con scale = TRUE. |
| [02:09](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=129s) | **Ajuste con prcomp y lectura del resumen** | Se llama a prcomp, se imprimen las desviaciones estándar de los cuatro componentes y su orden decreciente. |
| [02:40](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=160s) | **Interpretación de loadings y signos** | Se muestra que el primer componente pondera casi igual los tres crímenes y el segundo al urbanismo, y que el signo de los loadings no importa. |
| [03:44](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=224s) | **Biplot del primer y segundo componente** | Se genera el biplot ajustando el tamaño de fuente con cex y se superponen las direcciones de los loadings sobre los estados. |
| [04:53](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=293s) | **Lectura del biplot: crimen y urbanismo** | Se interpreta el primer eje como nivel de crimen (Florida, Nevada, California frente a Maine, North Dakota) y el segundo como proporción urbana (New Jersey frente a Mississippi). |
| [05:55](https://www.youtube.com/watch?v=YCwSrtSoZ9M&t=355s) | **Cierre: valor práctico de PCA** | Se resume que el biplot condensa loadings y scores en un solo gráfico y se invita a usar PCA en el análisis de datos. |
