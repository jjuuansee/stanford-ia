# Statistical Learning: 12.4 Hierarchical Clustering

**STATS-PY — Statistical Learning with Python** · Clase 92 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=yktzn-Mr2Nw)

## Resumen

El video presenta el clustering jerárquico aglomerativo (bottom-up), que une observaciones en pares o clusters según su distancia y resume el proceso en un dendrograma. Explica los distintos criterios de linkage y de distancia, el efecto de estandarizar variables, y por qué elegir K sigue siendo una decisión subjetiva. Cierra anticipando un caso real sobre cáncer de mama.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** clustering jerárquico aglomerativo, dendrograma, altura de unión en el dendrograma, complete linkage, single linkage, average linkage, centroid linkage, distancia euclídea, correlación como medida de disimilitud, estandarización de variables, corte del árbol para elegir K, K-means

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yktzn-Mr2Nw) | **Introducción: clustering jerárquico frente a K-means** | Se presenta el clustering jerárquico como alternativa a K-means que no requiere elegir K y entrega todas las particiones a la vez. |
| [00:33](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=33s) | **Clustering aglomerativo: la idea bottom-up** | Se explica que el método aglomerativo parte de cada observación como hoja y las combina sucesivamente en una jerarquía. |
| [01:06](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=66s) | **Ejemplo visual de uniones sucesivas** | Se muestra con cinco puntos cómo se van uniendo los pares más cercanos hasta formar un único cluster. |
| [02:40](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=160s) | **El dendrograma como resumen del clustering** | Se describe el dendrograma, donde la altura de cada unión corresponde a la distancia entre los elementos unidos. |
| [04:15](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=255s) | **Cortar el dendrograma con 45 puntos** | Se aplica el método a 45 puntos en dos dimensiones y se muestra que cortar el árbol a distintas alturas recupera las tres clases originales. |
| [05:19](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=319s) | **Un solo árbol da todos los valores de K** | Se explica que cortar el mismo dendrograma a distintas alturas produce desde 1 hasta n clusters. |
| [05:49](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=349s) | **Qué es la distancia entre clusters** | Se plantea la necesidad de definir qué significa la distancia entre un punto y un cluster, o entre dos clusters, que se llama linkage. |
| [06:19](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=379s) | **Complete, single y average linkage en imágenes** | Se ilustran con dibujos las tres medidas: distancia máxima, mínima y promedio entre pares de observaciones de dos clusters. |
| [07:22](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=442s) | **Centroid linkage: distancia entre centroides** | Se define centroid linkage como la distancia entre los centroides de dos clusters y se comenta que es común en genómica. |
| [08:25](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=505s) | **Ventajas y problemas de cada linkage** | Se comparan los linkages: single produce clusters alargados, complete y average dan árboles más balanceados, y centroid tiene problemas de inversiones. |
| [08:56](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=536s) | **Distancia entre observaciones: euclídea y correlación** | Se presenta la distancia euclídea como la más usada y la correlación entre perfiles como alternativa para series temporales. |
| [10:29](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=629s) | **Correlación frente a distancia euclídea con ejemplo** | Con un ejemplo se muestra que la correlación compara la forma de las curvas y no su nivel, y se discute usar correlación absoluta o cualquier distancia a medida. |
| [11:33](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=693s) | **Estandarizar variables antes de agrupar** | Se explica que variables en distintas unidades deben estandarizarse, porque de lo contrario dominan el PCA y el clustering, y que conviene probar ambas opciones. |
| [12:36](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=756s) | **Decisiones prácticas: distancia, linkage y K** | Se resumen las decisiones que hay que tomar al hacer clustering jerárquico: la medida de disimilitud, el linkage y el número de clusters. |
| [13:07](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=787s) | **Elegir K de forma subjetiva con el dendrograma** | Se explica que no hay un método estándar para elegir K y que se suele cortar el árbol donde las ramas se acortan más, citando el libro The Elements of Statistical Learning. |
| [14:12](https://www.youtube.com/watch?v=yktzn-Mr2Nw&t=852s) | **Selección de features y cierre del segmento** | Se advierte que cambiar las features usadas cambia el clustering y se anticipa la próxima clase con un caso real de cáncer de mama. |
