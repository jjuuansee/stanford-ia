# Bayesian Networks 3 - Maximum Likelihood

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 15 de 19 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=Fa-rr6AXMwg)

## Resumen

La clase cierra el tema de redes bayesianas aprendiendo sus parámetros a partir de datos, primero con datos completos y luego con variables ocultas. Explica count and normalize como estimación por máxima verosimilitud, Laplace smoothing contra el overfitting, parameter sharing y el algoritmo Expectation-Maximization, y lo aplica al descifrado de un cifrado por sustitución. También incluye anuncios sobre entregas y el examen.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Aprendizaje de parámetros en redes bayesianas, Count and normalize, Máxima verosimilitud, Máxima verosimilitud marginal, Parameter sharing, Laplace smoothing, Overfitting, Expectation-Maximization (EM), E-step y M-step, Naive Bayes, Hidden Markov Model (HMM), Descifrado de cifrados por sustitución

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=5s) | **Anuncios: entregas, examen y repasos** | Se recuerdan las fechas de car, progress y el examen, que cubre el material hasta la clase de hoy, junto con las sesiones de repaso. |
| [01:41](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=101s) | **Repaso de inferencia probabilística en redes bayesianas** | Se recuerda la idea de redes bayesianas como distribución conjunta y se repasan forward-backward, particle filtering y Gibbs sampling como algoritmos de inferencia. |
| [04:20](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=260s) | **Aprendizaje de parámetros a partir de datos** | Se plantea que los parámetros, es decir las distribuciones locales, son desconocidos y deben estimarse de datos, y se compara el costo computacional de inferir frente a aprender. |
| [06:56](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=416s) | **Ejemplo con una variable: count and normalize** | Con una red de una sola variable de rating, se estima la distribución contando las ocurrencias de cada valor y normalizando. |
| [09:02](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=542s) | **Dos variables: género y rating** | Se extiende el ejemplo a dos variables estimando P(G) y P(R\|G) por separado, con contadores condicionados al género. |
| [12:11](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=731s) | **Estructura en V y ejemplo con premio** | Se agrega una variable de premio con una estructura en V entre género, premio y rating, y se estima la tabla condicionada a ambos padres. |
| [14:46](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=886s) | **Dos revisores y distribuciones separadas** | Se invierte la estructura con dos ratings que dependen del género y se explica la notación con distribuciones locales distintas para cada variable. |
| [17:23](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=1043s) | **Parameter sharing entre variables** | Se usa una única distribución P(R\|G) para muchos revisores, lo que introduce la idea de compartir parámetros entre variables. |
| [21:39](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=1299s) | **Naive Bayes y HMM con parámetros compartidos** | Se modelan Naive Bayes y HMM como redes bayesianas donde cada variable usa una tabla compartida (start, transition, emission), y se cuentan los parámetros. |
| [29:16](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=1756s) | **Notación general y resumen del aprendizaje** | Se resume el problema con notación general: el tipo de distribución d_i para cada variable, la conjunta como producto y el algoritmo de conteo y normalización. |
| [35:37](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=2137s) | **Máxima verosimilitud como base de count and normalize** | Se justifica count and normalize como solución en forma cerrada de la máxima verosimilitud, descomponiendo el problema en maximizaciones independientes. |
| [40:57](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=2457s) | **Laplace smoothing y overfitting** | Con ejemplos de monedas se muestra que la máxima verosimilitud sobreajusta con pocos datos y se introduce Laplace smoothing con el parámetro lambda como pseudocuentas. |
| [49:11](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=2951s) | **Aprendizaje con variables ocultas** | Cuando no se observa alguna variable, se plantea la máxima verosimilitud marginal, que suma sobre todos los valores posibles de las ocultas. |
| [53:26](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=3206s) | **Expectation-Maximization: E-step y M-step** | Se presenta EM como alternancia entre estimar las ocultas con inferencia probabilística y recalcular parámetros con conteos ponderados, con la analogía a k-means. |
| [56:11](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=3371s) | **Ejemplo de EM con género oculto** | Se hace a mano una iteración de EM con dos observaciones de ratings y género oculto, calculando pesos para cada posible género y actualizando los parámetros. |
| [1:07:08](https://www.youtube.com/watch?v=Fa-rr6AXMwg&t=4028s) | **Descifrado de sustituciones con EM y HMM** | Se modela un cifrado por sustitución como HMM, con texto plano oculto, transiciones tomadas de un modelo de lenguaje en inglés y emisiones aprendidas con EM, y se muestra el resultado de las iteraciones. |
