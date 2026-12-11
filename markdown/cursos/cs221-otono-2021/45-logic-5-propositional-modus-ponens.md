# Logic 5 - Propositional Modus Ponens

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 45 de 60 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=6bj4z2mt1KE)

## Resumen

La clase presenta las cláusulas de Horn en lógica proposicional y muestra que el modus ponens generalizado es sound y complete sobre ese subconjunto de fórmulas. Con eso, verificar si una base de conocimiento entaila un símbolo se reduce a derivarlo sintácticamente, sin hacer model checking. Cierra adelantando que la próxima clase verá resolución como una regla de inferencia más poderosa.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** modus ponens, soundness, completitud (completeness), cláusula definida (definite clause), goal clause, cláusula de Horn, modus ponens generalizado, derivación vs. entailment, model checking, operaciones ask y tell, lógica proposicional, resolución

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6bj4z2mt1KE) | **Repaso de soundness y completitud de modus ponens** | Se introduce el objetivo del módulo y se recuerda que modus ponens es sound pero no complete en general. |
| [00:38](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=38s) | **Definiciones de definite clause y goal clause** | Se define la cláusula definida como p1 ∧ ... ∧ pk ⇒ q (incluyendo k=0) y la goal clause como p1 ∧ ... ∧ pk ⇒ false, con ejemplos de qué sí y qué no es cada una. |
| [02:45](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=165s) | **Cláusulas de Horn y modus ponens generalizado** | Se define la cláusula de Horn como definida o goal, se muestra que una goal clause equivale a una disyunción de negaciones y se generaliza la regla de modus ponens a k premisas. |
| [04:18](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=258s) | **Completitud de modus ponens y equivalencia derivación-entailment** | Se enuncia el teorema de completitud para bases de conocimiento con solo cláusulas de Horn y se explica que preguntar por entailment puede responderse derivando sintácticamente. |
| [05:52](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=352s) | **Ejemplo de derivación de tráfico con modus ponens** | Con una base de conocimiento de lluvia, día hábil y reglas de consecuencia, se deriva paso a paso que hay tráfico y se concluye que la base lo entaila. |
| [06:54](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=414s) | **Resumen: sintaxis, semántica y derivación** | Se repasa el recorrido de fórmulas, modelos y model checking, y cómo una regla sound y complete permite reemplazarlos por derivación. |
| [07:57](https://www.youtube.com/watch?v=6bj4z2mt1KE&t=477s) | **Adelanto de resolución como regla de inferencia** | Se anuncia que el próximo módulo verá resolución, una regla más avanzada que logra soundness y completitud sin restringir las fórmulas. |
