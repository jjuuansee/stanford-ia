# Lecture 8: LQR-Style Algorithms

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 8 de 19 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=1YdgSwEtf_s)

## Resumen

Clase sobre cómo usar LQR más allá de la regulación al origen: tracking de trayectorias con dinámicas lineales y no lineales, y trajectory optimization mediante iterative LQR (iLQR). Cierra con differential dynamic programming (DDP), que aproxima directamente la ecuación de Bellman con la Q function.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** LQR, dynamic programming, trayectoria nominal, deviation variables, trajectory tracking, feedforward + feedback, linealización (Jacobianos), iLQR, backward/forward pass, SCP vs iLQR, differential dynamic programming, Q function, Riccati equation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1YdgSwEtf_s) | **Recap y plan del curso** | Se repasa dynamic programming y LQR, la tarea del pset 2 y lo que viene: control estocástico, Hamilton--Jacobi--Bellman y MPC. |
| [03:17](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=197s) | **LQR frente a PID y jerarquía de control** | Se explica por qué LQR es tan usado, que permite definir objetivos explícitos y cómo se complementa con PID, optimizadores de trayectoria y decisión de alto nivel. |
| [07:30](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=450s) | **Panorama: tracking, iLQR y DDP** | Se presenta el mapa de la clase: LQR para tracking, para calcular trayectorias, iLQR y differential dynamic programming. |
| [08:35](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=515s) | **LQR generalizado: términos cruzados, lineales y afines** | Se extiende LQR con términos cruzados, lineales y constantes en el costo y dinámica afín, resultando en control con feedback más feedforward, y se habla del tuning. |
| [19:15](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=1155s) | **Tracking de trayectorias con dinámica lineal** | El problema de tracking se reformula como regulación sobre deviation variables, dando un control nominal más feedback lineal. |
| [29:01](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=1741s) | **Diseño en dos pasos y preguntas** | Se discute la estructura open-loop más closed-loop, su robustez y eficiencia en entornos dinámicos, y dudas sobre la ganancia Lk. |
| [32:15](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=1935s) | **Tracking con dinámica no lineal** | Se linealiza la dinámica con Jacobianos alrededor de la trayectoria nominal para armar un LQR auxiliar variante en el tiempo. |
| [42:06](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=2526s) | **LQR para optimizar trayectorias** | Se usa linealización de la dinámica y expansión cuadrática del costo para deformar una trayectoria nominal hacia otra de menor costo. |
| [54:26](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=3266s) | **Algoritmo iLQR: backward y forward pass** | Se describe el ciclo iterativo con Riccati en el backward pass y propagación de la dinámica exacta en el forward pass. |
| [58:08](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=3488s) | **iLQR versus SCP y consejos prácticos** | Se compara con SCP (restricciones, complejidad) y se dan consejos: línea de búsqueda, inicialización, regularización de matrices. |
| [1:03:23](https://www.youtube.com/watch?v=1YdgSwEtf_s&t=3803s) | **Differential dynamic programming y Q function** | DDP aproxima cuadráticamente la Q function del lado derecho de Bellman, usando derivadas de segundo orden de la dinámica, y se cierra con el resumen de la clase. |
