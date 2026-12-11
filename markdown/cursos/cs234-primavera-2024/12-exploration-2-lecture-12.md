# Exploration 2 · Lecture 12

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 12 de 16 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=gFJNsfg_35E)

## Resumen

Clase 12 de CS234 sobre exploración eficiente en aprendizaje por refuerzo. Repasa el quiz de multi-armed bandits (UCB, regret, PAC) y después presenta los bandits bayesianos, con Beta-Bernoulli, Thompson sampling y el regret bayesiano. Cierra con una comparación de Thompson sampling frente a UCB en contextos con feedback retrasado y con una mención al índice de Gittins.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** multi-armed bandits, UCB (upper confidence bound), regret, PAC (epsilon-optimal), optimistic initialization, bandits bayesianos, priors conjugados (Beta-Bernoulli), Thompson sampling, probability matching, feedback retrasado / batch, regret bayesiano, índice de Gittins

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gFJNsfg_35E) | **Repaso del quiz sobre bandits y UCB** | Se revisan las respuestas del Check Your Understanding sobre regret, intervalos de confianza de UCB, optimismo y el término log f(delta). |
| [14:56](https://www.youtube.com/watch?v=gFJNsfg_35E&t=896s) | **Caso real: testing de COVID en Grecia** | Se presenta el paper de Bastani sobre asignación de tests en fronteras como bandit no estacionario, contextual, batch, con feedback retrasado y restricciones. |
| [23:50](https://www.youtube.com/watch?v=gFJNsfg_35E&t=1430s) | **Optimistic initialization y sus límites** | Se analiza inicializar Q con valores altos como alternativa a UCB, y por qué es difícil elegir el valor y de aplicarlo con function approximation. |
| [27:58](https://www.youtube.com/watch?v=gFJNsfg_35E&t=1678s) | **Regret frente a PAC y epsilon-optimalidad** | Se define PAC como contar decisiones peores que epsilon-óptimas con alta probabilidad, se compara con regret y se muestra un ejemplo con el caso de los dedos. |
| [36:22](https://www.youtube.com/watch?v=gFJNsfg_35E&t=2182s) | **Motivación de los bandits bayesianos** | Se resume qué algoritmos de exploración son PAC y se introduce la idea de usar un modelo estadístico y priors sobre los parámetros de recompensa. |
| [43:11](https://www.youtube.com/watch?v=gFJNsfg_35E&t=2591s) | **Inferencia bayesiana y priors conjugados** | Se repasa la regla de Bayes, la distribución Beta como prior conjugado de Bernoulli y cómo se actualiza con conteos de éxitos y fracasos. |
| [47:21](https://www.youtube.com/watch?v=gFJNsfg_35E&t=2841s) | **Thompson sampling: algoritmo y ejemplo de los dedos** | Se explica el algoritmo de muestrear de la posterior, elegir la acción argmax y actualizar, con un ejemplo numérico de cirugía, vendado y no hacer nada. |
| [1:01:47](https://www.youtube.com/watch?v=gFJNsfg_35E&t=3707s) | **Probability matching y regret bayesiano** | Se muestra que Thompson sampling equivale a probability matching y se define el regret bayesiano como esperanza sobre el prior. |
| [1:05:30](https://www.youtube.com/watch?v=gFJNsfg_35E&t=3930s) | **Thompson sampling con feedback retrasado en noticias** | Se presenta el trabajo de Chapelle y Li sobre recomendación de artículos con feedback retrasado, donde Thompson sampling es más robusto que UCB. |
| [1:08:06](https://www.youtube.com/watch?v=gFJNsfg_35E&t=4086s) | **Quiz: Thompson sampling frente a UCB** | Se discuten las afirmaciones sobre prior engañoso, exploración natural con datos retrasados y la falta de garantías de regret de optimismo en batch. |
| [1:13:28](https://www.youtube.com/watch?v=gFJNsfg_35E&t=4408s) | **Optimalidad, POMDP e índice de Gittins** | Se discute que el óptimo bayesiano se puede plantear como un POMDP, que es intratable, y se introducen las index policies y el índice de Gittins. |
| [1:16:33](https://www.youtube.com/watch?v=gFJNsfg_35E&t=4593s) | **Objetivos de la clase y próxima sesión** | Se listan los objetivos para el examen (regret, PAC, UCB, Thompson sampling en pseudocódigo) y se anuncia que el próximo tema son los procesos de decisión secuenciales. |
