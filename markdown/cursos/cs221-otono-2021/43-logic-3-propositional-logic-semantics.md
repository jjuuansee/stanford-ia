# Logic 3 - Propositional Logic Semantics

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 43 de 60 · 38 min · [Ver en YouTube](https://www.youtube.com/watch?v=N37yIn1jX98)

## Resumen

La clase define la semántica de la lógica proposicional: un model es una asignación de valores de verdad a los símbolos proposicionales, y la función de interpretación indica si un model satisface una fórmula. A partir de eso se introducen knowledge base, las relaciones de entailment, contradicción y contingencia, y las operaciones Tell y Ask, que se conectan con satisfiability y model checking.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Model como asignación de valores de verdad, Función de interpretación, Models of f (conjunto de modelos que satisfacen f), Knowledge base (KB), Entailment, Contradicción, Contingencia, Operaciones Tell y Ask, Satisfiability (SAT), Model checking, DPLL, WalkSAT

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=N37yIn1jX98) | **Recap de sintaxis y objetivo de la semántica** | Se repasan las fórmulas proposicionales como símbolos sin significado y se plantea asignarles significado en esta clase. |
| [01:07](https://www.youtube.com/watch?v=N37yIn1jX98&t=67s) | **Definición de model en lógica proposicional** | Un model (world, W) es una asignación de valores de verdad a los símbolos, y con tres símbolos hay ocho modelos posibles. |
| [02:46](https://www.youtube.com/watch?v=N37yIn1jX98&t=166s) | **Función de interpretación entre fórmulas y modelos** | La función de interpretación toma una fórmula y un model y devuelve verdadero o falso según el model satisfaga la fórmula o no. |
| [05:26](https://www.youtube.com/watch?v=N37yIn1jX98&t=326s) | **Definición recursiva de la interpretación por conectivos** | Se define la interpretación para símbolos base y luego para negación, and, or e implicaciones, con tablas de verdad. |
| [07:30](https://www.youtube.com/watch?v=N37yIn1jX98&t=450s) | **Ejemplo de evaluación recursiva de una fórmula** | Se evalúa paso a paso la fórmula (no A and B) equivalente C con una asignación concreta, dando resultado 1. |
| [09:03](https://www.youtube.com/watch?v=N37yIn1jX98&t=543s) | **Models of f como conjunto de modelos que satisfacen f** | Models of f es el conjunto de modelos donde la interpretación de f vale 1, ilustrado con rain or wet como región sombreada. |
| [12:43](https://www.youtube.com/watch?v=N37yIn1jX98&t=763s) | **Knowledge base y su intersección de modelos** | Una KB es un conjunto de fórmulas conocidas; sus models son la intersección de los models de cada fórmula, y agregar fórmulas reduce el conjunto de modelos. |
| [17:25](https://www.youtube.com/watch?v=N37yIn1jX98&t=1045s) | **Entailment: la nueva fórmula no aporta información** | KB entails f cuando models of KB está contenido en models of f, con el ejemplo de rain and snow que entails snow. |
| [20:35](https://www.youtube.com/watch?v=N37yIn1jX98&t=1235s) | **Contradicción y su relación con entailment de la negación** | Hay contradicción cuando models of KB e models of f no se intersectan, lo que equivale a que KB entails not f. |
| [23:14](https://www.youtube.com/watch?v=N37yIn1jX98&t=1394s) | **Contingencia: la fórmula aporta información nueva** | Hay contingencia cuando la intersección es un subconjunto estricto de models of KB, como agregar snow a una KB con rain. |
| [25:54](https://www.youtube.com/watch?v=N37yIn1jX98&t=1554s) | **Operaciones Tell y Ask en un asistente virtual** | Tell responde según entailment, contradicción o contingencia, y Ask responde yes, no o I don't know según esos mismos casos. |
| [28:32](https://www.youtube.com/watch?v=N37yIn1jX98&t=1712s) | **Conexión probabilística con Bayesian networks** | Como digresión, se propone tratar la KB como distribución sobre modelos y definir la probabilidad de f dado KB como cociente de masas de modelos. |
| [31:42](https://www.youtube.com/watch?v=N37yIn1jX98&t=1902s) | **Satisfiability y reducción de Tell/Ask a dos llamadas SAT** | Se verifica si KB con not f es satisfiable y si KB con f es satisfiable, lo que permite distinguir entailment, contradicción y contingencia. |
| [34:19](https://www.youtube.com/watch?v=N37yIn1jX98&t=2059s) | **SAT como caso especial de CSP y model checking** | Los símbolos son variables y las fórmulas son restricciones, así que se resuelve SAT con algoritmos de CSP usando un ejemplo con A, B y C. |
| [36:56](https://www.youtube.com/watch?v=N37yIn1jX98&t=2216s) | **Model checking y algoritmos DPLL, WalkSAT y Z3** | Model checking busca un model que satisfaga la KB; se mencionan DPLL con backtracking y pruning, WalkSAT como búsqueda local aleatoria y el solver Z3. |
| [37:59](https://www.youtube.com/watch?v=N37yIn1jX98&t=2279s) | **Cierre y adelanto a reglas de inferencia** | Se resume que ya se tienen sintaxis y semántica, y que el próximo módulo verá qué aportan las fórmulas mediante inferencia. |
