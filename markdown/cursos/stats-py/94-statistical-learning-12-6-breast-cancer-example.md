# Statistical Learning: 12.6 Breast Cancer Example

**STATS-PY — Statistical Learning with Python** · Clase 94 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=InBhMLEx6sU)

## Resumen

Un ejemplo real de clustering jerárquico aplicado a datos de expresión génica de 88 pacientes con cáncer de mama (unos 8.000 genes). Muestra cómo los heatmaps y el clustering permiten encontrar subtipos de la enfermedad con distinto pronóstico de supervivencia. Cierra con un repaso del aprendizaje no supervisado: PCA y clustering, sus usos y sus limitaciones frente al aprendizaje supervisado.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Clustering jerárquico, Heatmap, Expresión génica, Genes intrínsecos, Distancia por correlación, Average linkage, Curvas de Kaplan-Meier, Subtipos de cáncer de mama, PCA (análisis de componentes principales), Aprendizaje no supervisado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=InBhMLEx6sU) | **Contexto del estudio de cáncer de mama** | Se presenta el estudio de Therese Sorlie con mediciones de expresión génica de 88 pacientes y unos 8.000 genes. |
| [01:07](https://www.youtube.com/watch?v=InBhMLEx6sU&t=67s) | **Elección de métrica y clustering de pacientes** | Se explica el uso de average linkage con distancia por correlación, porque importa la forma de la expresión relativa más que su nivel absoluto. |
| [01:38](https://www.youtube.com/watch?v=InBhMLEx6sU&t=98s) | **Selección de genes intrínsecos** | Como el clustering con todos los genes no era informativo, se eligen los 500 genes con menor variación dentro de cada mujer respecto de la variación entre mujeres. |
| [03:11](https://www.youtube.com/watch?v=InBhMLEx6sU&t=191s) | **Lectura del heatmap con clustering en ambas direcciones** | Se describe cómo leer el heatmap, con filas como genes y columnas como pacientes, y por qué el orden de las hojas del árbol revela patrones. |
| [05:15](https://www.youtube.com/watch?v=InBhMLEx6sU&t=315s) | **Valor del heatmap como herramienta de visualización** | Se destaca el heatmap como display pionero de la genómica, útil para ver patrones generales en datos de alta dimensión. |
| [05:47](https://www.youtube.com/watch?v=InBhMLEx6sU&t=347s) | **Clusters y nombres biológicos de los subtipos** | Se muestran ocho clusters con nombres como basal, ERBB2, luminal A y luminal B, elegidos según los genes que expresan. |
| [07:23](https://www.youtube.com/watch?v=InBhMLEx6sU&t=443s) | **Supervivencia por subtipo con Kaplan-Meier** | Las curvas de Kaplan-Meier muestran que los grupos basal y ERBB2 tienen peor supervivencia que luminal A, lo que motiva encontrar los genes responsables. |
| [08:26](https://www.youtube.com/watch?v=InBhMLEx6sU&t=506s) | **Cierre: aprendizaje no supervisado y sus límites** | Se resume que PCA y clustering sirven para explorar estructura sin etiquetas, que es más difícil que lo supervisado porque no hay gold standard, y se mencionan otras técnicas. |
