# Lecture 10: GMM (EM), PCA

**CS229 — Machine Learning (Primavera 2026)** · Clase 10 de 17 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=sUS-eTa0l6s)

## Resumen

Clase 10 de CS229 que cierra el bloque de unsupervised learning. Primero se deriva formalmente el algoritmo EM para Gaussian mixture models (ELBO, Jensen, E-step y M-step) y después se presenta PCA como workhorse de reducción de dimensionalidad, con su vínculo con la descomposición en autovalores de la matriz de covarianza.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** GMM, algoritmo EM, soft assignment, variables latentes, desigualdad de Jensen, ELBO, E-step y M-step, multiplicadores de Lagrange, PCA, centrado y reescalado de datos, descomposición en autovalores, varianza explicada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sUS-eTa0l6s) | **Introducción y repaso de GMM** | Se presenta el plan de la clase y se repasa el GMM con soft assignment frente a k-means, con sus parámetros mu, sigma y phi. |
| [04:16](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=256s) | **Repaso de Jensen y la idea de EM** | Se recuerda la desigualdad de Jensen para funciones cóncavas y se dibuja la intuición de EM como surrogates que suben por la likelihood. |
| [12:41](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=761s) | **Construcción del lower bound con Q(z)** | Se introduce Q(z) como distribución, se aplica Jensen para obtener el lower bound por punto y se discute por qué este enfoque frente a gradient descent. |
| [20:31](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=1231s) | **Tightness y el ELBO** | Se elige Q(z) como la posterior P(z\|x; theta) para que el bound sea tight, mostrando el evidence lower bound y el rol de las variables latentes. |
| [30:30](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=1830s) | **E-step, M-step y convergencia de EM** | Se resume el algoritmo, su monotonicidad, que converge a un óptimo local y la analogía con k-means. |
| [33:05](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=1985s) | **E-step para GMM con regla de Bayes** | Se calculan los soft assignments con la regla de Bayes usando densidades gaussianas ponderadas por las proporciones phi. |
| [40:28](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=2428s) | **M-step: derivadas y Lagrange multipliers** | Se derivan las actualizaciones de mu, sigma y phi, usando multiplicadores de Lagrange para la restricción de phi y recuperando el algoritmo ad hoc. |
| [48:08](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=2888s) | **Cierre de EM y motivación de PCA** | Se resume el panorama de EM y se presenta PCA como técnica de reducción de dimensionalidad ampliamente usada. |
| [49:42](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=2982s) | **Ejemplo de autos y preprocesamiento** | Con datos de millas por galón en ciudad y autopista se explican la dirección de máxima varianza, el centrado de los datos y el reescalado. |
| [56:33](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=3393s) | **Proyección sobre una recta y residuales** | Se calcula el punto más cercano a una recta o subespacio, y se muestra que maximizar la varianza proyectada equivale a minimizar los residuales. |
| [1:03:27](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=3807s) | **Autovalores y principal component** | Se repasa la descomposición en autovalores de matrices simétricas y se muestra que el principal component es el autovector principal de la covarianza. |
| [1:11:15](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=4275s) | **Eigengap, estabilidad y caveats de PCA** | Se discute qué pasa cuando los autovalores son cercanos o iguales, la inestabilidad de las direcciones y la advertencia sobre usar PCA para reducir dimensiones. |
| [1:15:23](https://www.youtube.com/watch?v=sUS-eTa0l6s&t=4523s) | **Varianza explicada y por qué reducir dimensiones** | Se mide la varianza capturada con la traza, se justifica la reducción de dimensionalidad y se cierra la clase con un resumen de EM y PCA. |
