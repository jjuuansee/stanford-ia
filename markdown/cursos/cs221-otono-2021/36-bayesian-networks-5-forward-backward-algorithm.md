# Bayesian Networks 5 - Forward-backward Algorithm

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 36 de 60 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=N-ZPbpJOQs0)

## Resumen

El video presenta el algoritmo forward-backward para hacer inferencia exacta y eficiente en Hidden Markov Models, usando como ejemplo el seguimiento de la posición de un objeto a partir de lecturas ruidosas. Explica la representación en lattice, los mensajes forward y backward con programación dinámica, y cómo calcular consultas de smoothing para todos los instantes con un costo similar al de una sola. Cierra con una demo usando sumVariableElimination.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Hidden Markov Model (HMM), Distribución de transición, Distribución de emisión, Filtering, Smoothing, Lattice (grafo acíclico de asignaciones), Mensaje forward, Mensaje backward, Programación dinámica, Normalización de pesos, Forward-backward algorithm, Variable elimination

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=N-ZPbpJOQs0) | **Introducción a HMMs y el ejemplo de tracking** | Se presenta el algoritmo forward-backward como método de inferencia exacta en HMMs, retomando el ejemplo de seguimiento de un objeto con observaciones ruidosas. |
| [00:37](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=37s) | **Modelo generativo: inicio, transición y emisión** | Se define cómo se generan las posiciones ocultas y las lecturas, y cómo la distribución conjunta se obtiene multiplicando las distribuciones condicionales. |
| [02:52](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=172s) | **Filtering, smoothing y marginalización** | Se distinguen las consultas de filtering y smoothing, y se muestra que filtering es un caso particular de smoothing al marginalizar las variables no observadas. |
| [04:33](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=273s) | **Representación de asignaciones como lattice** | Cada camino del lattice corresponde a una asignación de todas las variables, y los pesos de las aristas son probabilidades de transición y emisión. |
| [07:49](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=469s) | **Smoothing como fracción ponderada de caminos** | La probabilidad condicional de un estado en un instante es la suma de pesos de los caminos que pasan por ese nodo dividida por la suma de todos los caminos. |
| [08:51](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=531s) | **Mensajes forward y backward por recurrencia** | Se definen F y B como sumas de pesos de caminos desde el inicio y hacia el final, y se calculan recursivamente con programación dinámica. |
| [11:03](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=663s) | **Combinación F·B, normalización y costo total** | Se multiplican los mensajes forward y backward, se normaliza para obtener la probabilidad a posteriori y se analiza el tiempo de ejecución que comparte cómputo entre todos los instantes. |
| [14:09](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=849s) | **Demo con sumVariableElimination en el HMM** | Se muestra cómo sumVariableElimination calcula la probabilidad de H2 combinando factores de mensajes forward y backward en el ejemplo de tracking. |
| [15:46](https://www.youtube.com/watch?v=N-ZPbpJOQs0&t=946s) | **Resumen del algoritmo forward-backward** | Se repasan la idea del lattice, los mensajes forward y backward, y cómo obtener todas las consultas de smoothing en el mismo tiempo que una sola. |
