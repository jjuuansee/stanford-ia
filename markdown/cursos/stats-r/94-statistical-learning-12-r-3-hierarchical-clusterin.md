# Statistical Learning: 12.R.3 Hierarchical Clustering

**STATS-R — Statistical Learning with R** · Clase 94 de 104 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=dJr7wBUYNgw)

## Resumen

El video introduce el clustering jerárquico en R a partir de una matriz de distancias, usando la función hclust y mostrando cómo leer el dendrograma. Compara los métodos de enlace complete, single y average, y evalúa los resultados contra las clases reales y contra K-means. Cierra con cómo visualizar las etiquetas del dendrograma y generar un informe HTML con R Markdown.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** clustering jerárquico, matriz de distancias, hclust, dendrograma, clustering aglomerativo (bottom-up), complete linkage, single linkage, average linkage, cutree, comparación con K-means, R Markdown

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dJr7wBUYNgw) | **Introducción al clustering jerárquico con hclust** | Se presenta el clustering jerárquico como alternativa al clustering por particiones, calculando una matriz de distancias de 100x100 con dist() y ajustando el modelo con hclust(). |
| [00:30](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=30s) | **Cómo buscar ayuda sobre R y hclust** | Se indica usar help() y la búsqueda web para consultar hclust, imprimir el ajuste y resolver dudas sobre R. |
| [01:02](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=62s) | **Dendrograma con enlace completo y cuatro clusters** | Se grafica el dendrograma de hclust con method='complete', se explica que es un método bottom-up que une clusters hasta llegar a uno solo y que las cuatro ramas grandes corresponden a las divisiones originales de los datos. |
| [01:39](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=99s) | **Métodos de enlace: complete, single y average** | Se define la distancia entre clusters según complete (máxima), single (mínima) y average (intermedia), y se muestra que single genera clusters alargados que no reflejan bien los cuatro grupos. |
| [02:41](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=161s) | **Cortar el árbol en cuatro clusters con cutree** | Se usa cutree() con k=4 para obtener las asignaciones de cluster y se tabulan con table() contra las etiquetas reales, encontrando tres clasificaciones erróneas. |
| [04:20](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=260s) | **Comparación de hclust con K-means** | Se tabulan las asignaciones de K-means contra las reales, observando dos desacuerdos y coincidencias mayoritarias entre ambos métodos. |
| [04:51](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=291s) | **Opciones avanzadas para colorear dendrogramas** | Se mencionan formas técnicas de colorear las hojas del dendrograma según la pertenencia original u otras variables, y se recomienda buscar funciones específicas si se necesitan. |
| [05:21](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=321s) | **Etiquetar hojas del dendrograma con el cluster original** | Se usa el argumento labels de plot() para mostrar la asignación original de cada punto, lo que permite ver visualmente que algunos puntos quedaron mal asignados. |
| [05:53](https://www.youtube.com/watch?v=dJr7wBUYNgw&t=353s) | **Informe reproducible con R Markdown y knit a HTML** | Se muestra que el análisis es un documento de R Markdown en RStudio que se puede knitear a HTML con resultados y figuras para compartir con colegas. |
