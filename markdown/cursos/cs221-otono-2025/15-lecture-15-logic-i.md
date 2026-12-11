# Lecture 15: Logic I

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 15 de 20 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q7V13XriJEc)

## Resumen

Introducción a la lógica proposicional como lenguaje para representar conocimiento y razonar. Se definen sintaxis, semántica (modelos, interpretación, knowledge base), entailment/contradicción/contingencia, las operaciones ask y tell, la relación con redes bayesianas y satisfiability, y finalmente las inference rules con soundness y completeness.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** propositional logic, syntax vs semantics, modelo (world), interpretation function, knowledge base, entailment, contradiction, contingency, ask y tell, satisfiability (SAT), modus ponens, soundness y completeness

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q7V13XriJEc) | **Motivación: la lógica como lenguaje** | Se introduce el razonamiento lógico frente a la búsqueda y el razonamiento probabilístico, con el ejemplo algebraico de A+B=10, y por qué estudiar lógica pese a la historia de la IA. |
| [03:42](https://www.youtube.com/watch?v=Q7V13XriJEc&t=222s) | **Lenguaje natural vs lenguajes formales** | Se muestra que el lenguaje natural es ambiguo (el ejemplo del penny y la paz mundial) y se presentan los tres ingredientes de una lógica: syntax, semantics e inference rules. |
| [06:51](https://www.youtube.com/watch?v=Q7V13XriJEc&t=411s) | **Syntax versus semantics** | Se distingue qué expresiones son válidas de qué significan, con ejemplos como 2+3 vs 3+2 y la división en Python 2.7 vs Python 3. |
| [08:25](https://www.youtube.com/watch?v=Q7V13XriJEc&t=505s) | **Sintaxis de la lógica proposicional** | Se definen los propositional symbols y los conectivos (not, and, or, implies, equivalencia) para construir fórmulas recursivamente. |
| [12:06](https://www.youtube.com/watch?v=Q7V13XriJEc&t=726s) | **Modelos y función de interpretación** | Un modelo es una asignación de valores de verdad a los símbolos, y la interpretation function evalúa recursivamente una fórmula contra un modelo, con ejemplo en código. |
| [20:43](https://www.youtube.com/watch?v=Q7V13XriJEc&t=1243s) | **Models de una fórmula y knowledge base** | La semántica de una fórmula es el conjunto de modelos que la satisfacen; una knowledge base es un conjunto de fórmulas cuyo conjunto de modelos se achica al agregar hechos. |
| [31:05](https://www.youtube.com/watch?v=Q7V13XriJEc&t=1865s) | **Entailment, contradicción y contingencia** | Según cuánto se achica el conjunto de modelos al agregar una fórmula a la KB, hay tres casos: entailment, contradiction o contingency. |
| [39:04](https://www.youtube.com/watch?v=Q7V13XriJEc&t=2344s) | **Operaciones ask y tell** | Se implementan consultas y agregado de información a la KB mapeando los tres casos a respuestas (yes/no/I don't know; already knew/don't buy/learned something). |
| [48:10](https://www.youtube.com/watch?v=Q7V13XriJEc&t=2890s) | **Preguntas: contradicciones y monotonicidad** | Se discute qué hacer cuando la KB contradice nueva información, la naturaleza monotónica de la lógica y por qué ask y tell son operaciones separadas. |
| [51:18](https://www.youtube.com/watch?v=Q7V13XriJEc&t=3078s) | **Conexión con redes bayesianas** | Se mapean variables aleatorias a símbolos proposicionales y evidencia/query a KB/fórmula, destacando que la lógica admite queries más expresivas y las probabilidades generalizan el sí/no. |
| [57:12](https://www.youtube.com/watch?v=Q7V13XriJEc&t=3432s) | **Satisfiability y model checking** | Se reducen entailment, contradicción y contingencia a una o dos llamadas a un SAT solver, usando Z3 y comentando que SAT es NP-completo pero muy optimizado en la práctica. |
| [1:03:38](https://www.youtube.com/watch?v=Q7V13XriJEc&t=3818s) | **Inference rules y modus ponens** | Se presentan reglas de inferencia que operan sobre la sintaxis, el algoritmo que las aplica iterativamente a la KB y el ejemplo rain, wet, slippery. |
| [1:08:25](https://www.youtube.com/watch?v=Q7V13XriJEc&t=4105s) | **Soundness y completeness** | Con la analogía del vaso se relacionan derivación sintáctica y entailment semántico, se verifica que modus ponens es sound y que la inferencia inversa no lo es, y se resume la clase. |
