# Lecture 6: Direct Methods

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 6 de 19 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=zX8raxUa2DE)

## Resumen

Clase de Stanford AA203 que cierra los métodos indirectos con un ejemplo numérico (solve BVP con tiempo final libre) y presenta los métodos directos para control óptimo en lazo abierto. Se comparan las transcripciones por collocation y por shooting con el problema de Zermelo, y se introduce sequential convex programming con trust regions y slack variables.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** indirect methods, two-point boundary value problem, time rescaling, free final time, direct methods, collocation (state and control parameterization), shooting (control parameterization), multiple shooting, Euler discretization, zero order hold, Zermelo's problem, sequential convex programming, trust region, slack variables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zX8raxUa2DE) | **Repaso de métodos indirectos y solve BVP** | Se recuerda que los métodos indirectos derivan condiciones de optimalidad que llevan a two-point boundary value problems y que los solvers asumen una forma estándar con tiempo final fijo. |
| [02:11](https://www.youtube.com/watch?v=zX8raxUa2DE&t=131s) | **Truco de time rescaling para tiempo final libre** | Se normaliza el tiempo con tau entre 0 y 1, se multiplican las derivadas por tf y se agrega un estado dummy r con dinámica trivial en lugar de tf. |
| [05:25](https://www.youtube.com/watch?v=zX8raxUa2DE&t=325s) | **Condiciones de optimalidad de la partícula en una línea** | Se rederivan el Hamiltoniano, las ecuaciones de estado y costate, la condición de estacionariedad y la condición de borde extra por tiempo final libre. |
| [12:29](https://www.youtube.com/watch?v=zX8raxUa2DE&t=749s) | **Implementación en código con solve BVP** | Se codifican las ODE reescaladas y los residuos de borde, y se verifica que tf = 4.47 coincide con la solución analítica. |
| [15:40](https://www.youtube.com/watch?v=zX8raxUa2DE&t=940s) | **Fortalezas de los métodos indirectos y paso a directos** | Se resumen las ventajas de los métodos indirectos (soluciones analíticas, estructura bang-bang, interpretabilidad) y se anticipa el auge de los directos en robótica. |
| [17:17](https://www.youtube.com/watch?v=zX8raxUa2DE&t=1037s) | **Métodos directos: collocation vs shooting** | Se explica que los directos discretizan el problema en un nonlinear program y se distinguen la parametrización de estados y controles frente a solo controles, con sus pros y contras. |
| [23:40](https://www.youtube.com/watch?v=zX8raxUa2DE&t=1420s) | **Transcripción con Euler y zero order hold** | Se discretiza el tiempo, se asume control constante por intervalo, se integra la dinámica con Euler y se aproxima el costo como suma. |
| [29:14](https://www.youtube.com/watch?v=zX8raxUa2DE&t=1754s) | **Problema de Zermelo con estados y controles** | Se plantea cruzar un río con corriente minimizando esfuerzo de control y se implementa con estados y controles como variables de optimización. |
| [38:18](https://www.youtube.com/watch?v=zX8raxUa2DE&t=2298s) | **Sensibilidad al initial guess y warm start** | Con umax más restrictivo el solver falla, y se resuelve usando la solución del problema relajado como initial guess. |
| [43:10](https://www.youtube.com/watch?v=zX8raxUa2DE&t=2590s) | **Control parametrization (single shooting) en código** | Solo los controles son variables y los estados se obtienen propagando la dinámica; se discuten restricciones de estado, tamaño del problema y elección de step size y optimizador. |
| [57:02](https://www.youtube.com/watch?v=zX8raxUa2DE&t=3422s) | **Multiple shooting y esquemas más sofisticados** | Se resumen ambas familias y se mencionan híbridos como multiple shooting y métodos de colocación con polinomios (Hermite-Simpson, pseudospectral). |
| [1:00:11](https://www.youtube.com/watch?v=zX8raxUa2DE&t=3611s) | **Idea de sequential convex programming** | Se propone resolver el problema no lineal con una secuencia de problemas convexos linealizando dinámica y costo alrededor de una trayectoria nominal. |
| [1:12:46](https://www.youtube.com/watch?v=zX8raxUa2DE&t=4366s) | **Implementación de SCP con JAX** | Se calculan los Jacobianos con JAX, se arma el problema convexo en cada iteración y se discuten dudas sobre por qué usar SCP. |
| [1:15:30](https://www.youtube.com/watch?v=zX8raxUa2DE&t=4530s) | **Trust regions, slack variables y cierre** | Se tratan la infeasibility y unboundedness artificiales con trust regions y slack variables penalizadas, se cita a Tedrake y se anticipa dynamic programming para closed loop. |
