# Logic 1 - Overview: Logic Based Models

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 41 de 60 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=oM5LUGPO7Zk)

## Resumen

La clase introduce la semana sobre modelos basados en lógica, como siguiente paso después de los modelos de estados y de variables. Explica por qué la lógica ofrece expresividad y capacidad de razonamiento, cuáles son sus limitaciones históricas, y los tres ingredientes del lenguaje lógico: sintaxis, semántica y reglas de inferencia. Cierra con los tipos de lógica que se verán (propositional logic y first order logic) y la hoja de ruta de los módulos.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** propositional logic, first order logic, sintaxis vs. semántica, modelos (models), reglas de inferencia, modus ponens, resolución, Horn clauses, base de conocimiento, expresividad vs. eficiencia computacional, limitaciones de la lógica: incertidumbre y rigidez, lenguaje natural como medio ambiguo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=oM5LUGPO7Zk) | **Pregunta motivadora: sistema de ecuaciones y lógica** | Se plantea un sistema de dos ecuaciones que se resuelve por álgebra y se compara con backtracking sobre un factor graph, para motivar la inferencia lógica. |
| [01:41](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=101s) | **Recorrido del curso y paradigmas de modelado** | Se repasa la progresión del curso (reflex, state, variable, logic) y el paradigma de aprendizaje, modelado e inferencia. |
| [02:44](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=164s) | **Modelos de estados, variables e inferencia** | Se revisan los problemas de búsqueda, MDPs, juegos, CSPs y redes bayesianas como ejemplos de preguntas de inferencia. |
| [04:16](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=256s) | **Lógica en IA: alcance histórico y limitaciones** | Se presentan los tipos de lógica que se verán y el auge de la lógica en IA antes de 1990, junto con sus dos problemas: el determinismo y la rigidez frente a los datos. |
| [06:26](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=386s) | **Expresividad de la lógica y asistente personal** | Se destaca la representación compacta de la lógica y se presenta el ejemplo de un asistente personal que razona sobre una base de conocimiento para responder preguntas. |
| [10:33](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=633s) | **Lenguaje natural frente a lenguajes formales** | Se discute por qué el lenguaje natural es rico pero ambiguo, y se propone usar lenguajes lógicos formales que siguen siendo declarativos y cercanos al lenguaje natural. |
| [13:43](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=823s) | **Sintaxis, semántica y reglas de inferencia** | Se definen los tres ingredientes de la lógica, con ejemplos de 2+3 y 3/2 en Python, y el diagrama que conecta fórmulas (syntax) con modelos (semantics). |
| [18:53](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=1133s) | **Tipos de lógica y tradeoff de expresividad** | Se ordenan los tipos de lógica por expresividad (propositional con Horn clauses, first order logic, otros) y se señala que más expresividad implica menos eficiencia computacional. |
| [20:29](https://www.youtube.com/watch?v=oM5LUGPO7Zk&t=1229s) | **Hoja de ruta de los módulos de lógica** | Se presenta el orden de los módulos (propositional logic, modus ponens, resolución, first order logic, resolución opcional) y se aclara que el aprendizaje de lógica queda fuera del curso. |
