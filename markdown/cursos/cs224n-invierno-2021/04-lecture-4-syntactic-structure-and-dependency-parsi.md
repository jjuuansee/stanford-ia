# Lecture 4 - Syntactic Structure and Dependency Parsing

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 4 de 23 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=PSGIodTN3KE)

## Resumen

Clase de Christopher Manning sobre estructura sintáctica del lenguaje. Explica por qué las oraciones son ambiguas, compara gramáticas de constituyentes y de dependencias (con Universal Dependencies) y muestra cómo construir un parser basado en transiciones, con clasificadores greedy y evaluación con UAS y LAS. Anticipa la versión neuronal del parser para el assignment 3.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** dependency grammar, constituency grammar, context-free grammar, Universal Dependencies, treebank, ambigüedad de attachment preposicional, projectivity, transition-based parsing, arc-standard (shift/reduce), parser greedy y beam search, unlabeled attachment score (UAS), labeled attachment score (LAS)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PSGIodTN3KE) | **Plan de la clase y anuncios del curso** | Se presenta el programa del día y se dan avisos sobre assignments 2 y 3, el tutorial de PyTorch y los proyectos finales. |
| [02:48](https://www.youtube.com/watch?v=PSGIodTN3KE&t=168s) | **Partes del discurso y gramáticas de constituyentes** | Se introducen part of speech, determiners y frases anidadas, y se escribe a mano una gramática context-free con su lexicón. |
| [15:41](https://www.youtube.com/watch?v=PSGIodTN3KE&t=941s) | **Dependency grammar y Universal Dependencies** | Se explica que cada palabra modifica a un head mediante arcos, y cómo Universal Dependencies trata las preposiciones como case markers. |
| [20:37](https://www.youtube.com/watch?v=PSGIodTN3KE&t=1237s) | **Por qué importa la estructura sintáctica** | Se argumenta que el oyente debe reconstruir qué palabras modifican a cuáles para interpretar el significado, y que lo mismo vale para los modelos neuronales. |
| [23:16](https://www.youtube.com/watch?v=PSGIodTN3KE&t=1396s) | **Attachment preposicional y explosión combinatoria** | Se muestran ejemplos reales de ambigüedad como 'San Jose cops kill man with knife' y se explica que el número de parses crece como los números de Catalan. |
| [34:29](https://www.youtube.com/watch?v=PSGIodTN3KE&t=2069s) | **Coordinación, alcance y modificadores ambiguos** | Se analizan ambigüedades de coordinación, de alcance de adjetivos y adverbios, y de frases verbales en titulares de prensa. |
| [41:57](https://www.youtube.com/watch?v=PSGIodTN3KE&t=2517s) | **Aplicaciones y definición formal de dependencias** | Se muestra la extracción de relaciones biomédicas a partir de patrones de dependencia y se define formalmente el árbol de dependencias (conexo, acíclico, con raíz única). |
| [45:13](https://www.youtube.com/watch?v=PSGIodTN3KE&t=2713s) | **Historia de la gramática de dependencias** | Se repasa la tradición que va desde Panini y los gramáticos árabes hasta Tesnière, Hays y el primer parser, y se aclaran las convenciones de dirección de las flechas y el nodo root. |
| [50:31](https://www.youtube.com/watch?v=PSGIodTN3KE&t=3031s) | **Treebanks: datos anotados y evaluación empírica** | Se explica por qué los treebanks reemplazaron a las gramáticas escritas a mano: son reutilizables, dan estadísticas y permiten evaluar parsers de forma rigurosa. |
| [56:48](https://www.youtube.com/watch?v=PSGIodTN3KE&t=3408s) | **Señales para predecir dependencias** | Se listan las fuentes de información para parsear: pares de palabras, distancia, material intermedio, puntuación y valencia de los heads. |
| [59:56](https://www.youtube.com/watch?v=PSGIodTN3KE&t=3596s) | **Restricciones del árbol y no proyectividad** | Se describen las restricciones de un parse válido (un solo root, sin ciclos) y por qué los arcos cruzados aparecen en inglés, por ejemplo con preposition stranding. |
| [1:04:17](https://www.youtube.com/watch?v=PSGIodTN3KE&t=3857s) | **Métodos de parsing y sistema de transiciones arc-standard** | Se mencionan métodos de programación dinámica, de grafos y de restricciones, y luego se presenta el sistema de transiciones shift/left-arc/right-arc con un ejemplo paso a paso con 'I ate the fish'. |
| [1:12:10](https://www.youtube.com/watch?v=PSGIodTN3KE&t=4330s) | **Elegir la acción: clasificador greedy y beam search** | Se propone reemplazar la exploración exhaustiva por un clasificador discriminativo que predice la siguiente acción, con parsing lineal y una variante de beam search. |
| [1:16:59](https://www.youtube.com/watch?v=PSGIodTN3KE&t=4619s) | **Features simbólicas de los parsers clásicos** | Se describen los features indicadores de la configuración de stack y buffer usados con SVM, que llegaban a millones de features dispersas. |
| [1:18:36](https://www.youtube.com/watch?v=PSGIodTN3KE&t=4716s) | **Evaluación con UAS y LAS** | Se explica cómo se comparan las dependencias predichas con las del treebank, midiendo accuracy sin etiqueta (UAS) y con etiqueta (LAS). |
| [1:20:39](https://www.youtube.com/watch?v=PSGIodTN3KE&t=4839s) | **Cierre y anticipo de la versión neuronal** | Se cierra la parte introductoria y se anuncia que la próxima clase mostrará cómo usar redes neuronales para mejorar el parser. |
