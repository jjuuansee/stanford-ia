# Constraint Satisfaction Problems (CSPs) 1 - Overview

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 23 de 60 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=-IO4fPO0rxk)

## Resumen

La clase presenta los constraint satisfaction problems (CSPs) como un paradigma de modelado basado en variables y factores, que se contrasta con los modelos basados en estados. Usa el coloreo de mapas de Australia como ejemplo y muestra aplicaciones en logística y verificación formal, además de anticipar los algoritmos de búsqueda que se verán en los próximos módulos.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Modelos basados en variables, Factor graph, Constraint satisfaction problem (CSP), Coloreo de mapas, Búsqueda sobre estados parciales, Orden de variables, Descomposición del problema, Búsqueda con backtracking, Arc consistency, Beam search, Local search, Verificación formal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-IO4fPO0rxk) | **Repaso del curso hasta modelos de estados** | Se recuerdan los modelos reflex (clasificación y regresión) y los modelos basados en estados, y se anuncia el cambio hacia modelos basados en variables. |
| [01:07](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=67s) | **Qué es un factor graph** | Se introduce el factor graph como un conjunto de variables y factores, donde cada factor expresa la relación entre un subconjunto de variables. |
| [02:09](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=129s) | **Ejemplo de coloreo de mapa de Australia** | Se plantea el problema de asignar tres colores a las provincias de Australia sin que dos vecinas compartan color, y se muestra una solución válida. |
| [03:12](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=192s) | **Resolver el coloreo como problema de búsqueda** | Se modela el problema como un árbol de búsqueda sobre asignaciones parciales de colores, marcando las hojas consistentes e inconsistentes. |
| [05:53](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=353s) | **Estructura del problema: orden y descomposición** | Se explica que el orden de asignación no afecta la corrección y que el problema puede descomponerse en subproblemas independientes, como Tasmania, para acelerar la búsqueda. |
| [07:27](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=447s) | **Modelos basados en variables como lenguaje de alto nivel** | Se presentan los modelos basados en variables como un paradigma más abstracto que los de estados, donde el algoritmo de inferencia decide el orden de las variables. |
| [09:05](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=545s) | **Aplicaciones de CSP en logística y scheduling** | Se describen usos en asignación de paquetes y conductores, programación de partidos de la NFL y asignación de cursos y aulas. |
| [10:42](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=642s) | **Verificación formal de programas y circuitos** | Se muestra cómo usar CSPs para demostrar que no existe una entrada que produzca un error, modelando el programa mediante factores. |
| [12:18](https://www.youtube.com/watch?v=-IO4fPO0rxk&t=738s) | **Hoja de ruta de los próximos módulos de CSP** | Se anuncian los temas siguientes: definición formal, backtracking, heurísticas de orden dinámico, arc consistency, beam search y local search. |
