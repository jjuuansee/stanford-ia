# Lecture 9: Stochastic Dyn. Program

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 9 de 19 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=C9mLpI8Td9g)

## Resumen

Clase de Stanford AA203 sobre dynamic programming estocástico en Markov decision processes (MDPs) con perturbaciones aleatorias. Se extiende la ecuación de Bellman al caso estocástico, se resuelven un ejemplo de inventory control y LQR estocástico, y se introduce el setting de horizonte infinito con discount factor, value function y Q function como puente hacia reinforcement learning.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Markov decision process, disturbance estocástico, principio de optimalidad, ecuación de Bellman estocástica, risk-neutral, inventory control, LQR estocástico, horizonte infinito, discount factor, value function, Q function, transition kernel

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=C9mLpI8Td9g) | **Formulación del MDP con disturbances** | Se agrega al modelo discreto un disturbance wk aleatorio que depende solo del estado y control actuales, y el costo pasa a ser una esperanza. |
| [07:30](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=450s) | **Preguntas sobre la propiedad Markov** | Se aclara cómo el estado media la dependencia con la historia de disturbances y por qué se toma la expectativa del costo. |
| [13:00](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=780s) | **Supuestos clave y formulación risk-neutral** | Se resumen los supuestos del modelo (Markoviano, closed-loop, costo aditivo, risk-neutral), alternativas risk-sensitive y minimax, y diferencias de notación entre comunidades. |
| [17:15](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=1035s) | **Principio de optimalidad y DP estocástico** | Se enuncia el principio de optimalidad y el algoritmo de dynamic programming hacia atrás con la expectativa sobre un solo wk por etapa. |
| [23:32](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=1412s) | **Ejemplo: control de inventario** | Se plantea el problema de un warehouse con estado de stock, compras como control, demanda aleatoria y costo cuadrático. |
| [29:00](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=1740s) | **Discusión del modelo de inventario** | Se responden dudas sobre la incertidumbre de la demanda, la restricción de capacidad y el orden de eventos. |
| [33:00](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=1980s) | **Recursión de Bellman a mano** | Se resuelve la recursión desde J3 hacia atrás, calculando J2 para x2=0 y la política óptima de compra. |
| [43:10](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=2590s) | **Resultados y costo computacional** | Se comentan los valores óptimos y la política resultante, y cómo DP escala con el número de estados y requiere discretizar espacios continuos. |
| [46:00](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=2760s) | **LQR estocástico con ruido gaussiano** | Se muestra que con ruido gaussiano de media cero la política lineal es la misma que en LQR determinista y solo se suma una constante al costo (término de traza). |
| [54:30](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=3270s) | **MDPs de horizonte infinito y discount factor** | Se introducen el setting estacionario, las rewards, el discount factor gamma y las políticas estacionarias. |
| [1:01:36](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=3696s) | **Bellman de horizonte infinito y value function** | Se presenta la ecuación de punto fijo para V star, la ecuación para una política dada y la notación del transition kernel T. |
| [1:09:57](https://www.youtube.com/watch?v=C9mLpI8Td9g&t=4197s) | **Q function y adelanto de la próxima clase** | Se define la Q function y su ecuación de Bellman, y se explica por qué facilita obtener acciones óptimas cuando el transition kernel es desconocido, adelantando value iteration y policy iteration. |
