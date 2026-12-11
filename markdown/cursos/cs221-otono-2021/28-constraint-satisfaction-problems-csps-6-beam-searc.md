# Constraint Satisfaction Problems (CSPs) 6 - Beam Search

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 28 de 60 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=XuWMeIHGkus)

## Resumen

La clase presenta beam search, una heurística simple para aproximar la asignación de máximo peso en un CSP cuando no se quiere pagar el costo completo del backtracking. Se explica por qué greedy search y beam search renuncian a la corrección, se analiza su complejidad temporal y se compara con backtracking usando como ejemplo el tracking de un objeto.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Beam search, Constraint satisfaction problem (CSP), Factor graph, Función de factor y peso de una asignación, Greedy search, Backtracking search, Parámetro K (tamaño del beam), Poda de candidatos (top K), Complejidad temporal O(nKb log K), Trade-off entre eficiencia y precisión, Analogía DFS vs BFS, Factores locales evaluables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XuWMeIHGkus) | **Introducción a beam search como búsqueda aproximada** | Se presenta beam search como un algoritmo simple para encontrar asignaciones de máximo peso de forma eficiente cuando hay poco tiempo. |
| [00:37](https://www.youtube.com/watch?v=XuWMeIHGkus&t=37s) | **Repaso de CSPs, factor graphs y pesos** | Se recuerda que un CSP se define con variables, dominios y factores, y que el peso de una asignación es el producto de los factores. |
| [01:10](https://www.youtube.com/watch?v=XuWMeIHGkus&t=70s) | **Modelado del tracking de objetos como CSP** | Se modela el seguimiento de un objeto con lecturas de sensor ruidosas usando factores de observación y de transición entre posiciones. |
| [02:52](https://www.youtube.com/watch?v=XuWMeIHGkus&t=172s) | **Costo del backtracking y renuncia a la corrección** | Se explica que backtracking puede ser exponencial en el peor caso y que, para ganar velocidad, se sacrifica la garantía de optimalidad al no hacer backtracking. |
| [03:23](https://www.youtube.com/watch?v=XuWMeIHGkus&t=203s) | **Greedy search: algoritmo y formalización** | Se describe greedy search como una extensión parcial que elige en cada variable el valor de mayor peso parcial, sin volver atrás. |
| [05:02](https://www.youtube.com/watch?v=XuWMeIHGkus&t=302s) | **Demo de greedy search en tracking de objetos** | Se recorre paso a paso greedy search sobre el ejemplo de tracking y se obtiene la asignación 0, 1, 1 con peso 4, lejos del óptimo de peso 8. |
| [06:37](https://www.youtube.com/watch?v=XuWMeIHGkus&t=397s) | **Limitación miope de greedy y idea de beam** | Se señala que greedy es demasiado miope porque conserva un solo candidato, y que beam search lo generaliza manteniendo hasta K candidatos por nivel. |
| [07:07](https://www.youtube.com/watch?v=XuWMeIHGkus&t=427s) | **Ejemplo de beam search con K igual a 4** | Se muestra cómo se expanden los candidatos del beam y cómo se reducen de 8 a 4 calculando sus pesos y quedándose con los de mayor peso. |
| [08:11](https://www.youtube.com/watch?v=XuWMeIHGkus&t=491s) | **Formalización del algoritmo de beam search** | Se formaliza el algoritmo: se inicializa el conjunto de candidatos, se extiende cada uno por variable y se poda conservando los K de mayor peso. |
| [09:17](https://www.youtube.com/watch?v=XuWMeIHGkus&t=557s) | **Beam search en tracking y sin garantía de óptimo** | Se aplica beam search al ejemplo de tracking, que llega a la asignación 1, 2, 2 con peso 8, y se aclara que no siempre se encuentra el óptimo. |
| [10:58](https://www.youtube.com/watch?v=XuWMeIHGkus&t=658s) | **Análisis de complejidad temporal de beam search** | Se calcula el tiempo como n·K·b·log K, usando un heap para seleccionar los K mejores de K·b candidatos, lo que es lineal en la cantidad de variables. |
| [12:01](https://www.youtube.com/watch?v=XuWMeIHGkus&t=721s) | **Resumen de beam search como heurística** | Se resume que beam search es una heurística para aproximar asignaciones de máximo peso, útil cuando no se necesita el óptimo exacto. |
| [12:32](https://www.youtube.com/watch?v=XuWMeIHGkus&t=752s) | **Parámetro K: eficiencia frente a precisión** | Se explica que K controla el trade-off: con K igual a 1 se obtiene greedy search y con K infinito se recorre todo el árbol con costo exponencial. |
| [13:04](https://www.youtube.com/watch?v=XuWMeIHGkus&t=784s) | **Analogía con DFS y BFS en el árbol de búsqueda** | Se compara backtracking, que equivale a un DFS que completa una asignación por vez, con beam search, que se parece a un BFS por niveles con poda heurística. |
| [14:08](https://www.youtube.com/watch?v=XuWMeIHGkus&t=848s) | **Requisito: factores locales evaluables temprano** | Se concluye que beam search funciona bien solo si los factores son locales y pueden evaluarse durante la búsqueda, y no todos al final. |
