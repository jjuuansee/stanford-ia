# Constraint Satisfaction Problems (CSPs) 7 - Local Search

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 29 de 60 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=VwZKPlK6jUg)

## Resumen

La clase presenta la búsqueda local para resolver de forma aproximada el problema de asignación de máximo peso en un CSP, a partir de un factor graph. Explica el algoritmo iterated conditional modes (ICM), su ejemplo de object tracking, sus propiedades de convergencia y sus límites por los óptimos locales. Cierra con una comparación entre backtracking search, beam search y ICM.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** CSP, factor graph, asignación de máximo peso, búsqueda local, iterated conditional modes (ICM), localidad de los factores, object tracking, óptimo local, convergencia por monotonía del peso, Gibbs sampling, backtracking search, beam search

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VwZKPlK6jUg) | **Repaso de CSP y factor graph** | Se define el CSP con variables, factores no negativos y el peso de una asignación como producto de factores, junto con el objetivo de hallar la asignación de máximo peso. |
| [00:36](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=36s) | **Límites de backtracking y beam search** | Se explica que ambos métodos extienden asignaciones parciales de forma ordenada, sin poder revisar variables fuera de orden. |
| [01:06](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=66s) | **Idea general de la búsqueda local** | Se presenta la búsqueda local como un método que parte de una asignación completa aleatoria y la modifica variable por variable, con más flexibilidad para elegir qué reasignar. |
| [01:39](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=99s) | **Ejemplo de object tracking como CSP** | Se modela el seguimiento de un objeto con sensores ruidosos mediante factores observacionales y de transición que favorecen posiciones cercanas entre pasos. |
| [02:46](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=166s) | **Cálculo del peso y mejora de una asignación** | Se calcula el peso de una asignación inicial, muy baja, y se prueba reasignar x2 para encontrar un valor que mejore el resultado. |
| [04:21](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=261s) | **Localidad: evaluar solo factores relevantes** | Al reasignar una variable, solo importan los factores que dependen de ella, lo que ahorra mucho cómputo en grafos grandes. |
| [05:25](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=325s) | **Algoritmo iterated conditional modes (ICM)** | Se define ICM como un recorrido cíclico de las variables que, para cada xi, prueba todos sus valores y se queda con el de mayor peso, repitiendo hasta converger. |
| [07:00](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=420s) | **Demo paso a paso de ICM** | Se ejecuta ICM sobre el ejemplo de object tracking desde una asignación aleatoria, mostrando qué cambios se aceptan y cuándo se converge a peso 4. |
| [09:10](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=550s) | **Convergencia y limitaciones de ICM** | El peso nunca baja porque siempre se puede conservar el valor anterior, así que el algoritmo converge en finitas iteraciones, aunque puede quedar atrapado en un óptimo local. |
| [10:17](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=617s) | **Formas de escapar de óptimos locales** | Se proponen reasignar dos o tres variables a la vez, agregar aleatoriedad en las elecciones y usar Gibbs sampling como alternativa. |
| [10:50](https://www.youtube.com/watch?v=VwZKPlK6jUg&t=650s) | **Resumen comparativo de algoritmos de CSP** | Se comparan backtracking search (exacto pero exponencial), beam search (aproximado y lineal) e ICM (aproximado y rápido, partiendo de asignaciones completas). |
