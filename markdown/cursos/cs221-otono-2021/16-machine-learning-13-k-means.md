# Machine Learning 13 - K-means

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 16 de 60 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=5-Fn8R9fH7A)

## Resumen

La clase presenta K-means, un algoritmo de clustering (aprendizaje no supervisado) que agrupa puntos asignándolos a centroides. Explica el objetivo de minimizar la distancia cuadrática, el algoritmo iterativo de dos pasos (asignar y recalcular centroides), sus limitaciones (mínimos locales) y la mejora k-means++, y cierra con los usos del aprendizaje no supervisado.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** clustering, aprendizaje no supervisado, K-means, centroide, función objetivo de K-means, asignación de clusters, optimización alternada, mínimo local, inicialización aleatoria, k-means++, representation learning, Brown clustering

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5-Fn8R9fH7A) | **Introducción al clustering y ejemplo histórico** | Se presenta el clustering como aprendizaje no supervisado con el ejemplo del Brown clustering, que agrupó días, meses y recursos naturales a partir de texto crudo. |
| [02:08](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=128s) | **Aprendizaje supervisado versus no supervisado** | Se contrastan los datos etiquetados costosos de obtener con los datos no etiquetados baratos, y se define la tarea de asignar puntos a clusters. |
| [03:17](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=197s) | **Definición formal de clustering y centroides** | Se formaliza el vector de asignaciones z y la idea de representar cada cluster por un centroide que queda cerca de sus puntos. |
| [05:27](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=327s) | **Función objetivo de K-means** | Se define la pérdida como la suma de distancias cuadráticas entre cada punto y el centroide de su cluster, que debe minimizarse. |
| [07:04](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=424s) | **Intuición en una dimensión con ejemplo numérico** | Con los puntos 0, 2, 10 y 12 se muestra cómo asignar puntos dados los centroides y calcular centroides dadas las asignaciones (la media). |
| [09:15](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=555s) | **Problema de huevo y gallina e inicialización** | Como faltan tanto centroides como asignaciones, se inicializan los centroides al azar y se itera sobre el ejemplo unidimensional hasta converger. |
| [13:00](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=780s) | **Algoritmo de K-means formal** | Se describe el algoritmo que alterna asignar cada punto al centroide más cercano y recalcular cada centroide como el promedio de sus puntos. |
| [15:10](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=910s) | **Demo interactiva y mínimos locales** | Se muestra una demo donde distintas inicializaciones llevan a un clustering óptimo o a uno subóptimo, ilustrando que solo se garantiza un mínimo local. |
| [16:16](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=976s) | **Estrategias para mejorar la inicialización** | Se proponen correr el algoritmo varias veces con distintas inicializaciones y usar k-means++ para separar los centroides iniciales. |
| [17:18](https://www.youtube.com/watch?v=5-Fn8R9fH7A&t=1038s) | **Resumen: objetivo vs. algoritmo y usos del aprendizaje no supervisado** | Se distingue el objetivo de K-means del algoritmo que lo optimiza y se enumeran los usos de exploración de datos y representation learning para supervisado. |
