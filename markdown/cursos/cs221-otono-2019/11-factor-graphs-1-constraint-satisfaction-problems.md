# Factor Graphs 1 - Constraint Satisfaction Problems

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 11 de 19 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=Yo-xat4cn8M)

## Resumen

La clase introduce los modelos basados en variables, en particular los factor graphs y los problemas de satisfacción de restricciones (CSP), usando como ejemplos el coloreo de mapas y la asignación de esculturas y eventos. Después presenta algoritmos de inferencia como backtracking search, forward checking, heurísticas de ordenamiento y arc consistency (AC-3), y cierra con técnicas de modelado como la reducción de restricciones n-arias a binarias.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Factor graph (variables, dominios, factores), CSP (problema de satisfacción de restricciones), Asignación consistente (peso igual a 1), Scope y aridad de un factor, Backtracking search, Forward checking, Heurística de variable más restringida (MRV), Heurística de valor menos restringido, Arc consistency y AC-3, Variables auxiliares para restricciones n-arias

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Yo-xat4cn8M) | **Motivación y plan de las clases sobre modelos por variables** | Se motiva con un ejemplo de elegir países con restricciones y se explica el cronograma de las clases de CSP y redes bayesianas. |
| [01:41](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=101s) | **Repaso de modelos basados en estados** | Se resumen search problems, MDPs y juegos, sus algoritmos de inferencia y aprendizaje, y el concepto de estado como resumen suficiente del pasado. |
| [05:22](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=322s) | **Coloreo de Australia: estados versus variables** | Se muestra que el problema de colorear el mapa no depende del orden y se plantea primero como búsqueda sobre asignaciones parciales. |
| [12:38](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=758s) | **Factor graphs: ejemplo de tres personas y variables** | Se modela un caso con tres personas que eligen rojo o azul con preferencias y restricciones, definiendo variables, dominios y asignaciones. |
| [16:56](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=1016s) | **Factores, scope y aridad** | Se definen los factores como funciones no negativas con indicadores, su scope, su aridad y la diferencia entre factores unarios y binarios. |
| [27:09](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=1629s) | **Peso de una asignación y objetivo de maximización** | Se define el peso de una asignación como producto de sus factores y se explica que el objetivo es maximizar ese peso, con ejemplos de 0 y 1 en coloreo. |
| [31:55](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=1915s) | **CSPs y asignaciones consistentes** | Se define el CSP como factor graph con restricciones 0/1, donde una asignación es consistente si todas las restricciones se cumplen. |
| [36:42](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=2202s) | **Backtracking search y forward checking** | Se presenta el pseudocódigo de backtracking con factores dependientes y se explica forward checking para reducir los dominios de los vecinos. |
| [46:38](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=2798s) | **Heurísticas de variable y valor** | Se justifica elegir la variable con menos valores consistentes para fallar temprano y el valor menos restrictivo para dejar opciones a los demás, con ejemplos en el mapa. |
| [52:55](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=3175s) | **Arc consistency y el algoritmo AC-3** | Se define arc consistency para podar dominios usando las restricciones, se muestra AC-3 con un ejemplo y se analiza su complejidad y sus límites. |
| [1:05:08](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=3908s) | **Resumen de inferencia y transición al modelado** | Se resumen las heurísticas y el uso de forward checking y AC-3 antes de pasar a ejemplos de modelado. |
| [1:07:13](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=4033s) | **Modelado: esculturas en salas** | Se formula como CSP la ubicación de tres esculturas en dos salas con restricciones de separación, igualdad y capacidad. |
| [1:10:52](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=4252s) | **Modelado de calendarización de eventos** | Se comparan dos formulaciones de calendarización, con eventos o con slots como variables, y se discute cuál conviene según la cantidad de eventos y de slots. |
| [1:18:46](https://www.youtube.com/watch?v=Yo-xat4cn8M&t=4726s) | **Reducción de restricciones n-arias a binarias** | Se muestra cómo convertir una restricción n-aria (como un or) en binarias usando variables auxiliares y restricciones de consistencia. |
