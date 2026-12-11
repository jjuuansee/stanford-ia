# Logic 7 - First Order Logic

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 47 de 60 · 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=Z-O0Q3_oTJM)

## Resumen

La clase introduce la lógica de primer orden como extensión de la lógica proposicional, que resulta engorrosa para expresar objetos, relaciones y afirmaciones sobre infinitos elementos. Se presentan la sintaxis (términos, fórmulas atómicas, conectivos y cuantificadores), cómo traducir oraciones del lenguaje natural y la semántica basada en modelos, junto con los supuestos de nombres únicos y cierre de dominio que permiten reducirla a lógica proposicional.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Lógica proposicional, Lógica de primer orden, Constantes, variables y funciones (términos), Fórmulas atómicas (predicados sobre términos), Cuantificador universal y existencial, De Morgan con cuantificadores, Traducción de every y some, Modelos como grafos, Supuesto de nombres únicos, Cierre de dominio, Proposicionalización, Modus ponens y resolución

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Z-O0Q3_oTJM) | **Límites de la lógica proposicional** | Se muestra con ejemplos (Alice y Bob, todos los estudiantes, la conjetura de Goldbach) por qué la lógica proposicional no escala ni puede expresar propiedades sobre infinitos objetos. |
| [03:13](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=193s) | **Objetos, predicados y cuantificadores como solución** | Se propone modelar el mundo con objetos y predicados sobre ellos, e introducir variables y cuantificadores, y se anuncia el plan del módulo. |
| [06:18](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=378s) | **Sintaxis: términos de primer orden** | Se definen los términos como expresiones que refieren a objetos: constantes, variables y funciones aplicadas a términos. |
| [08:24](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=504s) | **Fórmulas atómicas, conectivos y cuantificadores** | Se define la fórmula atómica como un predicado aplicado a términos y se combinan con conectivos lógicos y cuantificadores, con un resumen de la sintaxis. |
| [11:31](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=691s) | **Cuantificadores como AND y OR, De Morgan** | Se explica que el para todo equivale a una conjunción y el existe a una disyunción, lo que permite aplicar De Morgan, y que no se puede invertir el orden de cuantificadores distintos. |
| [13:08](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=788s) | **Del lenguaje natural a cuantificadores** | Se explica que every suele traducirse con para todo e implicación, y some con existe y conjunción, mostrando por qué la condición debe ir en la implicación. |
| [15:44](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=944s) | **Ejemplos de traducción a primer orden** | Se traducen a lógica de primer orden frases como 'algún curso que todos los estudiantes tomaron', 'todo par mayor que 2 es suma de dos primos' y 'si un estudiante toma un curso que cubre un concepto, lo conoce'. |
| [18:50](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=1130s) | **Semántica: modelos como grafos** | Se define la semántica de primer orden mediante modelos representados como grafos, con nodos para objetos, aristas para predicados binarios y etiquetas para predicados unarios. |
| [22:01](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=1321s) | **Supuestos de nombres únicos y cierre de dominio** | Se introducen dos restricciones sobre los modelos: cada objeto tiene a lo sumo un símbolo constante y cada objeto tiene al menos uno, lo que establece una correspondencia uno a uno. |
| [24:37](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=1477s) | **Proposicionalización y su utilidad para la inferencia** | Con esos supuestos se puede reducir la lógica de primer orden a proposicional, lo que permite usar reglas de inferencia como modus ponens y resolución. |
| [25:10](https://www.youtube.com/watch?v=Z-O0Q3_oTJM&t=1510s) | **Base de conocimiento proposicionalizada** | Se muestra cómo escribir una base de conocimiento de primer orden (estudiantes, personas y creatividad) como fórmulas proposicionales equivalentes. |
