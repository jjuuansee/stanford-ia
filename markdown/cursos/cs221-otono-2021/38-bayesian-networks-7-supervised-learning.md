# Bayesian Networks 7 - Supervised Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 38 de 60 · 31 min · [Ver en YouTube](https://www.youtube.com/watch?v=_rbDjsJTgm8)

## Resumen

La clase trata el aprendizaje de los parámetros de una red bayesiana en el caso totalmente supervisado, donde cada ejemplo asigna valores a todas las variables. Muestra que estimar las distribuciones condicionales locales por conteo y normalización es sencillo, explica el concepto de parameter sharing y lo justifica con el principio de máxima verosimilitud.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Redes bayesianas, Distribuciones condicionales locales, Parámetros de una red bayesiana, Aprendizaje totalmente supervisado, Estimación por conteo y normalización, Parameter sharing, Estructura V y explaining away, Naive Bayes, HMM, Máxima verosimilitud, Multiplicadores de Lagrange

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_rbDjsJTgm8) | **Repaso de redes bayesianas e inferencia** | Se recuerdan el DAG, las distribuciones locales, la distribución conjunta y los algoritmos de inferencia vistos antes. |
| [02:10](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=130s) | **Qué son los parámetros y datos de entrenamiento completos** | Se define el problema de aprender los parámetros a partir de ejemplos donde todas las variables están observadas. |
| [03:42](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=222s) | **Estimar el rating de películas con una sola variable** | Con una red de una variable, la probabilidad de cada rating se estima contando sus apariciones y normalizando. |
| [05:45](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=345s) | **Red de dos variables: género y rating** | Se estiman por separado P(género) y P(rating \| género), contando solo el subconjunto de ejemplos relevante para cada distribución. |
| [08:20](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=500s) | **Estructura V con género, premio y rating** | Se muestra que la estructura V, clave para la inferencia, no cambia el aprendizaje: se cuenta y normaliza por configuración de padres. |
| [11:35](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=695s) | **Estructura invertida: género genera dos ratings** | Un género produce los ratings de dos usuarios (Jim y Martha) y la estimación se hace con conteos condicionados al género. |
| [13:09](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=789s) | **Compartir una distribución entre varios usuarios** | Se usa una única distribución P(r \| g) para todos los usuarios, agregando los conteos de todos los nodos que la comparten. |
| [15:20](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=920s) | **Parameter sharing: lectura, escritura y trade-offs** | Se explica que la inferencia lee los parámetros y el aprendizaje escribe en ellos, y se discute el compromiso entre más datos por parámetro y menor expresividad. |
| [17:56](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1076s) | **Naive Bayes y cantidad de parámetros** | En naive Bayes los parámetros no crecen con la longitud de la reseña, porque cada palabra comparte la misma distribución condicionada al género. |
| [20:07](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1207s) | **HMM y parámetros independientes del tiempo** | En un HMM las distribuciones de inicio, transición y emisión se comparten en todos los pasos, así que la cantidad de parámetros no depende de n. |
| [21:10](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1270s) | **Formalización general de parámetros compartidos** | Se escribe la distribución conjunta con una distribución d_i asociada a cada variable, donde varias variables pueden usar el mismo d. |
| [23:16](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1396s) | **Algoritmo general de conteo y normalización** | Se describe el algoritmo para redes generales: recorrer los ejemplos, incrementar contadores por configuración de padres y normalizar. |
| [24:18](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1458s) | **Principio de máxima verosimilitud** | Se presenta la verosimilitud de los datos bajo los parámetros y el objetivo de maximizarla, comparado con minimizar una función de pérdida. |
| [26:56](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1616s) | **Descomposición de la verosimilitud en subproblemas** | Se expande la verosimilitud de un ejemplo pequeño y se muestra cómo separarla en un problema independiente por distribución y configuración de padres. |
| [29:35](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1775s) | **Solución cerrada con multiplicadores de Lagrange** | Se indica cómo resolver cada subproblema con Lagrange para la restricción de suma 1, lo que da la estimación de máxima verosimilitud como conteo normalizado. |
| [30:41](https://www.youtube.com/watch?v=_rbDjsJTgm8&t=1841s) | **Resumen: parameter sharing y máxima verosimilitud** | Se resume que el aprendizaje escribe en los parámetros, que el conteo y normalización equivale a máxima verosimilitud, y que esa simplicidad hace útiles a las redes bayesianas y a Naive Bayes. |
