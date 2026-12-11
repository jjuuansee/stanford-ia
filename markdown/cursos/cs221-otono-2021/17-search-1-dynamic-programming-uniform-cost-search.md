# Search 1 - Dynamic Programming, Uniform Cost Search

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 17 de 60 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=aIsgJJYrlXk)

## Resumen

Dorsa Sadigh introduce los search problems como modelos de estado que requieren pensar en las consecuencias futuras de cada acción, a partir del problema del granjero. Luego formaliza el problema del tranvía y repasa los algoritmos backtracking search, DFS, BFS y DFS iterative deepening, que son de tiempo exponencial. Cierra con dynamic programming, la noción de state y uniform cost search, que se parece a Dijkstra.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** search problem, state (resumen mínimo del pasado), start state, actions, successor, cost, isEnd, backtracking search, DFS y BFS, DFS iterative deepening, complejidad O(b^d) y O(d), dynamic programming y memoización, future cost, grafos acíclicos, uniform cost search, explored y frontier

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aIsgJJYrlXk) | **Anuncios y el problema del granjero** | Se dan anuncios del curso (homework 3 y notas del homework 1) y se plantea el problema del granjero con cabbage, goat y wolf como motivación. |
| [03:06](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=186s) | **Qué es un search problem y en qué se diferencia de reflex** | Se dan ejemplos de search problems (ruteo, motion planning, Rubik, traducción automática) y se explica que la salida es una secuencia de acciones que afecta el futuro. |
| [10:28](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=628s) | **Árbol de búsqueda del granjero y formalización** | Se presenta el plan de la clase, se construye el árbol de búsqueda del granjero con sus acciones y costos, y se formaliza el problema con start state, actions, cost, successor e isEnd. |
| [17:22](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=1042s) | **Modelado del problema del tranvía en código** | Se define el problema de caminar (+1) o tomar el tranvía (×2) entre bloques 1 y N, y se implementan IsEnd, successor y cost. |
| [23:15](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=1395s) | **Backtracking search: implementación y complejidad** | Se implementa backtracking recorriendo todo el árbol, se analiza su tiempo O(b^d) y espacio O(d), y se prueba con el problema del tranvía. |
| [36:02](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=2162s) | **DFS y BFS: cuándo mejoran y su costo** | DFS corta al primer hallazgo si los costos son 0 y BFS procesa nivel por nivel si el costo es constante, y se comparan tiempo y espacio de ambos. |
| [43:23](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=2603s) | **Preguntas sobre BFS y DFS iterative deepening** | Se responden dudas sobre la complejidad de BFS y se explica DFS iterative deepening, que combina el espacio de DFS con el orden por niveles de BFS. |
| [51:11](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=3071s) | **Dynamic programming: future cost e implementación con cache** | Se deriva la recurrencia future cost(s) = min de cost + future cost(s') sobre las acciones, y se implementa con memoización, con tiempo polinomial en la cantidad de estados. |
| [1:00:44](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=3644s) | **Grafos acíclicos y la elección del state** | Se explica que DP necesita un orden de cómputo y por eso requiere grafos acíclicos, y que state debe ser un resumen mínimo suficiente del pasado, con ejemplos de restricciones sobre ciudades impares. |
| [1:12:23](https://www.youtube.com/watch?v=aIsgJJYrlXk&t=4343s) | **Uniform cost search: explored, frontier y ejemplo** | Se introduce uniform cost search, similar a Dijkstra, que expande estados por costo pasado creciente usando los conjuntos explored y frontier, y se recorre un ejemplo de A a D. |
