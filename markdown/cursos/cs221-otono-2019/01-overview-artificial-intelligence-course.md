# Overview Artificial Intelligence Course

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 1 de 19 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=J8Eh7RqggsU)

## Resumen

Introducción a CS221 (Stanford, otoño 2019), con un repaso histórico de la IA desde Dartmouth hasta el deep learning y una discusión sobre IA como agentes frente a IA como herramientas, con sus riesgos de robustez y sesgo. El curso propone el paradigma de modelado, inferencia y aprendizaje, y presenta la logística, la organización de los trabajos y los primeros temas técnicos: modelos de estados, lógica, programación dinámica con edit distance y optimización con mínimos cuadrados y gradient descent.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Modelado, inferencia y aprendizaje, Modelos reflex, Modelos basados en estados (búsqueda, juegos, MDPs), Constraint satisfaction problems, Redes bayesianas, Lógica proposicional e inferencia, Programación dinámica y memoización, Edit distance, Regresión por mínimos cuadrados, Gradient descent, Adversarial examples, Sesgo y fairness

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=5s) | **Bienvenida, presentación del equipo docente y CAs** | Los docentes presentan el curso y a los CAs, y cada uno comenta sus intereses de investigación. |
| [03:26](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=206s) | **Anuncios y motivación: éxitos recientes de la IA** | Se anuncian la sección semanal, la primera tarea en Gradescope y se repasan logros como AlphaGo, reconocimiento de voz y de rostros. |
| [04:59](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=299s) | **De Dartmouth a los sistemas expertos** | Se recorre el optimismo inicial de 1956, el primer AI winter por la traducción automática fallida y el auge de los sistemas expertos basados en reglas. |
| [09:43](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=583s) | **Neuronas artificiales, perceptrones y backpropagation** | Se describen el modelo de McCulloch y Pitts, la crítica de Minsky y Papert sobre el XOR, y el redescubrimiento de backpropagation que habilitó las redes multicapa. |
| [12:55](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=775s) | **Dos tradiciones: lógica y redes neuronales** | Se contrastan la tradición simbólica de McCarthy con la inspirada en neurociencia, y se plantea por qué las redes neuronales dominan juegos definidos por reglas lógicas como Go. |
| [15:03](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=903s) | **IA como agentes frente a IA como herramientas** | Se distingue la meta de recrear inteligencia humana de la de construir sistemas que ayuden a las personas, con ejemplos de aprendizaje a partir de pocos datos. |
| [19:17](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=1157s) | **Riesgos: adversarial examples, sesgos y fairness** | Se muestran ejemplos de ataques con lentes o stickers, sesgos de traducción automática y la controversia del software COMPAS con criterios de equidad incompatibles. |
| [24:48](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=1488s) | **Paradigma de modelado, inferencia y aprendizaje** | Se explica que el modelo simplifica el mundo, la inferencia responde preguntas sobre el modelo y el aprendizaje ajusta sus parámetros a partir de datos. |
| [29:42](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=1782s) | **Plan del curso y rol del machine learning** | Se presenta el recorrido de baja a alta inteligencia y se destaca que el machine learning traslada la complejidad del código a los datos, con el salto de generalización como punto clave. |
| [31:47](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=1907s) | **Modelos reflex y modelos basados en estados** | Se contrasta la respuesta inmediata de los modelos reflex con la planificación en modelos de estados, aplicada a juegos como Pac-Man y a la navegación. |
| [34:54](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=2094s) | **Modelos basados en variables: CSP y redes bayesianas** | Se explica cómo resolver Sudoku como asignación de variables bajo restricciones y cómo las redes bayesianas modelan dependencias blandas con sensores ruidosos. |
| [36:34](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=2194s) | **Preguntas sobre modelos de estados con aleatoriedad** | Se aclara por qué Sudoku puede modelarse como estados pero conviene como variables, y se discuten juegos con azar y adversarios como el backgammon. |
| [39:13](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=2353s) | **Demo de un sistema de razonamiento lógico** | Se muestra en vivo un agente que incorpora hechos y reglas en lenguaje natural y responde preguntas deduciendo consecuencias, como el estado del clima o la felicidad de una persona. |
| [42:58](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=2578s) | **Prerrequisitos, tareas, examen y proyecto final** | Se detallan los requisitos de programación, matemática y probabilidad, las ocho tareas con autograder, el examen escrito de resolución de problemas y el proyecto en grupos de tres con hitos. |
| [48:14](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=2894s) | **Honor code, colaboración y políticas de entrega** | Se establece que las tareas deben hacerse de forma individual sin ver código ajeno ni publicarlo en GitHub, que se usa MOSS para detectar copias y que hay días de atraso limitados. |
| [50:52](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=3052s) | **Optimización discreta y continua** | Se distinguen la optimización sobre objetos discretos, como caminos mínimos con programación dinámica, de la optimización sobre vectores reales, base del entrenamiento con gradient descent. |
| [53:01](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=3181s) | **Edit distance: planteo y recurrencia** | Se define la distancia de edición entre dos strings, se reduce el problema recorriendo desde el final y se formula la recurrencia con sustitución, inserción y borrado. |
| [1:06:50](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=4010s) | **Implementación recursiva de edit distance** | Se codifica la recurrencia con casos base y se muestra que la versión sin caché es exponencial en el largo de los strings. |
| [1:16:53](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=4613s) | **Memoización y programación dinámica** | Se agrega un caché en diccionario para evitar subproblemas repetidos, lo que transforma el costo de contar caminos al costo de contar nodos. |
| [1:17:28](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=4648s) | **Regresión por mínimos cuadrados** | Se define el error cuadrático de un ajuste lineal que pasa por el origen y se plantea la función objetivo a minimizar sobre todos los puntos de entrenamiento. |
| [1:20:44](https://www.youtube.com/watch?v=J8Eh7RqggsU&t=4844s) | **Gradient descent implementado en Python** | Se deriva el gradiente de la función de error, se implementa el descenso iterativo con un tamaño de paso y se verifica que converge al peso óptimo 0.8. |
