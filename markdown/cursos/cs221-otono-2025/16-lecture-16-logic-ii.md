# Lecture 16: Logic II

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 16 de 20 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=x9Mbqu06OVo)

## Resumen

Segunda clase de lógica del curso: introduce la lógica de primer orden (first-order logic) como lenguaje más expresivo que la lógica proposicional. Cubre sintaxis (términos, predicados, cuantificadores), semántica (dominio e interpretación) e inferencia (proposicionalización y modus ponens con sustitución y unificación). Cierra con ejemplos de traducción de lenguaje natural a lógica de primer orden.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** first-order logic, términos y predicados, cuantificadores (for all / exists), dominio e interpretación, modelo, proposicionalización, definite clause, modus ponens, sustitución, unificación, soundness y completeness, traducción de lenguaje natural a lógica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=x9Mbqu06OVo) | **Motivación: razonar con una knowledge base** | Se arma un ejemplo de hechos sobre Alice y se pregunta si está nevando, para mostrar inferencia en lógica de primer orden. |
| [03:49](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=229s) | **Repaso de lógica proposicional** | Se repasan sintaxis, semántica, modelos, knowledge base, entailment/contradicción/contingencia, modus ponens, soundness y completeness. |
| [13:25](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=805s) | **Limitaciones de la lógica proposicional** | Se muestra que enunciados como 'todos los estudiantes saben aritmética' o la conjetura de Goldbach no se expresan de forma compacta, y que faltan objetos, predicados y cuantificadores. |
| [16:41](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=1001s) | **Sintaxis: términos, predicados y cuantificadores** | Se definen constantes, variables, funciones y términos, luego predicados como fórmulas atómicas, conectivos y cuantificadores. |
| [21:36](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=1296s) | **Qué es y qué no es una fórmula** | Se ven ejemplos de errores comunes (pasar un predicado como argumento) y la convención de minúsculas y mayúsculas, con preguntas sobre funciones. |
| [25:51](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=1551s) | **Semántica: dominio e interpretación de símbolos** | Un primer intento de modelo falla por funciones infinitas y términos que refieren al mismo objeto, así que se introduce un dominio de objetos y una función de interpretación. |
| [35:58](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=2158s) | **Interpretar fórmulas recursivamente** | Se recorre la función de interpretación para predicados y para el cuantificador universal, evaluando términos a objetos y buscando el valor en el modelo. |
| [45:03](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=2703s) | **Inferencia por proposicionalización** | Con unique names y domain closure, la base de conocimiento se reduce a lógica proposicional reemplazando for all por and y exists por or. |
| [49:23](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=2963s) | **Definite clauses y modus ponens** | Se define la definite clause y se plantea el problema de aplicar modus ponens cuando las fórmulas contienen variables. |
| [55:18](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=3318s) | **Sustitución y unificación** | Se definen la sustitución como búsqueda y reemplazo en fórmulas y la unificación como igualdad generalizada que encuentra una sustitución. |
| [1:01:38](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=3698s) | **Modus ponens con unificación y propiedades** | Se aplica modus ponens con unificación a un ejemplo, y se discuten complejidad con funciones, soundness y la falta de completeness (resolution). |
| [1:07:11](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=4031s) | **De lenguaje natural a lógica de primer orden** | Se traducen frases como 'algunos estudiantes saben aritmética' y Goldbach, con la regla de emparejar for all con implicación y exists con conjunción. |
| [1:12:31](https://www.youtube.com/watch?v=x9Mbqu06OVo&t=4351s) | **Resumen y lógicas de orden superior** | Se resume la lógica de primer orden y se menciona que enunciados como '70% de los estudiantes' requieren lógicas de orden superior, además de adelantar las próximas clases. |
