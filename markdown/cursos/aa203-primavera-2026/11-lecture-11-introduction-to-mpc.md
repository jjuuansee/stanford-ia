# Lecture 11: Introduction to MPC

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 11 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=3_gxaB_Pp3k)

## Resumen

Cierre del tema de reachability con Hamilton-Jacobi-Isaacs: cómo codificar la pertenencia a un conjunto como función de costo terminal, la diferencia entre sets y tubes, y un ejemplo de evitación de colisiones entre dos aviones. Después arranca Model Predictive Control (MPC): la idea de receding horizon, su formulación con restricciones, las perillas de diseño (costo terminal, conjunto terminal, horizonte) y las nociones de invariant sets para garantizar persistent feasibility.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Hamilton-Jacobi-Isaacs, backward reachable set, avoidance set vs reach set, level set method, backward reachable tube, differential game, curse of dimensionality, Model Predictive Control, receding horizon, terminal cost y terminal constraint, persistent feasibility, control invariant set

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3_gxaB_Pp3k) | **Repaso de reachability y avoidance/reach sets** | Se retoman las definiciones de avoidance set y reach set como conjuntos alcanzables hacia atrás y su uso como restricciones en trajectory optimization. |
| [02:40](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=160s) | **Codificar pertenencia al set como costo terminal** | Se muestra cómo, sin running cost, una función h cuyo 0-level set es el target set convierte el problema booleano en un juego diferencial con HJI. |
| [11:52](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=712s) | **Formulación minimax para avoidance y reach** | Para avoidance se maximiza h y para reach se minimiza, intercambiando max-min en la ecuación de HJI. |
| [13:58](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=838s) | **De sets a tubes y política óptima** | Se introduce el backward reachable tube con el mínimo de h sobre el horizonte y se aclara que junto al set también se obtiene la política de control óptima. |
| [22:28](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=1348s) | **Ejemplo: colisión entre dos aviones tipo unicycle** | Se plantea el problema de evitar colisiones entre dos aviones con dinámica unicycle y se interpreta la forma del set 3D en coordenadas relativas. |
| [31:57](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=1917s) | **Evolución del set y simulaciones del juego** | Se ve cómo el set converge a un estado estacionario con el horizonte y se simulan trayectorias que arrancan dentro o fuera del set, con el caso límite que motiva usar tubes. |
| [38:18](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=2298s) | **Solvers y escalabilidad de HJ reachability** | Se comenta el paquete de HJ reachability del laboratorio, el límite de 5-6 dimensiones por la curse of dimensionality y las aproximaciones con redes neuronales y sampling. |
| [40:22](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=2422s) | **Introducción a MPC: motivación e historia** | MPC combina la velocidad del control open-loop con la potencia del closed-loop; nació en ingeniería química por la necesidad de manejar restricciones y se formalizó teóricamente desde los '90. |
| [44:00](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=2640s) | **Idea de receding horizon** | En cada paso se resuelve un problema open-loop de horizonte finito, se aplica solo el primer control y se replanifica desde el nuevo estado medido. |
| [49:19](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=2959s) | **Formulación de MPC con restricciones lineales** | Se plantea el problema para un sistema lineal con restricciones poliédricas, costo terminal y de etapa, y restricción terminal, junto con la notación de predicciones dado t. |
| [52:31](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=3151s) | **Perillas de diseño: persistent feasibility y estabilidad** | El costo terminal, el conjunto terminal y el horizonte son las perillas que se afinan para asegurar feasibility persistente y convergencia al origen. |
| [54:40](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=3280s) | **Política en lazo cerrado y costos usuales** | Se define la política implícita de MPC como el primer control de la solución, la versión time-invariant y los costos cuadráticos o de norma 1 e infinito. |
| [1:00:12](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=3612s) | **Algoritmo online MPC y por qué es difícil analizarlo** | Se resume el lazo online y se explica que analizar el sistema cerrado es difícil, por lo que se derivan condiciones sobre costo y conjunto terminal. |
| [1:03:55](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=3835s) | **Conjuntos invariantes y controllable sets** | Se definen el feasible set inicial, el one-step controllable set, el control invariant set y el máximo control invariant set. |
| [1:11:05](https://www.youtube.com/watch?v=3_gxaB_Pp3k&t=4265s) | **Lema de persistent feasibility** | Si el conjunto de factibilidad truncado X1 es control invariant, la ley MPC es persistentemente factible; la prueba y su uso para derivar reglas de tuning quedan para la próxima clase. |
