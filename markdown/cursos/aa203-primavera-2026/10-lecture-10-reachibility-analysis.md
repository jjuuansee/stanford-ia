# Lecture 10: Reachibility Analysis

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 10 de 19 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=Fl5EjGhQjgs)

## Resumen

Cierre del tema de MDPs de horizonte infinito (value iteration y policy iteration) y paso al control óptimo de lazo cerrado en tiempo continuo. Se derivan las ecuaciones de Hamilton-Jacobi-Bellman y Hamilton-Jacobi-Isaacs para juegos diferenciales con un adversario, se aplican a LQR continuo y se introduce el análisis de alcanzabilidad (reachability).

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Bellman equation de horizonte infinito, value iteration, policy iteration, Q function, métodos model-based y model-free, Hamilton-Jacobi-Bellman, Hamilton-Jacobi-Isaacs, juegos diferenciales, estrategias no anticipatorias, principio de optimalidad, LQR en tiempo continuo, ecuación de Riccati, backward reachable set

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Fl5EjGhQjgs) | **Repaso: Bellman de horizonte infinito** | Se recuerda la ecuación de punto fijo para la value function óptima, la value de una política y la Q function. |
| [04:46](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=286s) | **Cómo resolver: modelo conocido vs. aprendizaje** | Se distinguen los casos con problema conocido (value/policy iteration) de los métodos model-based y model-free que se verán más adelante. |
| [07:21](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=441s) | **Value iteration** | Se itera la ecuación de Bellman desde cualquier condición inicial hasta converger a V star, con criterios de terminación. |
| [12:05](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=725s) | **Policy iteration** | Se alternan policy evaluation (sistema lineal) y policy improvement, con mejora monótona y convergencia finita en espacios finitos. |
| [22:33](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=1353s) | **Agenda: control óptimo en tiempo continuo** | Se ubica el tema dentro del curso y se anticipan HJB, HJI, LQR continuo y reachability. |
| [26:15](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=1575s) | **Juegos diferenciales y adversario** | Se generaliza el problema con un jugador 2 que perturba la dinámica, ilustrado con el homicidal chauffeur y la evitación de colisiones. |
| [34:15](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=2055s) | **Estrategias no anticipatorias y minimax** | Se define qué información tiene el jugador 2 (solo el pasado y el presente) y se plantea el problema max-min con ventaja instantánea. |
| [45:30](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=2730s) | **Derivación de la ecuación HJI** | Se aplica el principio de optimalidad, aproximación de Taylor y el intercambio de min y max para llegar a la ecuación de Hamilton-Jacobi-Isaacs. |
| [58:03](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=3483s) | **Caso sin disturbio: HJB e intuición** | Se obtiene Hamilton-Jacobi-Bellman y se la interpreta como el análogo continuo de Bellman en términos de tasa de cambio del cost to go. |
| [1:06:31](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=3991s) | **LQR en tiempo continuo** | Se propone un ansatz cuadrático para el cost to go que lleva a la ecuación de Riccati y a un control lineal en el estado. |
| [1:10:18](https://www.youtube.com/watch?v=Fl5EjGhQjgs&t=4218s) | **Reachability: conjuntos alcanzables hacia atrás** | Se definen el backward reachable set para evitar un conjunto peligroso y para alcanzar una meta, que se resolverán con HJI la próxima clase. |
