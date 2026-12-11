# Lecture 9: K-Means and GMM (non-EM)

**CS229 — Machine Learning (Primavera 2026)** · Clase 9 de 17 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=bSmIGBCoffA)

## Resumen

Clase de CS229 sobre aprendizaje no supervisado: arranca con k-means (asignación de clusters y actualización de centros), sus limitaciones (mínimos locales, inicialización, elección de k) y sigue con los Gaussian Mixture Models como versión probabilística con asignaciones suaves. Presenta el algoritmo EM (E-step y M-step), repasa convexidad y la desigualdad de Jensen, y deja planteada la idea de EM como maximización iterativa de una cota inferior de la likelihood.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** aprendizaje no supervisado, k-means, cluster centers, mínimos locales, k-means++, elección de k, Gaussian Mixture Model, variable latente, soft assignment, algoritmo EM, E-step y M-step, desigualdad de Jensen, convexidad, lower bound de la likelihood

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bSmIGBCoffA) | **Introducción al aprendizaje no supervisado** | Se presenta el foco de la semana, k-means y GMM como algoritmos no supervisados canónicos, y por qué sin labels el problema es más difícil y exige supuestos más fuertes. |
| [06:22](https://www.youtube.com/watch?v=bSmIGBCoffA&t=382s) | **Algoritmo k-means paso a paso** | Se define el problema con k clusters, la inicialización aleatoria de centros y el ciclo de asignar cada punto al centro más cercano y recalcular las medias hasta que las asignaciones no cambien. |
| [14:22](https://www.youtube.com/watch?v=bSmIGBCoffA&t=862s) | **Convergencia, mínimos locales e inicialización** | Se discute si k-means termina, por qué es NP-hard hallar el óptimo global, el rol de los mínimos locales y cómo k-means++ mejora la inicialización. |
| [21:39](https://www.youtube.com/watch?v=bSmIGBCoffA&t=1299s) | **Estructura de los datos y elección de k** | Se explica que k-means solo tiene sentido si hay estructura real en los datos, que elegir k es una decisión de modelado y que el costo no sirve para compararlo entre distintos k. |
| [29:29](https://www.youtube.com/watch?v=bSmIGBCoffA&t=1769s) | **Motivación de GMM: fuentes de luz** | Se introduce el ejemplo de fotones de quasars y estrellas para motivar asignaciones probabilísticas a fuentes con distintas formas gaussianas y cantidades de puntos desconocidas. |
| [36:12](https://www.youtube.com/watch?v=bSmIGBCoffA&t=2172s) | **Modelo generativo de la mezcla de Gaussianas** | Se plantea el modelo en 1D donde se sortea una fuente con probabilidad phi y luego se muestrea de su Gaussiana, con la variable latente z no observada y la analogía con GDA sin labels. |
| [46:06](https://www.youtube.com/watch?v=bSmIGBCoffA&t=2766s) | **Rol de phi y preguntas sobre el modelo** | Se aclara con ejemplos y preguntas cómo phi actúa como proporción de cada fuente (vía Bayes' rule) y cómo se factoriza la probabilidad conjunta de x y z. |
| [50:15](https://www.youtube.com/watch?v=bSmIGBCoffA&t=3015s) | **EM para GMM: E-step y M-step** | El E-step calcula con Bayes' rule la probabilidad w_ij de que cada punto venga de cada fuente, y el M-step actualiza phi, medias y varianzas con promedios ponderados, igual que k-means si los pesos fueran 0 o 1. |
| [59:16](https://www.youtube.com/watch?v=bSmIGBCoffA&t=3556s) | **Convexidad y desigualdad de Jensen** | Se repasan conjuntos y funciones convexas, la caracterización por segunda derivada y la desigualdad de Jensen, con su versión invertida para funciones cóncavas como el log. |
| [1:09:41](https://www.youtube.com/watch?v=bSmIGBCoffA&t=4181s) | **EM como maximización de likelihood** | Se plantea la likelihood con variables latentes y se dibuja EM como la construcción iterativa de una cota inferior que toca la likelihood en theta_t y se maximiza para obtener theta_t+1, sin garantía de óptimo global. |
