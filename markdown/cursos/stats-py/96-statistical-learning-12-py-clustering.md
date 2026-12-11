# Statistical Learning: 12.Py Clustering

**STATS-PY — Statistical Learning with Python** · Clase 96 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=xhLD4nEEVlE)

## Resumen

La clase compara dos métodos de clustering no supervisado con scikit-learn: K-means, que separa los datos en un número fijo de grupos, y el clustering jerárquico, que los construye de abajo hacia arriba. Se muestra cómo ajustar ambos, elegir cuántos clusters usar, leer un dendrograma y cortarlo por altura o por cantidad de grupos.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** K-means, Clustering jerárquico, Aprendizaje no supervisado, Número de clusters (k), n_init e inicializaciones aleatorias, Within cluster sum of squares, Linkage: complete, single y average, Matriz de distancias, Dendrograma, color_threshold, cut_tree

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xhLD4nEEVlE) | **Introducción: K-means versus clustering jerárquico** | Se presentan los dos métodos principales de clustering, uno de arriba hacia abajo y otro de abajo hacia arriba. |
| [00:34](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=34s) | **Ajuste de K-means con k=2 en datos sintéticos** | Se ajusta K-means con scikit-learn como método no supervisado y se revisan las etiquetas asignadas a cada punto. |
| [02:12](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=132s) | **Visualización de los clusters por etiqueta** | Se grafica el scatter plot coloreado por cluster y se nota que K-means separa muy bien los dos grupos construidos. |
| [02:42](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=162s) | **Probar K-means con tres clusters** | Se ajusta el mismo método con k=3 y se observa que la separación resulta menos clara que con dos grupos. |
| [03:45](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=225s) | **Parámetro n_init y la inicialización aleatoria** | Se explica que K-means parte de asignaciones aleatorias que mejoran iterativamente, y que n_init prueba varias corridas y se queda con la de menor within cluster sum of squares. |
| [04:49](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=289s) | **Clustering jerárquico y tipos de linkage** | Se contrasta el clustering jerárquico, que arranca con grupos chicos y los une, con K-means, y se comparan los linkages complete, single y average. |
| [05:52](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=352s) | **Ajuste jerárquico usando una matriz de distancias** | Se ajusta el clustering jerárquico con una matriz de distancias entre todas las observaciones, de 50 por 50 en este caso. |
| [07:59](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=479s) | **Primer dendrograma con complete linkage** | Se grafica el dendrograma con complete linkage y se explica que cada altura corresponde a la distancia en la que dos clusters se unieron. |
| [09:03](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=543s) | **Cortar el dendrograma con un umbral de color** | Se muestra que cada corte del dendrograma define un cluster y que el argumento color_threshold permite elegir ese corte. |
| [10:05](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=605s) | **Cortar por cantidad de clusters con cut_tree** | Se explica cómo obtener cuatro o cinco clusters desde el árbol y se presenta la función cut_tree para hacer el corte. |
| [11:07](https://www.youtube.com/watch?v=xhLD4nEEVlE&t=667s) | **Cortar el árbol por altura con cut_tree** | Se muestra que cut_tree también acepta una altura concreta, como 5, en lugar de un número de clusters. |
