# Artificial Intelligence & Machine learning 3 - Linear Classification

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 6 de 60 · 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=WcaMiqJR09s)

## Resumen

La clase introduce la clasificación lineal con un ejemplo de juguete en 2D: un clasificador con decision boundary definido por un vector de pesos y la función signo. Después compara el zero-one loss con surrogate losses como el hinge loss y el logistic loss, muestra por qué gradient descent no sirve directamente con el zero-one loss y cierra con una implementación en Python y un resumen comparando regresión y clasificación.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** clasificador lineal, decision boundary, producto punto y función signo, clase de hipótesis, zero-one loss, score y margin, hinge loss, logistic loss, surrogate loss, gradiente nulo del zero-one loss, gradient descent, regresión vs clasificación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WcaMiqJR09s) | **Datos de entrenamiento y decision boundary** | Se presenta el problema con tres ejemplos etiquetados en 2D y se muestra cómo un clasificador divide el espacio con una frontera de decisión. |
| [01:42](https://www.youtube.com/watch?v=WcaMiqJR09s&t=102s) | **Las tres decisiones de diseño** | Se plantean las preguntas de clase de hipótesis, función de pérdida y algoritmo de optimización para construir un aprendizaje supervisado. |
| [02:45](https://www.youtube.com/watch?v=WcaMiqJR09s&t=165s) | **Clasificador lineal, producto punto y clase de hipótesis** | Se define f(x) como el signo del producto punto entre pesos y features, se interpreta geométricamente con ángulos agudos y obtusos y se define la clase de hipótesis. |
| [07:33](https://www.youtube.com/watch?v=WcaMiqJR09s&t=453s) | **Cálculo del zero-one loss** | Se evalúa un clasificador sobre los datos de entrenamiento contando los errores de clasificación con la función indicadora. |
| [10:13](https://www.youtube.com/watch?v=WcaMiqJR09s&t=613s) | **Score y margin** | Se definen el score como el valor real dentro del signo y el margin como score por la etiqueta correcta, y se reescribe el zero-one loss en términos del margin. |
| [12:48](https://www.youtube.com/watch?v=WcaMiqJR09s&t=768s) | **Por qué gradient descent no funciona con zero-one loss** | Se muestra que el gradiente del zero-one loss es cero casi en todas partes, así que el descenso por gradiente no avanza. |
| [14:20](https://www.youtube.com/watch?v=WcaMiqJR09s&t=860s) | **Hinge loss, logistic loss y surrogate losses** | Se introduce el hinge loss como cota superior del zero-one loss, con su margen de seguridad, y se compara con el logistic loss, que es suave y diferenciable. |
| [17:32](https://www.youtube.com/watch?v=WcaMiqJR09s&t=1052s) | **Gradiente del hinge loss** | Se deriva el gradiente del hinge loss por casos: cero si el margin es mayor a 1 y -phi(x)y en caso contrario. |
| [19:34](https://www.youtube.com/watch?v=WcaMiqJR09s&t=1174s) | **Ejemplo numérico de hinge loss y gradiente** | Se calculan a mano la pérdida y el gradiente para los tres puntos de entrenamiento con un vector de pesos dado. |
| [22:49](https://www.youtube.com/watch?v=WcaMiqJR09s&t=1369s) | **Implementación en Python con gradient descent** | Se reutiliza el código de regresión lineal cambiando los datos, el featurizer y la función de pérdida, y se observa la convergencia a pérdida cero. |
| [26:05](https://www.youtube.com/watch?v=WcaMiqJR09s&t=1565s) | **Resumen: regresión frente a clasificación** | Se comparan score, residual, margin, funciones de pérdida y el uso común de gradient descent en ambos casos. |
