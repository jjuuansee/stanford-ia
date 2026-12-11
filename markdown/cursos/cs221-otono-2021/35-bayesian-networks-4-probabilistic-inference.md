# Bayesian Networks 4 - Probabilistic Inference

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 35 de 60 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=-dGOWB9Zh8s)

## Resumen

El video explica cómo hacer inferencia probabilística en redes bayesianas, mostrando que se pueden convertir en redes de Markov (Markov networks) para responder consultas condicionadas por evidencia. Además, presenta simplificaciones como eliminar hojas no observadas y componentes desconectados antes de ejecutar algoritmos como Gibbs sampling.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** red bayesiana, grafo acíclico dirigido, distribución conjunta, distribuciones condicionales locales, variables de consulta, evidencia, factor graph, Markov network, constante de normalización Z, Gibbs sampling, marginalización, hojas no observadas, componentes desconectados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=5s) | **Redes bayesianas: variables, grafo y dependencias** | Se presenta una red bayesiana con variables como cold, allergies, cough e itchy eyes, definida por un grafo dirigido acíclico que captura dependencias cualitativas. |
| [00:37](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=37s) | **Factorización de la distribución conjunta** | Se explica que la red especifica distribuciones condicionales locales y que su producto da la distribución conjunta, interpretable como una base de datos probabilística. |
| [01:39](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=99s) | **Consultas de inferencia: query y evidencia** | Se define qué variables son de evidencia y cuáles son de consulta, y se plantea calcular la probabilidad de la consulta condicionada a la evidencia. |
| [02:12](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=132s) | **Conversión de red bayesiana a Markov network** | Los factores locales se interpretan como factores de un factor graph, y se muestra que la constante de normalización es 1, por lo que la red bayesiana es una Markov network. |
| [04:54](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=294s) | **Condicionamiento sobre evidencia en el factor graph** | Se sustituyen los valores de la evidencia en los factores, se elimina de las variables y se normaliza con Z igual a la probabilidad de la evidencia. |
| [06:58](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=418s) | **Ejemplo de diagnóstico médico con Gibbs sampling** | Se ejecuta Gibbs sampling sobre la red reducida para estimar la probabilidad marginal de C dada la evidencia H e I, con conteos que convergen a alrededor de 0.13. |
| [08:32](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=512s) | **Eliminación de hojas no observadas por marginalización** | Se demuestra algebraicamente que marginalizar una hoja no observada equivale a eliminarla del grafo, porque su distribución condicional suma 1. |
| [11:52](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=712s) | **Eliminación de componentes desconectados** | Se muestra que, si una parte del grafo no está conectada a la consulta, su factor es una constante igual a 1 y puede descartarse antes de la inferencia. |
| [14:31](https://www.youtube.com/watch?v=-dGOWB9Zh8s&t=871s) | **Resumen del procedimiento de inferencia** | Se resumen los pasos: condicionar en la evidencia, descartar hojas y componentes desconectados como optimizaciones, armar la Markov network y aplicar un algoritmo de inferencia como Gibbs sampling. |
