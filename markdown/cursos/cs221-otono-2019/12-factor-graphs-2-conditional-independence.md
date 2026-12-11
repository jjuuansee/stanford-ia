# Factor Graphs 2 - Conditional Independence

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 12 de 19 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=o0mKSvbMunA)

## Resumen

La clase retoma los Constraint Satisfaction Problems (CSPs) y su representación como factor graphs, con el seguimiento de un objeto como ejemplo central. Compara algoritmos de búsqueda exacta y aproximada (backtracking, beam search, ICM, Gibbs sampling) y luego muestra cómo modificar la estructura del grafo con condicionamiento, independencia condicional y eliminación de variables para resolverlos más rápido.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Factor graph (variables, factores y scope), Peso de una asignación como producto de factores, Backtracking search, Forward checking y orden dinámico de variables, Beam search, Greedy search, ICM (Iterated Conditional Modes), Gibbs sampling, Condicionamiento de variables, Independencia condicional y Markov blanket, Eliminación de variables (variable elimination), Treewidth y orden de eliminación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o0mKSvbMunA) | **Repaso de CSPs: variables, dominios y factores** | Se recuerdan los conceptos básicos de variables, dominios y factores, con el ejemplo de colorear personas según preferencias. |
| [03:14](https://www.youtube.com/watch?v=o0mKSvbMunA&t=194s) | **Peso de asignaciones y el veto de los factores** | Se explica por qué el peso es un producto de factores y cómo un factor igual a cero funciona como veto de una asignación. |
| [04:16](https://www.youtube.com/watch?v=o0mKSvbMunA&t=256s) | **Backtracking search y heurísticas de poda** | Se describe backtracking como búsqueda exhaustiva en árbol, su costo exponencial, y las mejoras con forward checking y orden dinámico. |
| [08:33](https://www.youtube.com/watch?v=o0mKSvbMunA&t=513s) | **Object tracking como CSP de factor graph** | Se presenta el seguimiento de un objeto con sensores ruidosos, modelado con factores de observación y factores de transición. |
| [11:46](https://www.youtube.com/watch?v=o0mKSvbMunA&t=706s) | **Demo en applet y solución óptima con backtracking** | Se recorre una demo interactiva del ejemplo de tracking y se muestra que backtracking encuentra la asignación de peso óptimo. |
| [16:01](https://www.youtube.com/watch?v=o0mKSvbMunA&t=961s) | **Greedy search y beam search** | Se explica la búsqueda greedy, sus límites, y beam search como punto intermedio controlado por el parámetro K, con su costo de ejecución. |
| [22:59](https://www.youtube.com/watch?v=o0mKSvbMunA&t=1379s) | **Búsqueda local con ICM** | Se presenta ICM, que mejora una asignación completa variable por variable, y su ventaja de recalcular solo los factores afectados. |
| [26:43](https://www.youtube.com/watch?v=o0mKSvbMunA&t=1603s) | **Gibbs sampling, óptimos locales y garantías de los algoritmos** | Se introduce el muestreo aleatorio de Gibbs para escapar de óptimos locales, se muestra un ejemplo de la cena donde falla la convergencia y se compara qué algoritmos garantizan el óptimo. |
| [35:20](https://www.youtube.com/watch?v=o0mKSvbMunA&t=2120s) | **Resumen de algoritmos y motivación de la independencia** | Se resumen los métodos vistos hasta ahora y se introduce la idea de cambiar la estructura del grafo, inspirada en la independencia de Tasmania. |
| [38:33](https://www.youtube.com/watch?v=o0mKSvbMunA&t=2313s) | **Independencia y condicionamiento de variables** | Se define independencia como ausencia de caminos entre variables y se muestra cómo condicionar una variable elimina su nodo y precarga sus factores. |
| [46:33](https://www.youtube.com/watch?v=o0mKSvbMunA&t=2793s) | **Independencia condicional y Markov blanket** | Se formaliza la independencia condicional como separación tras condicionar un nodo y se define el Markov blanket de un conjunto de variables. |
| [49:44](https://www.youtube.com/watch?v=o0mKSvbMunA&t=2984s) | **Resolver CSPs condicionando repetidamente** | Se aplica condicionamiento sucesivo sobre el mapa de Australia para descomponer el problema en piezas fáciles de resolver. |
| [54:03](https://www.youtube.com/watch?v=o0mKSvbMunA&t=3243s) | **Comparación de costos: condicionamiento frente a backtracking** | Se discute en detalle por qué condicionar reduce el costo exponencial, con un cálculo de conteo de asignaciones sobre el ejemplo de colores. |
| [57:17](https://www.youtube.com/watch?v=o0mKSvbMunA&t=3437s) | **Variable elimination: definición y ejemplo** | Se explica eliminación como condicionamiento que optimiza internamente el valor de cada variable según sus vecinos, fusionando factores en uno nuevo. |
| [1:03:40](https://www.youtube.com/watch?v=o0mKSvbMunA&t=3820s) | **Eliminación sobre un grafo completo de tres variables** | Se ejecuta eliminación paso a paso sobre un factor de tres variables binarias y se recupera la solución óptima con backpointers. |
| [1:11:19](https://www.youtube.com/watch?v=o0mKSvbMunA&t=4279s) | **Orden de eliminación, complejidad y treewidth** | Se analiza cómo el orden de eliminación afecta el costo, se define treewidth y se dan ejemplos en cadenas, árboles, ciclos y grillas. |
| [1:16:38](https://www.youtube.com/watch?v=o0mKSvbMunA&t=4598s) | **Cierre: ciclos y resumen de los métodos de CSP** | Se corrige una duda sobre el arity de los factores en un ciclo y se resumen los seis métodos vistos para resolver CSPs. |
