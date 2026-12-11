# Lecture 2: Optimization Theory

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 2 de 19 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=FbkNYklySak)

## Resumen

Clase de Stanford AA203 sobre teoría de optimización clásica como base para el control óptimo. Se derivan las condiciones necesarias y suficientes de optimalidad sin restricciones, se presentan los métodos de gradiente y la elección de dirección y step size, y se introducen los problemas con restricciones de igualdad y el teorema de los multiplicadores de Lagrange con intuición geométrica.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** necessary optimality conditions, gradiente igual a cero, Hessian positive semi-definite, funciones convexas, gradient methods, descent direction, step size, diminishing stepsize, Lagrange multipliers, Lagrangian, feasible variations, equality constraints

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FbkNYklySak) | **Introducción y objetivos de la clase** | Se presenta el plan: condiciones necesarias de optimalidad, métodos computacionales y problemas con restricciones, recordando que la optimización clásica alimenta el control óptimo. |
| [01:06](https://www.youtube.com/watch?v=FbkNYklySak&t=66s) | **Condición necesaria de primer orden** | Con una aproximación de Taylor de primer orden se prueba que en un mínimo local el gradiente debe ser cero, aunque no es condición suficiente. |
| [11:28](https://www.youtube.com/watch?v=FbkNYklySak&t=688s) | **Segundo orden y teorema NOC** | Con la aproximación de segundo orden se exige Hessian positive semi-definite, se enuncia el teorema NOC y se aclara por qué requiere un conjunto abierto. |
| [16:45](https://www.youtube.com/watch?v=FbkNYklySak&t=1005s) | **Condición suficiente y funciones convexas** | Un Hessian positive definite da optimalidad local suficiente, y en funciones convexas el gradiente cero garantiza un mínimo global. |
| [24:57](https://www.youtube.com/watch?v=FbkNYklySak&t=1497s) | **Usos de las condiciones y motivación de métodos** | Se resumen los usos de las condiciones necesarias y se motiva pasar a métodos computacionales y a problemas con restricciones como la dinámica. |
| [27:12](https://www.youtube.com/watch?v=FbkNYklySak&t=1632s) | **Métodos iterativos y descenso por gradiente** | Se muestra con Taylor que moverse en la dirección del gradiente negativo reduce la función, y por qué el step size no puede ser arbitrariamente grande. |
| [34:51](https://www.youtube.com/watch?v=FbkNYklySak&t=2091s) | **Clase general de gradient methods** | Se generaliza a cualquier dirección con producto escalar negativo con el gradiente, con interpretación geométrica mediante level sets. |
| [40:14](https://www.youtube.com/watch?v=FbkNYklySak&t=2414s) | **Elección de la dirección de descenso** | Se discute multiplicar el gradiente por una matriz positive definite (identidad o inversa del Hessian) y el trade-off entre costo por iteración y velocidad. |
| [46:01](https://www.youtube.com/watch?v=FbkNYklySak&t=2761s) | **Elección del step size** | Se comparan la regla de minimización, el paso constante y el diminishing stepsize, con su intuición sobre cuándo conviene cada uno. |
| [49:14](https://www.youtube.com/watch?v=FbkNYklySak&t=2954s) | **Convergencia, terminación y métodos sin derivadas** | Se mencionan temas no cubiertos: garantías de convergencia, criterios de parada, convergence rate y métodos derivative free como Nelder-Mead. |
| [51:56](https://www.youtube.com/watch?v=FbkNYklySak&t=3116s) | **Optimización con restricciones: enfoques** | Se introducen los problemas con restricciones y los dos enfoques de prueba: penalización y desplazamientos admisibles. |
| [54:00](https://www.youtube.com/watch?v=FbkNYklySak&t=3240s) | **Teorema de multiplicadores de Lagrange y ejemplo** | Se enuncia el teorema y se resuelve paso a paso un ejemplo con restricción circular, hallando el mínimo en (-1,-1). |
| [1:07:09](https://www.youtube.com/watch?v=FbkNYklySak&t=4029s) | **Interpretaciones geométricas de los multiplicadores** | El gradiente del costo es colineal con el de la restricción (tangencia de level sets) y ortogonal al subespacio de variaciones factibles. |
| [1:14:29](https://www.youtube.com/watch?v=FbkNYklySak&t=4469s) | **Resultado general, Lagrangian y cierre** | Se formaliza la condición necesaria con restricciones regulares, se presenta el Lagrangian como problema sin restricciones y se anticipan las condiciones para desigualdades. |
