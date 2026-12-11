# Lecture 2 - Given a Model of the World

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 2 de 15 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=E3f2Camj0Is)

## Resumen

Segunda clase de CS234 (Stanford, invierno 2019) sobre cómo tomar decisiones cuando se conoce el modelo del mundo. Se parte de procesos de Markov y procesos de recompensa de Markov, se evalúan políticas por simulación, análisis matricial y programación dinámica, y se llega a los Markov Decision Processes con control óptimo mediante policy iteration y value iteration, cerrando con la propiedad de contracción del operador de Bellman.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Política (mapeo de estados a acciones), Propiedad de Markov, Matriz de transición, Retorno descontado y factor de descuento, Ecuación de Bellman, Evaluación de políticas, Función Q (valor estado-acción), Policy iteration, Value iteration, Operador de Bellman como contracción, Política óptima determinista y estacionaria

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=E3f2Camj0Is) | **Repaso de modelo, valor y política** | Se recuerdan los conceptos de modelo, función de valor y política, y la idea de planificación con retrasos en las consecuencias. |
| [01:38](https://www.youtube.com/watch?v=E3f2Camj0Is&t=98s) | **Objetivo: planificación con modelo conocido** | Se plantea que la clase trata de decidir qué hacer cuando se conoce el modelo del mundo, sin aprendizaje, y se introduce el paso de Markov Process a Markov Decision Process. |
| [03:11](https://www.youtube.com/watch?v=E3f2Camj0Is&t=191s) | **Propiedad de Markov y estado suficiente** | Se explica que el estado es un estadístico suficiente del historial, de modo que el futuro es independiente del pasado dado el presente. |
| [05:26](https://www.youtube.com/watch?v=E3f2Camj0Is&t=326s) | **Cadenas de Markov y matriz de transición** | Se define un proceso de Markov sin acciones ni recompensas y se usa el ejemplo del Mars Rover para leer y multiplicar la matriz de transición. |
| [12:50](https://www.youtube.com/watch?v=E3f2Camj0Is&t=770s) | **Procesos de recompensa de Markov y retorno** | Se agregan recompensas y factor de descuento, se define el horizonte y el retorno descontado, y se discute la intuición del factor gamma. |
| [20:17](https://www.youtube.com/watch?v=E3f2Camj0Is&t=1217s) | **Estimación del valor por simulación** | Se muestra cómo estimar la función de valor haciendo rollouts y promediando retornos, con error del orden de 1/raíz(N), sin usar la estructura de Markov. |
| [22:22](https://www.youtube.com/watch?v=E3f2Camj0Is&t=1342s) | **Descomposición de Bellman y solución analítica** | Se aprovecha la propiedad de Markov para escribir V = R + gamma P V y resolverlo en forma matricial con la inversa, discutiendo su costo. |
| [27:15](https://www.youtube.com/watch?v=E3f2Camj0Is&t=1635s) | **Evaluación iterativa por programación dinámica** | Se presenta el algoritmo iterativo con backups de Bellman desde V = 0, con costo \|S\|^2 por iteración, y se hace un ejercicio de backup en el Mars Rover. |
| [28:50](https://www.youtube.com/watch?v=E3f2Camj0Is&t=1730s) | **Markov Decision Process: acciones y dinámica** | Se define el MDP como tupla con dinámica y recompensa dependientes de la acción, se justifica la estocasticidad del modelo y se separan políticas deterministas y estocásticas. |
| [31:03](https://www.youtube.com/watch?v=E3f2Camj0Is&t=1863s) | **Políticas en el Mars Rover MDP y MRP inducido** | Se muestran las matrices de transición para las acciones a1 y a2, y que una política fija induce un proceso de recompensa de Markov, lo que permite reutilizar las técnicas de evaluación. |
| [35:24](https://www.youtube.com/watch?v=E3f2Camj0Is&t=2124s) | **Ejercicio de backup de Bellman en el Mars Rover** | Se resuelve con el grupo el valor de la política con gamma 0 y luego un backup de V_2 en el estado s6, mostrando cómo la información de la recompensa en s7 se propaga hacia atrás. |
| [42:22](https://www.youtube.com/watch?v=E3f2Camj0Is&t=2542s) | **Control óptimo y cantidad de políticas** | Se pasa de evaluar políticas a buscar la óptima, se establece que existe una función de valor óptima única y que la política óptima es determinista y estacionaria, y se cuentan las políticas como A elevado a S. |
| [49:16](https://www.youtube.com/watch?v=E3f2Camj0Is&t=2956s) | **Policy iteration: evaluación y mejora de política** | Se describe policy iteration como ciclo de evaluar la política actual y mejorarla con argmax sobre la función Q, comparándolo con la enumeración exhaustiva. |
| [55:43](https://www.youtube.com/watch?v=E3f2Camj0Is&t=3343s) | **Mejora monotónica y convergencia de policy iteration** | Se demuestra que la nueva política es al menos tan buena como la anterior en todos los estados, y que el proceso converge en a lo sumo A^S iteraciones porque una política no se repite. |
| [1:05:26](https://www.youtube.com/watch?v=E3f2Camj0Is&t=3926s) | **Value iteration con horizonte finito creciente** | Se presenta value iteration como búsqueda del valor óptimo para k pasos, con backups de Bellman con max desde V = 0, y se contrasta con policy iteration. |
| [1:10:43](https://www.youtube.com/watch?v=E3f2Camj0Is&t=4243s) | **Operador de Bellman como contracción** | Se define contracción, se prueba que el backup de Bellman es contractivo cuando gamma es menor que uno, lo que garantiza un único punto fijo y la convergencia de value iteration. |
