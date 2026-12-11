# Logic 4 - Inference Rules

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 44 de 60 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=RIk67yGMVv4)

## Resumen

La clase introduce las reglas de inferencia en lógica proposicional como manipulaciones puramente sintácticas sobre una base de conocimiento, y explica la relación entre derivación y entailment mediante las propiedades de soundness y completeness. Usa modus ponens como ejemplo: muestra que es sound pero no complete, y anticipa dos caminos para corregirlo (Horn clauses y resolution).

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Base de conocimiento (KB), Entailment (KB ⊨ f), Modelos de una fórmula, Reglas de inferencia, Modus ponens, Derivación (KB ⊢ f), Soundness, Completeness, Algoritmo de inferencia, Horn clauses, Resolution

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=RIk67yGMVv4&t=5s) | **De la sintaxis a la semántica: fórmulas, modelos y KB** | Se presenta el diagrama de fórmulas en la tierra de la sintaxis y sus conjuntos de modelos en la tierra de la semántica, y la idea de que una KB restringe los modelos posibles. |
| [03:49](https://www.youtube.com/watch?v=RIk67yGMVv4&t=229s) | **Idea de inferir nuevas fórmulas desde una KB** | Con el ejemplo de 'está lloviendo' y 'si llueve, está mojado', se define qué es una regla de inferencia y el objetivo de obtener una g cuyos modelos incluyan los de la KB. |
| [04:53](https://www.youtube.com/watch?v=RIk67yGMVv4&t=293s) | **Modus ponens como regla sintáctica** | Se define modus ponens (de p y p implica q se concluye q) y se explica que las reglas operan sobre la sintaxis sin considerar el significado. |
| [06:58](https://www.youtube.com/watch?v=RIk67yGMVv4&t=418s) | **Algoritmo de inferencia y noción de derivación** | Se describe el bucle del algoritmo de inferencia que agrega fórmulas hasta converger y se define que una KB deriva f si f termina agregada a la KB. |
| [09:02](https://www.youtube.com/watch?v=RIk67yGMVv4&t=542s) | **Ejemplo de derivación en cadena con modus ponens** | Usando una demo del sistema, se muestra cómo a partir de lluvia, lluvia implica mojado y mojado implica resbaloso se derivan mojado y resbaloso, pero no 'lluvia implica resbaloso'. |
| [12:09](https://www.youtube.com/watch?v=RIk67yGMVv4&t=729s) | **Relación entre entailment y derivación** | Se plantea la pregunta de si derivación y entailment son lo mismo o dependen de la regla usada, y se contrastan la visión semántica (verdad) con la sintáctica (manipulación de símbolos). |
| [13:40](https://www.youtube.com/watch?v=RIk67yGMVv4&t=820s) | **Soundness y completeness con la metáfora del vaso** | El vaso contiene las fórmulas verdaderas: soundness significa que todo lo derivado está dentro del vaso y completeness que todo lo que está dentro se deriva, así que ambas juntas dan 'toda la verdad y nada más'. |
| [17:23](https://www.youtube.com/watch?v=RIk67yGMVv4&t=1043s) | **Chequeo de soundness con modelos** | Se verifica que modus ponens es sound comparando la intersección de modelos de rain y rain implies wet con los modelos de wet, y se muestra que una regla inventada (de wet y rain implies wet inferir rain) no es sound. |
| [19:59](https://www.youtube.com/watch?v=RIk67yGMVv4&t=1199s) | **Modus ponens es sound pero no complete** | Con el ejemplo de 'lluvia o nieve implica mojado', se muestra que wet está entailed pero modus ponens no puede derivarla porque no maneja disyunciones, lo que evidencia su incompletitud. |
| [23:06](https://www.youtube.com/watch?v=RIk67yGMVv4&t=1386s) | **Dos caminos para lograr completeness** | Se proponen restringir la lógica proposicional a Horn clauses, donde modus ponens es sound y complete, o usar una regla más poderosa como resolution, que también es sound y complete; se anuncian los próximos módulos. |
