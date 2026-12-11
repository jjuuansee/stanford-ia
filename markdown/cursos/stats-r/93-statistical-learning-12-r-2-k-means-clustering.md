# Statistical Learning: 12.R.2 K means Clustering

**STATS-R — Statistical Learning with R** · Clase 93 de 104 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=j6aM9ITqLIY)

## Resumen

El video explica K-means clustering, un método no supervisado para encontrar grupos en los datos, y lo demuestra con datos simulados en 2D. Muestra cómo generar datos con 4 clusters conocidos, ejecutar K-means con random starts, interpretar su salida y comparar sus asignaciones con los clusters originales.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** K-means clustering, Clusters, Datos simulados en 2D, Semilla aleatoria (set.seed), Medias de cluster (centroides), Random starts, Suma de cuadrados intra-cluster, Between sum of squares / total sum of squares, Porcentaje de varianza explicada, Elección del número de clusters (k), Etiquetas de cluster arbitrarias, Visualización de asignaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=j6aM9ITqLIY) | **Introducción a K-means clustering** | Se presenta K-means como herramienta para encontrar clusters en cualquier dimensión, y se elige demostrarlo en 2D para poder visualizar los resultados. |
| [00:32](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=32s) | **Generación de datos gaussianos en 2D** | Se fija la semilla aleatoria y se simulan 100 observaciones con normales estándar en dos columnas. |
| [01:02](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=62s) | **Medias desplazadas para imponer 4 clusters** | Se generan medias aleatorias con mayor desvío para desplazar las gaussianas y crear 4 grupos conocidos. |
| [02:03](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=123s) | **Asignación de cada punto a su cluster** | Se muestrea al azar la pertenencia de cada observación a un cluster y se suma la media correspondiente usando indexación vectorial en R. |
| [02:35](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=155s) | **Visualización de los clusters verdaderos** | Se grafican los datos coloreados según el cluster original que les fue asignado al generarlos. |
| [03:06](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=186s) | **Ejecución de K-means con k=4** | Se llama a K-means sin revelar los clusters reales, indicando k=4 y, en comparación, qué pasaría con k=3 (se fusionarían dos clusters). |
| [03:38](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=218s) | **Random starts y riesgo de soluciones malas** | Se explica que K-means arranca desde posiciones aleatorias de los clusters, por lo que conviene repetir con 15 random starts porque son baratos y un mal arranque puede dar una mala solución. |
| [04:09](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=249s) | **Salida de K-means: medias, asignaciones y sumas de cuadrados** | Se interpretan las medias de los clusters, el vector de asignaciones y las sumas de cuadrados dentro de cada cluster, junto con el porcentaje de varianza explicada como una especie de R² para clustering. |
| [04:41](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=281s) | **Graficado de los clusters encontrados** | Se grafican los puntos con círculos grandes de color según la asignación que encontró K-means. |
| [05:14](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=314s) | **Comparación con clusters originales y colores** | Se superponen los clusters originales dentro de los círculos y se detecta un desajuste de colores, porque el orden de las etiquetas es arbitrario y hay que reasignarlas. |
| [05:44](https://www.youtube.com/watch?v=j6aM9ITqLIY&t=344s) | **Errores de asignación y cierre del tema** | Se analizan puntos mal asignados, que suelen estar cerca de otro cluster, y se cierra con la utilidad de los gráficos para evaluar resultados en 2D. |
