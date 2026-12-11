# Lecture 12: Feasibility of MPC

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 12 de 19 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=8Elrw30y0tg)

## Resumen

Clase 12 de AA203 sobre MPC: cierra la discusión de persistent feasibility mostrando que un terminal set control invariante la garantiza, y luego prueba estabilidad con una función de Lyapunov basada en el costo óptimo. Termina con recetas concretas para elegir el terminal set y el terminal cost, MPC explícito offline y el diseño de MPC para trajectory tracking con delta controls.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Model Predictive Control (MPC), persistent feasibility, control invariant set, terminal set Xf, terminal cost P, Lyapunov stability, función de Lyapunov, ecuación de Lyapunov, ecuación de Riccati, LQR, explicit MPC, trajectory tracking con delta controls

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8Elrw30y0tg) | **Panorama de la clase y repaso de MPC** | Se presenta la agenda (feasibility, estabilidad, MPC offline, tracking) y se repasan los conjuntos controllable, control invariant y feasibility set de la clase anterior. |
| [02:45](https://www.youtube.com/watch?v=8Elrw30y0tg&t=165s) | **Prueba del lemma de feasibility con X1** | Se demuestra que si X1 es control invariante entonces MPC es persistently feasible, comparando las definiciones de one-step controllable set y de X0. |
| [10:45](https://www.youtube.com/watch?v=8Elrw30y0tg&t=645s) | **Terminal set control invariante y feasibility** | Se enuncia el teorema de que un Xf control invariante garantiza persistent feasibility, se discute que el origen es una elección trivial pero muy restrictiva y se prueba por recursión hacia atrás desde XN-1 hasta X1. |
| [22:07](https://www.youtube.com/watch?v=8Elrw30y0tg&t=1327s) | **De feasibility a estabilidad: tuning knobs** | Se resumen los tres parámetros de diseño (Xf, terminal cost P, horizonte N) y se plantea cómo elegirlos para garantizar estabilidad. |
| [23:12](https://www.youtube.com/watch?v=8Elrw30y0tg&t=1392s) | **Intuición y teorema de estabilidad de Lyapunov** | Se explica la idea de una función tipo energía que decrece a lo largo de las trayectorias para inferir estabilidad asintótica sin resolver las ecuaciones del sistema. |
| [31:47](https://www.youtube.com/watch?v=8Elrw30y0tg&t=1907s) | **Teorema de estabilidad de MPC y supuestos** | Se enuncia el teorema con costo cuadrático, terminal set control invariante y una condición tipo Lyapunov sobre el terminal cost, y se plantea usar el costo óptimo J0* como candidata a función de Lyapunov. |
| [36:29](https://www.youtube.com/watch?v=8Elrw30y0tg&t=2189s) | **Prueba: equilibrio y positividad de J0*** | Se muestra que el origen es equilibrio del lazo cerrado y que J0* es cero en el origen y positivo fuera de él. |
| [42:36](https://www.youtube.com/watch?v=8Elrw30y0tg&t=2556s) | **Prueba: decrecimiento del costo óptimo** | Se construye una secuencia de control candidata (cola de la anterior más un control v que mantiene el estado en Xf) y, con la condición del terminal cost, se prueba J*(x1) < J*(x0), concluyendo estabilidad asintótica. |
| [57:25](https://www.youtube.com/watch?v=8Elrw30y0tg&t=3445s) | **Elección práctica de Xf y P** | Si A es estable se usa el maximal positive invariant set de la dinámica libre y P de la ecuación de Lyapunov; si es inestable, el set invariante del lazo cerrado LQR y P de la ecuación de Riccati. |
| [1:06:13](https://www.youtube.com/watch?v=8Elrw30y0tg&t=3973s) | **MPC explícito offline** | La solución es una ley piecewise affine sobre una partición poliédrica del espacio de estados, que permite un lookup table online, con ventajas de validación pero partes tan grandes que hoy suele convenir optimizar online. |
| [1:10:25](https://www.youtube.com/watch?v=8Elrw30y0tg&t=4225s) | **Receta de diseño y herramienta MPT3** | Se resume el procedimiento de tuning (Xf control invariante, Q y R libres, P según el teorema) y se menciona la toolbox MPT3 para el problem set 3. |
| [1:11:27](https://www.youtube.com/watch?v=8Elrw30y0tg&t=4287s) | **MPC para tracking con delta controls** | Penalizar el control absoluto falla al seguir una referencia porque exige control no nulo; se reformula con la variación de control Δu = uk − uk−1 para obtener buen tracking. |
| [1:14:35](https://www.youtube.com/watch?v=8Elrw30y0tg&t=4475s) | **Cierre y adelanto del curso** | Se cierra la parte con modelo conocido y se anticipa que desde la próxima semana el modelo será parcialmente desconocido, con adaptación o aprendizaje, y el problem set 3. |
