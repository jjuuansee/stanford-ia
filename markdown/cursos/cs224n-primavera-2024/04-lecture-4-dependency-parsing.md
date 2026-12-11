# Lecture 4 - Dependency Parsing

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 4 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=KVKvde-_MYc)

## Resumen

La clase presenta la estructura sintáctica de las oraciones, comparando las gramáticas de constituyentes con las gramáticas de dependencias. Explica por qué la ambigüedad sintáctica complica el procesamiento del lenguaje y cómo el parsing por transiciones, primero con features simbólicas y después con redes neuronales, permite construir parsers de dependencias rápidos y precisos.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** dependency parsing, gramática de constituyentes (phrase structure), head y dependiente, ambigüedad de attachment, parsing por transiciones (shift-reduce), arcos left-arc y right-arc, proyectividad, treebank y Universal Dependencies, UAS y LAS, MLP con embeddings para parsing, beam search, parsing basado en grafos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KVKvde-_MYc) | **Logística del Assignment 2 y PyTorch** | Se presenta la parte neuronal del Assignment 2 en PyTorch, se recomienda el tutorial del viernes y se mencionan los proyectos finales. |
| [02:16](https://www.youtube.com/watch?v=KVKvde-_MYc&t=136s) | **Gramáticas de constituyentes (phrase structure)** | Se construyen reglas de context-free grammar para noun phrases y prepositional phrases, con ejemplos como the cuddly cat by the door. |
| [10:06](https://www.youtube.com/watch?v=KVKvde-_MYc&t=606s) | **Estructura de dependencias y por qué importa** | Se define la estructura de dependencias con heads y modificadores, y se explica que el lenguaje llega como flujo lineal y el oyente debe reconstruir qué modifica qué. |
| [15:24](https://www.youtube.com/watch?v=KVKvde-_MYc&t=924s) | **Ambigüedad sintáctica global del lenguaje humano** | Con titulares de diarios y frases con preposiciones encadenadas, se muestra que una oración puede tener muchas lecturas y que el número de parses crece con la series de Catalan. |
| [22:22](https://www.youtube.com/watch?v=KVKvde-_MYc&t=1342s) | **Otras ambigüedades y uso práctico de los parses** | Se analizan ambigüedades de coordinación, apposition y infinitivos, y se muestra cómo los patrones de dependencias sirven para extraer interacciones entre proteínas. |
| [29:19](https://www.youtube.com/watch?v=KVKvde-_MYc&t=1759s) | **Dependencias, relaciones gramaticales e historia de la disciplina** | Se define la gramática de dependencias con arcos tipados, se repasa la historia desde Panini y Chomsky hasta Tesnière, y se aclara la convención de la raíz artificial. |
| [38:50](https://www.youtube.com/watch?v=KVKvde-_MYc&t=2330s) | **Treebanks, datos anotados y evaluación** | Se explica por qué las reglas escritas a mano fracasaron, cómo los treebanks como Universal Dependencies permitieron aprender de datos y por qué la evaluación sistemática fue un avance clave. |
| [46:17](https://www.youtube.com/watch?v=KVKvde-_MYc&t=2777s) | **Factores de decisión y proyectividad en el parsing** | Se enumeran las pistas que usa un parser (plausibilidad de pares de palabras, distancia, valencia) y se introducen las dependencias no proyectivas, que el curso no trata. |
| [53:51](https://www.youtube.com/watch?v=KVKvde-_MYc&t=3231s) | **Parsing por transiciones: ejemplo shift-reduce con I ate fish** | Se describen el buffer, el stack y las operaciones shift, left-arc y right-arc, y se recorre paso a paso el parse de la oración I ate fish. |
| [59:03](https://www.youtube.com/watch?v=KVKvde-_MYc&t=3543s) | **Nivre y las features simbólicas del parsing** | Se presenta la idea de Nivre de parsear en tiempo lineal sin búsqueda y se muestran las limitaciones de las features simbólicas: millones de features, sparsity y costo de cómputo. |
| [1:04:24](https://www.youtube.com/watch?v=KVKvde-_MYc&t=3864s) | **Evaluación con UAS y LAS** | Se muestra cómo calcular la precisión de un parse comparando arcos (unlabeled) y arcos con etiqueta (labeled) contra el gold parse. |
| [1:06:34](https://www.youtube.com/watch?v=KVKvde-_MYc&t=3994s) | **Del parsing simbólico a redes neuronales** | Se explica que pasar a representaciones densas y compactas mejoró la velocidad y la precisión frente a los parsers basados en features simbólicas y grafos. |
| [1:09:17](https://www.youtube.com/watch?v=KVKvde-_MYc&t=4157s) | **Arquitectura del parser neuronal y Parsey McParseface** | Se describe una red con embeddings de palabras, POS y labels concatenados, una capa oculta con ReLU y softmax sobre las transiciones, y cómo Google la escaló con beam search. |
| [1:15:07](https://www.youtube.com/watch?v=KVKvde-_MYc&t=4507s) | **Graph-based parsing y cierre de la clase** | Se explica el parsing basado en grafos que puntúa todos los arcos posibles y luego busca un árbol de costo mínimo, y se cierra mencionando Stanza y el paso a los LLMs. |
