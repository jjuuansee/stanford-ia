# Lecture 5 – Dependency Parsing

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 5 de 22 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=nC9_RfjYwqA)

## Resumen

La clase introduce la estructura sintáctica de las oraciones en lenguaje natural, comparando las gramáticas de frases con las gramáticas de dependencias y mostrando por qué la ambigüedad sintáctica es un problema central. Luego explica el parsing de dependencias basado en transiciones (shift-reduce), cómo se evalúa, y cómo reemplazar los features diseñados a mano por una red neuronal con embeddings.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Gramática de dependencias, Gramática de frases (context-free grammar), Ambigüedad de PP attachment, Treebanks y Universal Dependencies, Parsing basado en transiciones (shift-reduce), Proyectividad de dependencias, Unlabeled attachment score (UAS) y labeled attachment score (LAS), Parser neuronal con embeddings de palabras, POS y etiquetas, Beam search, Clasificador softmax con cross-entropy para acciones de parsing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nC9_RfjYwqA) | **Anuncios: assignments, PyTorch y proyectos finales** | Se presenta el cambio de ritmo de la semana, se anuncian el assignment 3 (parser neuronal con PyTorch) y horarios de office hours para proyectos finales. |
| [04:22](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=262s) | **Gramáticas de frases y reglas libres de contexto** | Se explica cómo las gramáticas de frases anidan palabras en sintagmas nominales y preposicionales usando reglas de contexto libre, con ejemplos de recursividad. |
| [12:24](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=744s) | **Gramáticas de dependencias: idea intuitiva** | En lugar de categorías de frases, se representa la estructura diciendo qué palabras son argumentos o modificadores de otras, con la raíz de la oración como punto de partida. |
| [15:32](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=932s) | **Por qué la estructura sintáctica importa** | Sin saber qué palabra modifica a cuál no se puede interpretar el significado de una oración, y el lenguaje humano compone significados de forma recursiva. |
| [17:38](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=1058s) | **Ambigüedades: cop kills man with knife y whales** | Dos titulares ambiguos muestran cómo cambia el significado según qué elemento modifica a qué, con dos árboles de dependencias posibles para cada caso. |
| [23:34](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=1414s) | **PP attachment y explosión combinatoria de análisis** | Se analiza una oración del Wall Street Journal con varias frases preposicionales y se muestra que el número de análisis posibles crece como los números de Catalan. |
| [27:52](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=1672s) | **Más ambigüedades: coordinación, adjetivos y verbos** | Se revisan ejemplos como 'Fred Gregory appointed to board', 'No heart, cognitive issues', 'first hand experience' y 'mutilated body washes up', donde cambia la relación de modificación. |
| [34:58](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=2098s) | **Aplicación: extracción de interacciones proteína-proteína** | Se muestra cómo buscar patrones en el árbol de dependencias para extraer relaciones entre proteínas en textos biomédicos. |
| [36:40](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=2200s) | **Formalismo de dependencias e historia de la disciplina** | Se define la dependencia como relación binaria asimétrica (head y dependent) que forma un árbol con raíz, y se repasa la historia desde Panini hasta Tesnière y Chomsky. |
| [43:42](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=2622s) | **Treebanks y Universal Dependencies** | Se explica por qué los treebanks, anotados por humanos, reemplazaron a las gramáticas escritas a mano: son reutilizables, permiten ML y resuelven ambigüedades en contexto. |
| [49:37](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=2977s) | **Restricciones de árboles: ciclos y proyectividad** | Se describe qué palabras conviene conectar (distancia, argumentos esperados), por qué el resultado debe ser un árbol sin ciclos y qué son las dependencias no proyectivas. |
| [53:54](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=3234s) | **Parsing shift-reduce con transiciones: ejemplo 'I ate fish'** | Se recorre paso a paso el parser de transiciones con stack y buffer, usando las acciones shift, left-arc y right-arc para construir el árbol de la oración. |
| [1:00:10](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=3610s) | **Clasificador de ML para elegir acciones y parser lineal** | Nivre propuso predecir cada acción con un clasificador en lugar de buscar exhaustivamente, lo que da un parser de tiempo lineal con alta precisión. |
| [1:02:48](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=3768s) | **Features diseñados a mano y evaluación UAS/LAS** | Se explican los millones de features binarios dispersos de los parsers clásicos y cómo se mide la calidad contando arcos correctos, con y sin etiquetas. |
| [1:06:28](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=3988s) | **Motivación del parser neuronal (Chen y Manning 2014)** | Se plantea reemplazar los features dispersos por una red neuronal sobre el estado del stack y el buffer, logrando más velocidad y precisión que los parsers previos. |
| [1:10:49](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=4249s) | **Embeddings de palabras, POS y etiquetas de dependencia** | Se representan palabras, partes del discurso y etiquetas como vectores distribuidos aprendidos, y luego se concatenan para formar la capa de entrada. |
| [1:13:31](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=4411s) | **Arquitectura: capa oculta, softmax y cross-entropy** | La red tiene una capa oculta con ReLU y una salida softmax sobre las acciones, entrenada con cross-entropy contra las acciones del treebank. |
| [1:15:43](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=4543s) | **Resultados, beam search y acuerdo entre anotadores** | Se comparan resultados con trabajos previos, se mencionan mejoras de Google con redes más grandes y beam search, y se discute que los humanos no siempre coinciden en el árbol. |
| [1:18:56](https://www.youtube.com/watch?v=nC9_RfjYwqA&t=4736s) | **Trabajos posteriores y cierre de la clase** | Se mencionan parsers de Google como Parsey McParseface, que llevaron la precisión cerca del 95%, y se cierra la clase por falta de tiempo. |
