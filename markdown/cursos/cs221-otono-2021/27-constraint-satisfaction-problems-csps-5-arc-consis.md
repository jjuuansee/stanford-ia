# Constraint Satisfaction Problems (CSPs) 5 - Arc Consistency

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 27 de 60 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=5rlIYGJdPy4)

## Resumen

La clase presenta arc consistency y el algoritmo AC-3 para podar dominios en backtracking search sobre CSPs. Muestra con ejemplos (dos variables y el mapa de Australia) cómo la propagación de restricciones reduce dominios más que forward checking. Cierra señalando que AC-3 solo detecta inconsistencias locales y no reemplaza la búsqueda exhaustiva.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Backtracking search, Arc consistency, AC-3, Forward checking, Poda de dominios (domain pruning), Heurísticas MCV y LCV, Lookahead, Propagación de restricciones, Factores y scope, Limitaciones de consistencia local

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5rlIYGJdPy4) | **Repaso del algoritmo de backtracking search** | Se recuerda la estructura recursiva de backtracking con asignación parcial, caso base y orden de valores. |
| [01:41](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=101s) | **Heurísticas MCV, LCV y forward checking** | Se repasan las heurísticas para elegir variables y ordenar valores, y el lookahead de un paso de forward checking. |
| [02:13](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=133s) | **Ejemplo de arc consistency con dos variables** | Con X1 y Xj relacionadas por suma igual a 4, se elimina valores de X1 que no tienen soporte en el dominio de Xj. |
| [03:49](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=229s) | **Definición formal de arc consistency** | Se define formalmente que Xi es arc consistent respecto de Xj si cada valor tiene algún valor de soporte en Xj según los factores. |
| [05:27](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=327s) | **Aplicación de AC-3 en el mapa de Australia** | Se asigna WA a rojo y se aplica arc consistency a sus vecinos NT y SA, eliminando el rojo de ambos. |
| [06:33](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=393s) | **Propagación en cascada tras asignar NT** | Asignar NT a verde dispara la revisión de vecinos de SA, Q y NSW, eliminando colores en cadena. |
| [07:35](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=455s) | **Dominios reducidos a un solo valor** | Tras la propagación, cada dominio queda con un único valor, lo que resuelve el problema sin seguir recursionando. |
| [08:09](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=489s) | **Cómo AC-3 generaliza forward checking** | Forward checking aplica arc consistency solo a los vecinos de la variable asignada, mientras que AC-3 propaga esa revisión iterativamente. |
| [09:13](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=553s) | **Algoritmo AC-3 con conjunto de trabajo** | Se describe el pseudocódigo con un conjunto S de variables pendientes que se actualiza cuando cambia un dominio. |
| [10:15](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=615s) | **Revisitas de variables y complejidad polinomial** | Una variable puede procesarse varias veces por propagación, pero el algoritmo corre en tiempo polinomial. |
| [10:47](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=647s) | **AC-3 no reemplaza la búsqueda exhaustiva** | Se aclara que resolver un CSP en general requiere tiempo exponencial, y AC-3 no hace backtracking por sí mismo. |
| [11:20](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=680s) | **Contraejemplo: tres variables con dos colores** | Un mini Australia con tres variables y dos colores no tiene solución, pero AC-3 no detecta el problema porque cada par es localmente consistente. |
| [12:21](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=741s) | **Por qué la consistencia local tiene límites** | La arc consistency mira solo configuraciones locales, así que detecta errores obvios pero no problemas profundos del grafo. |
| [12:53](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=773s) | **Resumen: forward checking frente a AC-3** | Forward checking aplica consistencia a los vecinos directos, mientras que AC-3 la lleva hasta converger en todo el grafo. |
| [13:27](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=807s) | **Uso del lookahead en backtracking y heurísticas** | Los dominios podados permiten detectar inconsistencias temprano y alimentan heurísticas como MCV y LCV, evitando explorar combinaciones inútiles. |
| [13:58](https://www.youtube.com/watch?v=5rlIYGJdPy4&t=838s) | **Cierre del módulo** | El docente da por terminada la clase sobre arc consistency y AC-3. |
