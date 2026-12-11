# Lecture 14: Bayesian Networks and Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 14 de 20 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=4d9V6Sxa6gU)

## Resumen

Clase de Stanford CS221 sobre cómo aprender los parámetros de una Bayesian network. Tras repasar inferencia y conditional independence, se presenta el caso totalmente observado (count and normalize) como maximum likelihood, con parameter sharing y Laplace smoothing, y luego el caso parcialmente observado con el algoritmo EM.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Bayesian network, local conditional distributions, conditional independence, explaining away, count and normalize, parameter sharing, hidden Markov model, maximum likelihood, Laplace smoothing, pseudocounts, expectation maximization, variables ocultas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4d9V6Sxa6gU) | **Repaso de Bayesian networks e inferencia** | Se recuerda cómo se define la distribución conjunta con variables, DAG y distribuciones condicionales locales, y los tres algoritmos de inferencia vistos (exacta, rejection sampling y Gibbs sampling). |
| [04:51](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=291s) | **Conditional independence y reglas de bloqueo** | Se reformulan las reglas de caminos bloqueados con ejemplos y un juego de agregar nodos, incluyendo explaining away y V-structures. |
| [13:09](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=789s) | **Aprendizaje de parámetros con datos totalmente observados** | Se plantea el problema de aprender las tablas de probabilidad a partir de datos donde todas las variables son observadas. |
| [14:44](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=884s) | **Count and normalize en modelos simples** | Se estiman los parámetros con una, dos y tres variables (ratings, genre, award), contando asignaciones locales y normalizando por cada combinación de padres. |
| [26:26](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=1586s) | **Estructura de V invertida con dos usuarios** | Se aplica count and normalize a un genre que causa los ratings de dos usuarios. |
| [30:15](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=1815s) | **Parameter sharing** | Se explica compartir una misma tabla entre varios nodos, sus efectos en el conteo y el trade-off entre menos parámetros y más flexibilidad. |
| [37:45](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=2265s) | **Hidden Markov model con parámetros compartidos** | Se estiman las distribuciones start, transition y emission de un HMM contando sobre secuencias observadas. |
| [43:30](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=2610s) | **Algoritmo general de estimación** | Se presenta el pseudocódigo general con estructura de red, conteos anidados y normalización para cualquier Bayesian network. |
| [52:27](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=3147s) | **Maximum likelihood como fundamento** | Se muestra que count and normalize es la solución de forma cerrada de maximum likelihood, descomponiéndola en problemas independientes. |
| [59:21](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=3561s) | **Laplace smoothing** | Se agregan pseudocounts a los conteos para evitar probabilidades cero y overfitting con pocos datos. |
| [1:04:47](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=3887s) | **EM: datos parcialmente observados** | Se plantea maximizar la verosimilitud marginalizando la variable oculta y el problema del huevo y la gallina entre parámetros y variables ocultas. |
| [1:09:39](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=4179s) | **Ejemplo del E-step y M-step** | Se recorre una iteración con asignaciones ponderadas, se muestra la convergencia y se discuten óptimos locales y simetrías. |
| [1:18:30](https://www.youtube.com/watch?v=4d9V6Sxa6gU&t=4710s) | **Cierre y adelanto de lógica** | Se resume lo visto sobre aprendizaje de Bayesian networks y se anticipa la próxima clase sobre lógica y razonamiento de orden superior. |
