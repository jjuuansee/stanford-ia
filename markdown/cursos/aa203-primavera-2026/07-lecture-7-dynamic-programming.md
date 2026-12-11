# Lecture 7: Dynamic Programming

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 7 de 19 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=hy-e9g4nugE)

## Resumen

Primera clase del bloque de closed loop optimal control: se motiva por qué conviene una política en lazo cerrado frente a una secuencia open loop, se enuncia el principio de optimalidad y se deriva dynamic programming, con un ejemplo de shortest path. Cierra aplicando dynamic programming al LQR, donde la recursión se reduce a las ecuaciones de Riccati sobre las matrices de ganancia y de costo.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** closed loop policy, open loop vs closed loop, principio de optimalidad, dynamic programming, cost to go, backward recursion, curse of dimensionality, shortest path, LQR, ecuación de Riccati, linear feedback, discretización de Euler

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hy-e9g4nugE) | **Repaso: métodos directos e indirectos** | Se recapitula la rama open loop del roadmap (métodos indirectos y directos) y por qué hoy dominan los directos en robótica. |
| [03:13](https://www.youtube.com/watch?v=hy-e9g4nugE&t=193s) | **Control óptimo en lazo cerrado: motivación** | Se introduce la política closed loop, su robustez ante disturbios y errores de modelo, y cómo MPC busca combinar lo mejor de ambos mundos. |
| [07:35](https://www.youtube.com/watch?v=hy-e9g4nugE&t=455s) | **Formulación en tiempo discreto** | Se discretizan dinámica, restricciones y costo aditivo (Euler) y se define el objetivo como encontrar una política pi en función del estado y la etapa. |
| [13:27](https://www.youtube.com/watch?v=hy-e9g4nugE&t=807s) | **Principio de optimalidad y su demostración** | Se enuncia que las colas de una secuencia óptima son óptimas para los subproblemas y se prueba por contradicción gracias al costo aditivo. |
| [24:22](https://www.youtube.com/watch?v=hy-e9g4nugE&t=1462s) | **Reutilizar cómputo: la idea detrás de DP** | Con un ejemplo de caminos de b a f se muestra cómo concatenar tramos iniciales con colas óptimas evita recalcular todo, y por qué se resuelve hacia atrás. |
| [32:21](https://www.youtube.com/watch?v=hy-e9g4nugE&t=1941s) | **Ejemplo a mano: shortest path** | Se resuelve un problema de camino más corto de a a h calculando el cost to go hacia atrás y luego recuperando el camino óptimo. |
| [39:33](https://www.youtube.com/watch?v=hy-e9g4nugE&t=2373s) | **Algoritmo general y modelado del problema** | Se generaliza la recursión de DP y se discute que lo difícil es mapear problemas (shortest path, DNA sequencing) al formalismo canónico. |
| [43:19](https://www.youtube.com/watch?v=hy-e9g4nugE&t=2599s) | **Curse of dimensionality** | Se muestra con un conteo que la cantidad de recursiones crece como 10^d con la dimensión del estado, lo que motiva el approximate dynamic programming. |
| [47:09](https://www.youtube.com/watch?v=hy-e9g4nugE&t=2829s) | **Ecuación de Bellman e intuición** | Se construye la política óptima y se interpreta la recursión como un balance entre costo inmediato y cost to go, base del policy learning moderno. |
| [49:52](https://www.youtube.com/watch?v=hy-e9g4nugE&t=2992s) | **Preguntas y comentarios sobre DP** | Se aclara cómo se llega a la condición inicial, el orden de las etapas, el rol de las restricciones, y se cita la frase 'la vida se vive hacia adelante pero se entiende hacia atrás'. |
| [56:57](https://www.youtube.com/watch?v=hy-e9g4nugE&t=3417s) | **Planteo del problema LQR** | Se define el regulador lineal cuadrático: dinámica lineal, costo cuadrático con matrices Q, R y H, y por qué es útil para tracking y linealizaciones sucesivas. |
| [1:01:12](https://www.youtube.com/watch?v=hy-e9g4nugE&t=3672s) | **DP aplicado a LQR: un paso hacia atrás** | Se resuelve la minimización cuadrática en u, obteniendo un control lineal en el estado y un costo cuadrático para el problema cola. |
| [1:10:23](https://www.youtube.com/watch?v=hy-e9g4nugE&t=4223s) | **Recursión de Riccati y cierre** | El patrón cuadrático se repite y la recursión se reduce a las matrices de ganancia F y de costo P (ecuación de Riccati); se resume la clase y se anticipa la próxima. |
