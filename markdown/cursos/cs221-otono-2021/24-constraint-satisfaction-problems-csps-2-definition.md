# Constraint Satisfaction Problems (CSPs) 2 - Definitions

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 24 de 60 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=uj5wCcHsSlA)

## Resumen

La clase formaliza los problemas de satisfacción de restricciones (CSP) y los factor graphs, usando un ejemplo de votación de tres personas y el coloreo de mapas de Australia. Define variables, dominios, factores, scope, aridad y el peso de una asignación, y explica que el objetivo es encontrar la asignación de peso máximo. Cierra con una comparación de familias de CSP como SAT y la programación lineal.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** factor graph, variables y dominios, factores no negativos, scope de un factor, aridad y factores unarios, binarios y restricciones, peso de una asignación, asignación consistente, maximización (arg max) del peso, satisfacibilidad, CSP como caso general, SAT y NP-completitud, programación lineal entera y mixta

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uj5wCcHsSlA) | **Planteo del ejemplo de votación** | Se presentan tres personas que votan rojo o azul, con preferencias entre ellas y sobre sus votos. |
| [01:13](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=73s) | **Modelado de factores para la votación** | Se escriben como tablas y funciones indicadoras los factores de preferencia individual y de acuerdo entre las personas. |
| [05:00](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=300s) | **Coloreo de mapas de Australia** | Cada provincia es una variable con colores como valores, y los factores impiden que vecinas tengan el mismo color. |
| [06:33](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=393s) | **Definición formal de factor graph** | Se define un factor graph como un conjunto de variables con dominios y un conjunto de factores que devuelven números no negativos. |
| [07:39](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=459s) | **Terminología: scope, aridad y tipos de factor** | Se explican el scope y la aridad de un factor, y la diferencia entre factores unarios, binarios y restricciones de 0 o 1. |
| [08:42](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=522s) | **Cálculo del peso de una asignación en la votación** | Se multiplican las salidas de todos los factores para una asignación concreta y se usa la demo para listar las asignaciones con peso distinto de cero. |
| [11:19](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=679s) | **Peso de asignaciones en el coloreo de mapas** | Se calcula el peso de una coloración válida y de otra con un conflicto, mostrando que un solo factor en 0 anula toda la asignación. |
| [12:52](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=772s) | **Definición general de peso y consistencia** | Se define el peso como producto de todos los factores y se dice que una asignación es consistente si su peso es mayor que cero. |
| [14:26](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=866s) | **Objetivo del CSP y satisfacibilidad** | El objetivo es hallar la asignación de peso máximo, y el problema es satisfacible si existe una asignación consistente. |
| [14:57](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=897s) | **Pesos de CSP frente a pesos de machine learning** | Se aclara que los pesos de los factores deben ser no negativos, a diferencia de los pesos de ML, y que el CSP generaliza los valores 0 o 1. |
| [15:29](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=929s) | **SAT y su dificultad computacional** | Se presenta la satisfacibilidad booleana como caso particular de CSP, NP-completa en el peor caso, pero resoluble en la práctica gracias a los avances en solvers. |
| [17:05](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=1025s) | **Programación lineal, entera y mixta** | Se comparan las programaciones lineales, enteras y mixtas, señalando que las variables enteras vuelven el problema muy difícil. |
| [17:35](https://www.youtube.com/watch?v=uj5wCcHsSlA&t=1055s) | **Resumen: especificar local y optimizar global** | Los factores modelan preferencias de forma local, pero la búsqueda del peso máximo requiere razonamiento global sobre todos los factores. |
