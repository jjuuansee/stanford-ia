# Weighted Least Squares, Logistic regression, Newton's Method · Lecture 3

**CS229 — Machine Learning (Primavera 2022)** · Clase 3 de 19 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=k_pDh_68K6c)

## Resumen

La clase de Stanford CS229 (lecture 3) interpreta la regresión lineal de forma probabilística, con un modelo generativo gaussiano y estimación por máxima verosimilitud. A partir de ahí introduce la clasificación binaria con regresión logística y compara métodos de optimización: gradient descent estocástico, batch y el método de Newton.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Modelo generativo de regresión lineal, Ruido gaussiano y supuestos de independencia (iid), Verosimilitud y log-verosimilitud, Mínimos cuadrados como máxima verosimilitud, Regresión logística, Función sigmoide y función link, Calibración de probabilidades, Gradiente de la log-verosimilitud logística, Método de Newton, Hessiana, SGD vs batch gradient descent, Mini-batch y paralelismo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k_pDh_68K6c) | **Plan de la clase y logística** | El profesor presenta los temas de la lección (regresión probabilística, clasificación, regresión logística y Newton) y aclara la dinámica de preguntas. |
| [03:43](https://www.youtube.com/watch?v=k_pDh_68K6c&t=223s) | **Regresión lineal como modelo generativo** | Se plantea el problema de regresión con ruido aditivo y se discuten los supuestos del error: media cero, independencia y varianza constante. |
| [15:14](https://www.youtube.com/watch?v=k_pDh_68K6c&t=914s) | **Gaussiana, notación y distribución condicional** | Se justifica por qué aparece la distribución normal para el error, se fija la notación de parámetros frente a condicionamiento y se escribe p(y\|x;θ). |
| [23:44](https://www.youtube.com/watch?v=k_pDh_68K6c&t=1424s) | **Verosimilitud y mínimos cuadrados como MLE** | Se define la verosimilitud de los datos, se pasa a log-verosimilitud y se muestra que maximizarla equivale a minimizar la suma de cuadrados. |
| [37:21](https://www.youtube.com/watch?v=k_pDh_68K6c&t=2241s) | **Clasificación frente a regresión lineal** | Se presenta la clasificación binaria con etiquetas 0 y 1 y se explica por qué ajustar una recta a clases discretas da resultados inestables. |
| [40:01](https://www.youtube.com/watch?v=k_pDh_68K6c&t=2401s) | **Regresión logística y función sigmoide** | Se define la hipótesis logística con la sigmoide como función link, su rol como suavizado y la interpretación de la salida como probabilidad calibrable. |
| [46:51](https://www.youtube.com/watch?v=k_pDh_68K6c&t=2811s) | **Verosimilitud y log-verosimilitud en clasificación binaria** | Se escribe la verosimilitud de las etiquetas binarias con una notación compacta y se obtiene la log-verosimilitud como suma sobre los ejemplos. |
| [50:07](https://www.youtube.com/watch?v=k_pDh_68K6c&t=3007s) | **Gradiente logístico: error de predicción por x** | Se muestra que la derivada de la log-verosimilitud tiene la misma forma que en regresión lineal: error de predicción multiplicado por cada feature. |
| [56:03](https://www.youtube.com/watch?v=k_pDh_68K6c&t=3363s) | **Método de Newton en una dimensión** | Se explica el método de búsqueda de raíces siguiendo la tangente, su convergencia cuadrática y la regla de actualización escalar. |
| [1:00:21](https://www.youtube.com/watch?v=k_pDh_68K6c&t=3621s) | **Newton multidimensional, Hessiana y costo** | Se generaliza la regla a vectores con la inversa de la Hessiana, sin step size, y se señala que su costo cuadrático en d lo vuelve impráctico en modelos grandes. |
| [1:03:37](https://www.youtube.com/watch?v=k_pDh_68K6c&t=3817s) | **Comparación de costos: SGD, batch y Newton** | Se comparan costo por iteración y cantidad de pasos necesarios para llegar a un error dado entre SGD, batch gradient descent y Newton. |
| [1:08:22](https://www.youtube.com/watch?v=k_pDh_68K6c&t=4102s) | **Mini-batch y paralelismo de hardware** | Se explica que el mini-batch mejora poco la estimación del gradiente, pero se usa porque los GPUs procesan varios ejemplos en paralelo al mismo costo. |
| [1:09:26](https://www.youtube.com/watch?v=k_pDh_68K6c&t=4166s) | **Machine learning frente a estadística clásica a gran escala** | Se contrasta la estadística clásica, con pocas dimensiones y precisión fina, con el ML moderno de modelos enormes que se resuelven de forma aproximada. |
| [1:10:27](https://www.youtube.com/watch?v=k_pDh_68K6c&t=4227s) | **Robustez de SGD y estabilidad numérica** | Se discute la hipótesis de que el ruido de SGD ayuda a evitar mínimos locales y se comenta la tendencia a usar menor precisión numérica como FP8. |
| [1:12:32](https://www.youtube.com/watch?v=k_pDh_68K6c&t=4352s) | **Cierre y adelanto de la próxima clase** | Se resume la clase y se anuncia que la próxima sesión verá familias exponenciales, con funciones link más complejas. |
