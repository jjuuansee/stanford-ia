# Statistical Learning: 12.1 Principal Components

**STATS-PY — Statistical Learning with Python** · Clase 89 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=kpuQqOzQXfM)

## Resumen

La clase introduce el aprendizaje no supervisado, en contraste con el supervisado, y se enfoca en Principal Components Analysis (PCA). Explica qué son las componentes principales como combinaciones lineales de máxima varianza, cómo se normalizan los loadings y cómo se calculan con SVD, con un ejemplo geométrico en dos dimensiones.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** aprendizaje no supervisado, aprendizaje supervisado, PCA (Principal Components Analysis), componentes principales, loadings (vector de cargas), varianza máxima, normalización de pesos (suma de cuadrados = 1), centrado de variables (media cero), SVD (descomposición en valores singulares), scores de componentes principales, reducción de dimensionalidad, clustering

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kpuQqOzQXfM) | **Supervisado vs. no supervisado: la diferencia de las etiquetas** | Se compara el aprendizaje supervisado, donde la etiqueta Y guía el entrenamiento, con el no supervisado, donde solo hay features X, usando el ejemplo de los bloques LEGO. |
| [01:37](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=97s) | **Objetivos del aprendizaje no supervisado y los dos métodos** | Se plantea que el objetivo es más difuso que la predicción de Y y se anticipan PCA, para visualizar datos o preprocesar features, y clustering, para agrupar observaciones. |
| [03:08](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=188s) | **Por qué crece la importancia del no supervisado** | Se dan ejemplos como subgrupos de cáncer de mama a partir de expresión génica, segmentación de compradores y agrupación de películas, y se explica que abundan los datos sin etiquetar porque etiquetarlos es costoso. |
| [05:50](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=350s) | **PCA: representación de baja dimensión de los datos** | Se presenta PCA como una técnica de los años 30 que encuentra una secuencia de combinaciones lineales de máxima varianza y no correlacionadas, útil para visualizar datos y como features para aprendizaje supervisado. |
| [07:23](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=443s) | **Definición formal de la primera componente y loadings** | Se define Z1 como combinación lineal de las X con pesos phi, se explica por qué hay que restringir los pesos a suma de cuadrados igual a 1 y se llaman loadings a esos pesos. |
| [08:23](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=503s) | **Ejemplo en dos dimensiones: gasto en publicidad y población** | Sobre el gráfico de publicidad vs. población, se muestra que la primera componente es la proyección en la dirección de máxima varianza y que la segunda es ortogonal a la primera, al no estar correlacionadas. |
| [09:26](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=566s) | **Cálculo de las componentes: centrado y SVD** | Se centran las columnas de X para que tengan media cero, de modo que la varianza sea la suma de cuadrados, y el problema de optimización con restricción se resuelve con la descomposición en valores singulares (SVD). |
| [11:00](https://www.youtube.com/watch?v=kpuQqOzQXfM&t=660s) | **Scores y lectura geométrica de la primera componente** | Los valores z obtenidos son los scores de la primera componente, que equivalen a las proyecciones de cada punto sobre la recta de máxima varianza, medidas desde el origen con signo positivo o negativo. |
