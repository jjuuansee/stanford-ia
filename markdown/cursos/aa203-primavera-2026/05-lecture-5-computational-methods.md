# Lecture 5: Computational Methods

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 5 de 19 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=R4_fHzTo0IM)

## Resumen

Tercera semana del curso AA203, dentro del bloque de control en lazo abierto y métodos indirectos. Se extienden las condiciones de optimalidad al caso de controles acotados, lo que lleva al principio del mínimo de Pontryagin, y se analizan tres problemas arquetípicos (tiempo mínimo, combustible mínimo y energía mínima) para ver la estructura del control. Al final se introducen los métodos computacionales (shooting y collocation) con un ejemplo de solve_bvp en SciPy.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** open-loop control, métodos indirectos, Hamiltoniano, costates, controles acotados, Pontryagin's minimum principle, bang-bang control, bang-off-bang control, singular arcs, minimum energy, shooting methods, collocation methods, solve_bvp

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=R4_fHzTo0IM) | **Roadmap y repaso de métodos indirectos** | Se ubica la clase en el cuadrante de open-loop control, se recuerda la diferencia entre métodos indirectos y directos y se adelanta el plan de la clase. |
| [03:11](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=191s) | **Recap: Hamiltoniano y condiciones de optimalidad** | Se repasa el problema con controles no acotados, el Hamiltoniano, los costates y las ecuaciones diferenciales con la condición de estacionariedad y las condiciones de borde. |
| [07:23](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=443s) | **Motivación de las restricciones en controles** | Se explica por qué las cotas en controles (límites de actuación) son comunes y por qué las restricciones de estado quedan fuera del alcance del curso. |
| [11:08](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=668s) | **Por qué los bounds complican el análisis** | Con la analogía de optimización de dimensión finita, se muestra que en el borde el gradiente nulo no alcanza y la condición pasa a ser que la variación sea mayor o igual a 0. |
| [21:22](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=1282s) | **Principio del mínimo de Pontryagin** | Se enuncia la condición reforzada: el control óptimo debe ser minimizador global del Hamiltoniano y no solo punto estacionario, junto con preguntas sobre su interpretación. |
| [23:36](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=1416s) | **Ejemplo de energía mínima con control saturado** | Se minimiza el Hamiltoniano de un sistema lineal de segundo orden con \|u\| ≤ 1 y se obtiene un control lineal en p2 que satura en ±1. |
| [41:08](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=2468s) | **Condiciones adicionales y tres arquetipos** | Se mencionan condiciones extra sobre el Hamiltoniano constante o nulo y se presentan los problemas de tiempo mínimo, combustible mínimo y energía mínima. |
| [43:17](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=2597s) | **Tiempo mínimo y control bang-bang** | Para un sistema control affine, minimizar el Hamiltoniano da un control en los límites según el signo de p'b_i, con la discusión de singular arcs. |
| [57:05](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=3425s) | **Combustible mínimo y bang-off-bang** | Al minimizar la norma 1 del control con tiempo fijo, el análisis por casos da un control que alterna entre mínimo, cero y máximo. |
| [1:08:03](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=4083s) | **Energía mínima con costo cuadrático** | Se resume el caso de costo cuadrático con R diagonal, que repite el control lineal saturado del ejemplo inicial. |
| [1:10:12](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=4212s) | **Métodos numéricos: shooting y collocation** | Se describen a alto nivel los dos enfoques para resolver problemas de valor de frontera de dos puntos con los solvers numéricos. |
| [1:12:19](https://www.youtube.com/watch?v=R4_fHzTo0IM&t=4339s) | **Ejemplo con solve_bvp de SciPy** | Se muestra cómo definir la dinámica, los residuos de las condiciones de borde, la malla de tiempo y el guess inicial, y se inspecciona la solución, seguido de preguntas. |
