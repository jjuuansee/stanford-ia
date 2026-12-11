# Constraint Satisfaction Problems (CSPs) 4 - Dynamic Ordering

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 26 de 60 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=Lyu8VzbIe_A)

## Resumen

La clase presenta el backtracking search con ordenamiento dinámico para resolver CSPs (Constraint Satisfaction Problems) modelados como factor graphs, donde se busca la asignación de máximo peso. Explica cómo evaluar pesos de asignaciones parciales, la técnica de forward checking para podar dominios y las heurísticas MCV y LCV para elegir variables y valores. Cierra señalando que estas heurísticas no garantizan mejoras y adelanta técnicas de lookahead más avanzadas.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** CSP (Constraint Satisfaction Problem), factor graph, peso de asignación (assignment weight), backtracking search, asignación parcial y factores dependientes, forward checking, lookahead, Most Constrained Variable (MCV), Least Constrained Value (LCV), poda de dominios

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Lyu8VzbIe_A) | **Repaso de la definición de CSP** | Se recuerda que un CSP se define con un factor graph de variables, dominios y factores no negativos, y que el objetivo es hallar la asignación de máximo peso. |
| [01:16](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=76s) | **Backtracking search como esquema base** | Se presenta el árbol de búsqueda que asigna variables una a una, prueba valores y retrocede, guardando la mejor asignación encontrada en las hojas. |
| [02:52](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=172s) | **Pesos de asignaciones parciales y factores dependientes** | Se explica cómo calcular el peso de una asignación parcial con los factores ya evaluables y se define formalmente el conjunto de factores dependientes D(x, Xi). |
| [05:35](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=335s) | **Algoritmo general de backtracking con delta y dominios** | Se describe el pseudocódigo: en las hojas se actualiza el mejor peso, se multiplica por delta, se corta si delta es 0 y se aplica lookahead antes de recursar. |
| [07:44](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=464s) | **Introducción a forward checking** | Se presentan los tres puntos de decisión del algoritmo (variable, orden de valores y lookahead) y se introduce forward checking como lookahead de un paso. |
| [08:47](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=527s) | **Ejemplo de forward checking con mapa de colores** | Con el ejemplo de Australia se eliminan valores inconsistentes de los vecinos y se muestra cómo un dominio vacío permite podar la búsqueda antes de tiempo. |
| [11:23](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=683s) | **Heurística MCV para elegir la variable** | Se explica que MCV elige la variable con el dominio más chico para restringir el factor de ramificación, usando el ejemplo de SA con un solo valor posible. |
| [12:26](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=746s) | **Heurística LCV para ordenar valores** | Se ordenan los valores de la variable elegida según cuántos valores consistentes quedan en los vecinos, eligiendo el que deja más libertad. |
| [14:33](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=873s) | **Por qué MCV y LCV no son contradictorias** | Se justifica la aparente oposición: las variables deben asignarse todas, así que conviene fallar temprano, mientras que los valores solo necesitan uno que funcione. |
| [15:37](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=937s) | **Cuándo ayudan las heurísticas MCV y LCV** | MCV sirve cuando hay al menos un factor restrictivo que pueda valer 0, y LCV cuando todos los factores son restricciones con pesos 0 o 1, permitiendo parar al encontrar peso máximo. |
| [17:48](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=1068s) | **Resumen del backtracking con tres puntos de decisión** | Se resume el algoritmo: elegir variable con MCV, ordenar valores con LCV, actualizar el peso y los dominios con forward checking, y podar si algún dominio queda vacío. |
| [18:56](https://www.youtube.com/watch?v=Lyu8VzbIe_A&t=1136s) | **Limitaciones de las heurísticas y cierre** | Se aclara que ninguna heurística garantiza acelerar la búsqueda aunque en la práctica suelen ayudar, y se anticipa que la próxima clase verá lookahead más potente que forward checking. |
