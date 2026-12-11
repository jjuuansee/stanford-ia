# Logic 2 - Propositional Logic Syntax

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 42 de 60 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=LBjNaewGJzk)

## Resumen

El video introduce la sintaxis de la lógica proposicional dentro del marco general de la asignatura, que incluye sintaxis, semántica y reglas de inferencia. Explica qué son los símbolos proposicionales, cómo se construyen fórmulas recursivamente con conectivos lógicos y por qué la sintaxis es solo manipulación de símbolos, sin significado asignado.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Sintaxis de la lógica proposicional, Símbolos proposicionales (fórmulas atómicas), Conectivos lógicos: negación, conjunción, disyunción, implicación, bicondicional, Construcción recursiva de fórmulas, Fórmulas válidas vs. no válidas, Semántica como asignación de significado, Reglas de inferencia, Algoritmos de lógica vs. razonar a mano

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LBjNaewGJzk) | **Motivación: lógica como algoritmo, no como habilidad manual** | Se presenta el marco de sintaxis, semántica e inferencia, y se explica que el objetivo es que la IA haga lógica mediante algoritmos, con la analogía de las redes bayesianas y Gibbs sampling. |
| [01:41](https://www.youtube.com/watch?v=LBjNaewGJzk&t=101s) | **Símbolos proposicionales y conectivos lógicos** | Se define la sintaxis como símbolos proposicionales (A, B, C), que son valores booleanos o fórmulas atómicas, combinados mediante conectivos como negación, implicación y bicondicional. |
| [02:44](https://www.youtube.com/watch?v=LBjNaewGJzk&t=164s) | **Construcción recursiva de fórmulas lógicas** | Si f y g son fórmulas, también lo son ¬f, f∧g, f∨g, f→g y f↔g, y se ilustra con ejemplos como ¬A, ¬B→C o ¬¬A. |
| [04:18](https://www.youtube.com/watch?v=LBjNaewGJzk&t=258s) | **Ejemplos de expresiones que no son fórmulas** | Se muestra que 'A ¬B' no es fórmula porque no hay conectivo entre ambas, y que 'A + B' tampoco lo es porque el símbolo + no está definido en el lenguaje. |
| [04:48](https://www.youtube.com/watch?v=LBjNaewGJzk&t=288s) | **Sintaxis como manipulación de símbolos sin significado** | Se aclara que la sintaxis no tiene significado, que cualquier símbolo puede definirse, y que la asignación de significado (semántica) se verá en el próximo módulo. |
