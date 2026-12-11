# Lecture 11 – Semantic Parsing

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 11 de 15 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=C5bdflsg7rs)

## Resumen

La clase presenta el semantic parsing como una forma de mapear oraciones en representaciones formales y precisas del significado, y muestra por qué el problema es difícil. Repasa desafíos lingüísticos como la ambigüedad de alcance y los adjetivos anafóricos, y luego sistemas históricos como SHRDLU y CHAT-80. Por último, describe el enfoque estándar con gramáticas CFG, semantic attachments, modelos log-linear entrenados con EM, anotadores y aprendizaje desde denotaciones, implementado en SippyCup.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** semantic parsing, gramática libre de contexto (CFG) con semantic attachments, ambigüedad de alcance (scope ambiguity), adjetivos anafóricos vs intersectivos, parsing bottom-up con CYK, beam search, modelo log-linear de scoring, algoritmo EM con variables latentes, anotadores de frases (phrase annotators), grammar induction, aprendizaje desde denotaciones, SHRDLU y CHAT-80

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=C5bdflsg7rs) | **Introducción y relevancia industrial del semantic parsing** | El profesor presenta el tema como central para Google, Apple, Amazon y Microsoft, y anticipa que combina lingüística y lógica. |
| [01:10](https://www.youtube.com/watch?v=C5bdflsg7rs&t=70s) | **Recursos del curso: SippyCup, codebooks y papers** | Se mencionan los cuatro codebooks de SippyCup, screencasts de Chris y el paper de 2015 con Percy Liang para profundizar. |
| [01:41](https://www.youtube.com/watch?v=C5bdflsg7rs&t=101s) | **Motivación: límites del NLU actual** | Los vectores de significado, el análisis de sentimiento y la extracción de relaciones capturan solo fragmentos del significado, sin representaciones completas de oraciones. |
| [03:18](https://www.youtube.com/watch?v=C5bdflsg7rs&t=198s) | **Puzzles de lógica del LSAT como problemas CSP** | Se analiza por qué estos puzzles son difíciles para humanos (el razonamiento) y para computadoras (traducir el lenguaje a lógica formal). |
| [05:27](https://www.youtube.com/watch?v=C5bdflsg7rs&t=327s) | **Adjetivos anafóricos como same y different** | Se compara same con adjetivos intersectivos como red o large, mostrando que sintácticamente son iguales pero semánticamente se comportan distinto. |
| [09:12](https://www.youtube.com/watch?v=C5bdflsg7rs&t=552s) | **Ambigüedad de alcance y lecturas del puzzle** | Con el chiste de Groucho Marx y el ejemplo de no more than three sculptures se muestran varias lecturas posibles y sus consecuencias lógicas distintas. |
| [16:11](https://www.youtube.com/watch?v=C5bdflsg7rs&t=971s) | **Sentido común y límites del puzzle LSAT** | Una escultura no puede estar en dos salas a la vez, conocimiento que el sistema necesita y que los humanos aplican sin pensar, y el problema sigue sin resolverse. |
| [17:47](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1067s) | **Desafíos en un sistema de agendamiento de viajes** | Se discuten ambigüedades, correferencias, fechas mal calculadas y información irrelevante en pedidos de viaje reales. |
| [21:06](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1266s) | **SHRDLU y el mundo de bloques de Winograd** | Se describe este sistema de los años 70, que parsea, traduce a lógica y ejecuta acciones en un mundo de bloques acotado. |
| [22:43](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1363s) | **CHAT-80: interfaz geográfica con reglas a mano** | Se muestran preguntas que el sistema responde y sus limitaciones de dominio y de formulación, como no entender distancias o sinónimos. |
| [27:57](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1677s) | **Sistemas clásicos frente a sistemas modernos** | Se contrasta la precisión y el dominio estrecho de los sistemas antiguos con la robustez amplia y la comprensión difusa de los actuales. |
| [29:33](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1773s) | **Aplicaciones que requieren parsing semántico** | Se mencionan consultas a bases de datos para análisis de políticas, preguntas de trivia y comandos de voz que necesitan mapas y rutas. |
| [31:40](https://www.youtube.com/watch?v=C5bdflsg7rs&t=1900s) | **Objetivo del semantic parsing y tipos de representación** | Se define el objetivo de mapear entradas a representaciones estructuradas, desde SQL hasta intents parametrizados como viajes en tren a San Francisco. |
| [33:45](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2025s) | **SippyCup y los cinco pilares del enfoque** | Se presentan las unidades del curso y los componentes: CFG, semantic attachments, modelo log-linear, anotadores y grammar induction. |
| [36:29](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2189s) | **Gramática sintáctica con terminales y no terminales** | Se explica la parte sintáctica de la CFG, con símbolos $ROOT, elementos opcionales y ejemplos de consultas de ruta. |
| [39:46](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2386s) | **Parsing con CYK y programación dinámica** | Se explica cómo binarizar la gramática y recorrer todos los spans de abajo hacia arriba para generar los posibles parses. |
| [41:54](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2514s) | **Semantic attachments y construcción composicional** | Se muestra cómo cada regla sintáctica tiene un programa que combina las semánticas de sus hijos, en la línea de Montague. |
| [45:07](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2707s) | **Anotadores de frases para entidades y fechas** | Se explican anotadores externos (Freebase, contactos y fechas) que generan hipótesis con score de confianza antes del parsing sintáctico. |
| [49:23](https://www.youtube.com/watch?v=C5bdflsg7rs&t=2963s) | **Parsing bottom-up frente a top-down y beam search** | Se justifica por qué el bottom-up es más eficiente y cómo el beam search poda los parses más prometedores para manejar la ambigüedad. |
| [51:31](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3091s) | **Ambigüedad sintáctica y semántica: mission bicycle** | Un mismo input admite dos parses, con Mission como destino o Mission Bicycle como tienda, y eso exige un criterio de scoring. |
| [53:07](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3187s) | **Modelo log-linear de scoring y features** | Se define el score como producto punto entre features y pesos theta, con softmax para obtener probabilidades sobre derivaciones. |
| [56:22](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3382s) | **Entrenamiento con EM y variables latentes** | Se explica que los parses correctos son latentes, y que el EM alterna entre parsear con n-best en el E-step y ajustar pesos en el M-step. |
| [59:09](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3549s) | **Inducción de gramáticas: manual y automática** | Se contrasta escribir la gramática a mano en dominios chicos con generar todas las reglas posibles y aprender sus pesos, con su explosión combinatoria. |
| [1:02:29](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3749s) | **Datos de entrenamiento y aprendizaje desde denotaciones** | Anotar formas lógicas es caro, así que se propone aprender de respuestas como Juneau, ejecutando la semántica para obtener la denotación. |
| [1:06:17](https://www.youtube.com/watch?v=C5bdflsg7rs&t=3977s) | **Recap de los componentes del enfoque** | El profesor resume CFG con semantic attachments, modelos log-linear, anotadores, grammar induction y la necesidad de mucho dato. |
