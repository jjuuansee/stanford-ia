# Logic 8 - First Order Modus Ponens

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 48 de 60 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=mndzhfBpyUw)

## Resumen

La clase explica cómo extender el modus ponens a la lógica de primer orden cuando la base de conocimiento solo tiene Horn clauses. Muestra por qué la versión proposicional no alcanza y presenta substitution y unification como herramientas para hacerlo funcionar. Cierra con la complejidad, la completitud y la semi-decidibilidad del método, y anticipa la resolución.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Modus ponens en primer orden, Horn clauses, Cláusulas definidas, Cuantificadores universales, Propositionalization, Substitution, Unification, Unificador más general, Términos (constantes, variables, funciones), Forward inference, Completitud, Semi-decidibilidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mndzhfBpyUw) | **Introducción: inference rules y modus ponens en primer orden** | Se presenta el objetivo de la clase, que es llevar modus ponens a lógica de primer orden restringida a Horn clauses, y el rol de las reglas de inferencia como manipulación sintáctica. |
| [01:07](https://www.youtube.com/watch?v=mndzhfBpyUw&t=67s) | **Cláusulas definidas en lógica de primer orden** | Se extiende la idea de cláusula definida proposicional a primer orden con variables y cuantificadores, y se muestra cómo propositionalizar un ejemplo con valores concretos. |
| [03:40](https://www.youtube.com/watch?v=mndzhfBpyUw&t=220s) | **Por qué el modus ponens ingenuo no funciona** | Se muestra con un ejemplo de P de alice y P de x que la regla directa no puede aplicarse porque las reglas de inferencia solo emparejan símbolos y no conocen el significado. |
| [05:13](https://www.youtube.com/watch?v=mndzhfBpyUw&t=313s) | **Substitution y unification** | Se definen la substitution de variables por términos y la unification, que devuelve el unificador más general o fail, con varios ejemplos. |
| [09:24](https://www.youtube.com/watch?v=mndzhfBpyUw&t=564s) | **Modus ponens generalizado con unificación** | Se reformula modus ponens usando unificación de los premisas con las instancias y se aplica un ejemplo de alice, cs221 y mdp para derivar alice knows mdp. |
| [11:59](https://www.youtube.com/watch?v=mndzhfBpyUw&t=719s) | **Complejidad de modus ponens con funciones** | Sin funciones, la cantidad de átomos generados está acotada por constantes elevadas a la aridad, pero con funciones como sum el número de fórmulas se vuelve infinito. |
| [14:05](https://www.youtube.com/watch?v=mndzhfBpyUw&t=845s) | **Completitud y semi-decidibilidad de la inferencia** | Se explica que modus ponens es completo para Horn clauses de primer orden y semi-decidible: si la base entails f se llega en tiempo finito, pero no hay garantía de terminar si no lo hace, y se anticipa la resolución en el próximo módulo. |
