# Constraint Satisfaction Problems (CSPs) 3 - Examples

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 25 de 60 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=Tu6BiZhMDCc)

## Resumen

La clase muestra cómo modelar problemas reales como Constraint Satisfaction Problems (CSPs) mediante variables, dominios y factores. Lo ilustra con un acertijo de LSAT, el seguimiento de un objeto con sensores ruidosos, la planificación de eventos en franjas horarias y la verificación de programas. Cierra con pautas para diseñar CSPs eficientes y con la diferencia entre la igualdad matemática y la asignación.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Constraint Satisfaction Problem (CSP), Factor graph, Variables y dominios, Factores y scope, Restricciones duras (veto con peso 0), Observation factor y transition factor, Modelado de scheduling, Verificación de programas por contraejemplo, Igualdad matemática vs. asignación, Diseño y eficiencia de CSPs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Tu6BiZhMDCc) | **Introducción: modelar problemas reales como CSP** | Se presenta la idea de traducir problemas del mundo real a CSPs, empezando por el ejemplo de LSAT. |
| [00:36](https://www.youtube.com/watch?v=Tu6BiZhMDCc&t=36s) | **Acertijo LSAT de asignación de esculturas a salas** | Se definen variables, dominios y factores para las condiciones de las esculturas y la sala 2, y se resuelve el CSP con una asignación válida. |
| [05:29](https://www.youtube.com/watch?v=Tu6BiZhMDCc&t=329s) | **Seguimiento de objetos con sensores ruidosos** | Se modela la trayectoria de un objeto como factor graph con factores de observación ruidosos y factores de transición que impiden saltos, y se halla la trayectoria de mayor peso. |
| [11:20](https://www.youtube.com/watch?v=Tu6BiZhMDCc&t=680s) | **Planificación de eventos en franjas horarias** | Se presentan dos formulaciones del mismo problema de scheduling, una desde los eventos y otra desde las franjas, con sus restricciones correspondientes. |
| [17:16](https://www.youtube.com/watch?v=Tu6BiZhMDCc&t=1036s) | **Verificación de programas con CSPs** | Se prueba que el programa foo siempre devuelve c mayor o igual a 0 buscando un contraejemplo, y se explica por qué la igualdad en el CSP es bidireccional y no una asignación. |
| [22:37](https://www.youtube.com/watch?v=Tu6BiZhMDCc&t=1357s) | **Pautas para diseñar CSPs y cierre** | Se resumen los pasos para modelar un CSP (variables, dominios, deseos en factores), las recomendaciones de eficiencia y la idea de que cada factor debe verificar una solución y no calcularla. |
