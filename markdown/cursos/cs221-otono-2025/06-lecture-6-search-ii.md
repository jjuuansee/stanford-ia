# Lecture 6: Search II

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 6 de 20 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=4Iu4KPVbnAY)

## Resumen

Clase de Stanford CS221 sobre algoritmos de búsqueda exactos para problemas con ciclos. Se presenta Uniform Cost Search (Dijkstra) con su demostración de correctitud, y luego A-star como UCS con costos modificados por una heurística. Se explica cómo construir heurísticas consistentes mediante relajación de problemas.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** past cost, future cost, Uniform Cost Search, Dijkstra, priority queue, frontier y explored, A-star, heurística, consistencia, admisibilidad, relajación, back pointers

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4Iu4KPVbnAY) | **Repaso de search problems y algoritmos** | Se repasa la definición formal de un search problem y los cuatro algoritmos vistos: exhaustive search, dynamic programming, best-of-n y beam search. |
| [02:14](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=134s) | **Past cost, future cost y el problema de los ciclos** | Se definen past cost y future cost, y se explica que dynamic programming no funciona con ciclos porque no hay orden topológico. |
| [06:07](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=367s) | **Idea general de Uniform Cost Search** | UCS (Dijkstra) procesa estados en orden creciente de past cost, con costos no negativos, y divide los estados en explored, frontier y unexplored. |
| [08:16](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=496s) | **UCS paso a paso en un ejemplo** | Se recorre el algoritmo con una priority queue, actualizando la frontier y los back pointers hasta reconstruir la solución de costo 3. |
| [17:37](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=1057s) | **Ejemplo de grilla y visualización de UCS** | Se aplica UCS a una grilla con paredes y se muestra un video de cómo explora uniformemente en todas direcciones desde el inicio. |
| [21:49](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=1309s) | **Demostración de correctitud de UCS** | Se prueba por inducción que la prioridad de un estado al pasar a explored es su past cost, usando que los costos son no negativos. |
| [29:00](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=1740s) | **Resumen de UCS y motivación de A-star** | Se resume UCS y se muestra su ineficiencia al explorar sin saber dónde está el estado final, motivando A-star con garantías de optimalidad. |
| [32:50](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=1970s) | **A-star: costos modificados con heurística** | A-star corre UCS con costos modificados (costo más h del sucesor menos h del estado actual), aproximando el future cost con una heurística. |
| [35:58](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=2158s) | **Ejemplo de A-star en búsqueda lineal** | Se muestra en un problema de línea cómo la heurística inclina los costos hacia la derecha y A-star encuentra la solución directa. |
| [44:34](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=2674s) | **Consistencia de una heurística** | Se muestra que una mala heurística genera costos negativos y se define consistencia: costos modificados no negativos y h(end)=0. |
| [48:20](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=2900s) | **Correctitud y eficiencia de A-star** | Con sumas telescópicas se prueba que A-star es correcto con heurística consistente, y se discute cómo una h mayor explora menos estados; también admisibilidad. |
| [56:37](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=3397s) | **Construir heurísticas con relajación** | Se propone relajar el problema eliminando restricciones y usar su future cost como heurística, como la distancia Manhattan en la grilla sin paredes. |
| [1:02:29](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=3749s) | **Relajación reduciendo estados: problema del tram** | Se relaja el problema del tram sin contar tickets, se resuelve con dynamic programming y A-star explora menos estados incluso sumando el costo de la relajación. |
| [1:09:27](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=4167s) | **Problema reverso para ciclos en la relajación** | Se explica que invirtiendo el problema relajado, el past cost de UCS equivale al future cost buscado, reutilizando cómputos intermedios. |
| [1:12:39](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=4359s) | **Subproblemas independientes y 8-puzzle** | Al permitir que las fichas se superpongan, el puzzle se descompone en subproblemas independientes con solución cerrada. |
| [1:14:13](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=4453s) | **Marco formal de relajación y consistencia** | Se define relajación como reducir costos de acciones y se prueba con desigualdad triangular que el future cost relajado es consistente. |
| [1:18:01](https://www.youtube.com/watch?v=4Iu4KPVbnAY&t=4681s) | **Combinar heurísticas y cierre** | Se indica que el máximo de dos heurísticas consistentes es consistente, se resume la clase y se adelantan los Markov Decision Processes. |
