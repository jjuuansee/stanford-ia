# Artificial Intelligence & Machine Learning 6 - Non Linear Features

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 9 de 60 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=eIxbNkB4byY)

## Resumen

La clase muestra cómo obtener predictores no lineales usando la misma maquinaria de predictores lineales, cambiando el feature vector phi(x). Se ven ejemplos de regresión con features cuadráticas, constantes por tramos y periódicas, y después clasificación con fronteras de decisión circulares. Cierra con la idea de que 'lineal' es ambiguo: el predictor es lineal en w aunque no lo sea en x.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** predictor lineal, clase de hipótesis, feature map phi(x), features cuadráticas, predictor constante por tramos, funciones indicadoras, maldición de la dimensionalidad, features periódicas, frontera de decisión, espacio de features, linealidad en w vs. en x

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eIxbNkB4byY) | **Clase de hipótesis de los predictores lineales** | Se repasa la regresión lineal con hipótesis f(x) = w · phi(x) y se plantea que una recta no alcanza para datos curvos. |
| [01:39](https://www.youtube.com/watch?v=eIxbNkB4byY&t=99s) | **Features cuadráticas para obtener curvas** | Agregando x² a phi(x) se obtienen predictores cuadráticos, y se advierte que en d dimensiones hacen falta d² features. |
| [03:50](https://www.youtube.com/watch?v=eIxbNkB4byY&t=230s) | **Predictores constantes por tramos con indicadoras** | Se parte el espacio de entrada en regiones con features indicadoras y se muestra que en d dimensiones el número de features crece exponencialmente. |
| [06:27](https://www.youtube.com/watch?v=eIxbNkB4byY&t=387s) | **Features periódicas y diseño libre de features** | Se suma un término coseno para modelar patrones periódicos como ventas o tráfico, mostrando que se pueden diseñar features arbitrarias. |
| [07:31](https://www.youtube.com/watch?v=eIxbNkB4byY&t=451s) | **Linealidad en w frente a linealidad en x** | El score es lineal en w, por eso el aprendizaje sigue siendo fácil, aunque la función sea no lineal en x. |
| [09:11](https://www.youtube.com/watch?v=eIxbNkB4byY&t=551s) | **No linealidad en clasificación por frontera de decisión** | En clasificación la no linealidad se define por la forma de la frontera de decisión, y se retoma el caso lineal en dos dimensiones. |
| [10:15](https://www.youtube.com/watch?v=eIxbNkB4byY&t=615s) | **Clasificador cuadrático con frontera circular** | Agregando x1² + x2² y eligiendo pesos adecuados, se obtiene una frontera circular que separa los puntos positivos de los negativos. |
| [11:54](https://www.youtube.com/watch?v=eIxbNkB4byY&t=714s) | **Separación lineal en el espacio de features** | Con una animación se muestra que puntos no separables en 2D se vuelven separables por un plano en 3D, lo que induce un círculo en el espacio original. |
| [13:31](https://www.youtube.com/watch?v=eIxbNkB4byY&t=811s) | **Resumen de linealidad y tipos de features** | Se resume que en regresión la no linealidad está en el predictor y en clasificación en la frontera, y se recuerdan los tipos de features vistos. |
