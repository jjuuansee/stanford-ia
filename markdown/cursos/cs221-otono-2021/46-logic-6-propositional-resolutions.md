# Logic 6 - Propositional Resolutions

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 46 de 60 · 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=egLAF4dFdBo)

## Resumen

La clase presenta la regla de inferencia resolution para lógica proposicional completa, a partir de las limitaciones de modus ponens y de las cláusulas de Horn. Explica cómo convertir fórmulas a conjunctive normal form, verifica la soundness de la regla con model checking y muestra cómo usarla para chequear entailment. Cierra con el análisis de complejidad exponencial y los trade-offs frente a modus ponens.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Modus ponens, Soundness y completeness, Cláusulas de Horn, Literal, Cláusula (disyunción de literales), Regla de resolución, Conjunctive normal form (CNF), Entailment, Refutación: añadir la negación de la consulta, Complejidad exponencial y NP-completo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=egLAF4dFdBo) | **Repaso de modus ponens y sus límites** | Se recuerda que modus ponens es sound pero no complete en lógica proposicional, y que restringirse a cláusulas de Horn lo vuelve completo. |
| [01:39](https://www.youtube.com/watch?v=egLAF4dFdBo&t=99s) | **Equivalencias lógicas, literales y cláusulas de Horn** | Se repasan equivalencias como la de la implicación y De Morgan, se definen literal y cláusula, y se reformula Horn como cláusula con a lo sumo un literal positivo. |
| [05:52](https://www.youtube.com/watch?v=egLAF4dFdBo&t=352s) | **Regla de resolución y ejemplo intuitivo** | Se generaliza modus ponens a cláusulas arbitrarias y se ilustra la resolución con el ejemplo de lluvia, nieve y tráfico. |
| [08:01](https://www.youtube.com/watch?v=egLAF4dFdBo&t=481s) | **Soundness de la resolución mediante models** | Se verifica con tablas de verdad que la resolución es sound, comprobando que los models de la base de conocimiento están contenidos en los de la conclusión. |
| [10:38](https://www.youtube.com/watch?v=egLAF4dFdBo&t=638s) | **Conversión de cualquier fórmula a CNF** | Se explica que toda fórmula proposicional puede escribirse como conjunción de cláusulas y se da la receta: eliminar implicaciones, empujar negaciones con De Morgan y distribuir or sobre and. |
| [14:14](https://www.youtube.com/watch?v=egLAF4dFdBo&t=854s) | **Algoritmo de resolución para chequear entailment** | Se describe cómo probar que una base de conocimiento entails una fórmula negando la consulta, pasando todo a CNF y aplicando resolución hasta derivar falso, con un ejemplo paso a paso. |
| [16:47](https://www.youtube.com/watch?v=egLAF4dFdBo&t=1007s) | **Complejidad y trade-offs de resolución vs. modus ponens** | Se compara la complejidad lineal de modus ponens con la exponencial de la resolución, relacionada con SAT NP-completo, y se discuten los compromisos entre expresividad y eficiencia. |
