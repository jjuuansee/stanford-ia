# Lecture 2.3 - Traditional Feature-based Methods: Graph

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 6 de 47 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=buzsHTa4Hgs)

## Resumen

La clase presenta cómo describir la estructura de un grafo completo mediante graph kernels, que miden similitud entre grafos y se combinan con modelos como kernel SVM. Explica el graphlet kernel, con sus límites de costo exponencial, y el kernel Weisfeiler-Lehman, basado en color refinement, que es eficiente y muy competitivo. Cierra con un repaso de los tres enfoques tradicionales de ML sobre grafos: features de nodos, de enlaces y de grafos completos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Graph-level features, Graph kernel, Kernel matrix positive semi-definite, Feature vector Phi (bag-of-words), Degree kernel, Graphlet kernel, Normalización del conteo de graphlets, Complejidad exponencial de conteo de graphlets, Weisfeiler-Lehman (color refinement), Kernel Weisfeiler-Lehman, Kernel SVM, Complejidad lineal en número de aristas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=buzsHTa4Hgs) | **Motivación: features para grafos completos** | Se plantea la necesidad de describir la estructura de un grafo entero, como sus dos partes conectadas por una sola arista, en vez de nodos o enlaces individuales. |
| [00:34](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=34s) | **Qué es un kernel y sus propiedades** | Se define el kernel como medida de similitud, la kernel matrix y su condición de ser positive semi-definite, junto con la representación Phi que equivale a un producto punto. |
| [02:40](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=160s) | **Kernels con SVM y graph kernels a estudiar** | Se explica que los kernels permiten usar modelos como kernel SVM y se anuncian el graphlet kernel y el Weisfeiler-Lehman kernel, junto con otros kernels mencionados sin desarrollar. |
| [03:43](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=223s) | **Idea de bag-of-words aplicada a grafos** | Se traslada la representación bag-of-words de texto a grafos, mostrando que usar nodos como palabras no distingue grafos distintos y que el degree kernel mejora esto. |
| [05:51](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=351s) | **Graphlet kernel: definición de graphlets** | Se definen graphlets para kernels como no rooted y no necesariamente conectados, a diferencia de los graphlets de features de nodos, y se muestran ejemplos para k=3 y k=4. |
| [07:23](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=443s) | **Vector de conteo de graphlets con ejemplo** | Se construye el vector de conteo de graphlets de un grafo de ejemplo y se define el kernel como el producto punto entre los vectores de dos grafos. |
| [08:30](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=510s) | **Normalización del vector de graphlets** | Se explica que los conteos crudos dependen del tamaño del grafo, por lo que se normalizan dividiendo por el total de graphlets para capturar frecuencias y densidad. |
| [09:36](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=576s) | **Limitación: costo exponencial del conteo** | Se muestra que contar graphlets de tamaño k cuesta del orden de n^k, que el problema de isomorfismo de subgrafos es NP-hard y que por eso solo se pueden contar graphlets chicos. |
| [11:09](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=669s) | **Weisfeiler-Lehman y el algoritmo de color refinement** | Se presenta el test de isomorfismo Weisfeiler-Lehman como un método eficiente que generaliza el grado a vecindarios multi-hop mediante hashing iterativo de colores. |
| [12:13](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=733s) | **Ejemplo paso a paso de color refinement** | Se recorre un ejemplo con dos grafos casi iguales: se asignan colores iniciales, se agregan colores de vecinos, se aplica la función hash y se recolorean los nodos. |
| [15:20](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=920s) | **Kernel WL: conteo de colores y producto punto** | Tras k iteraciones se cuenta cuántos nodos tiene cada color para formar el vector de features del grafo, y el kernel es el producto punto entre estos vectores, con un valor de ejemplo de 49. |
| [16:55](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=1015s) | **Complejidad lineal del kernel Weisfeiler-Lehman** | Se argumenta que cada iteración es lineal en el número de aristas, que la cantidad de colores está acotada por el número de nodos y que el kernel completo es lineal, por lo que es muy rápido en la práctica. |
| [18:30](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=1110s) | **Comparación: graphlets vs. Weisfeiler-Lehman** | Se contrastan ambos enfoques: el conteo de graphlets es exponencial, mientras que WL es eficiente, se relaciona con las redes neuronales de grafos y suele ser difícil de superar. |
| [19:35](https://www.youtube.com/watch?v=buzsHTa4Hgs&t=1175s) | **Cierre: repaso de features de ML en grafos** | Se resumen los tres enfoques tradicionales: features de nodos (grado, centralidad, clustering, graphlets), features de enlaces por distancia y overlap de vecindarios, y graph kernels. |
