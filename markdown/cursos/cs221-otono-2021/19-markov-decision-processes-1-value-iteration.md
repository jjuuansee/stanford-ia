# Markov Decision Processes 1 - Value Iteration

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 19 de 60 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=9g32v7bK3Co)

## Resumen

La clase presenta los Markov Decision Processes (MDPs), que modelan decisiones con incertidumbre a través de estados, acciones, probabilidades de transición y recompensas. Se explica cómo evaluar una policy con policy evaluation y cómo encontrar la política óptima con value iteration, usando ejemplos como el volcán, un juego de dados y el problema del tranvía. Al final se repasan las relajaciones para construir heurísticas de A* y el structured perceptron.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Markov decision process (MDP), Policy (política como función de estado), Probabilidades de transición, Utilidad con descuento, Factor de descuento (gamma), Policy evaluation (V_pi y Q_pi), Value iteration, Política óptima (argmax de Q), Convergencia con gamma menor a 1, Relajaciones y heurísticas consistentes, Structured perceptron

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9g32v7bK3Co) | **Plan de la clase y motivación por incertidumbre** | Se presenta el plan de la clase y se muestra con ejemplos de transporte y robótica por qué el mundo incierto requiere MDPs en vez de search problems. |
| [05:21](https://www.youtube.com/watch?v=9g32v7bK3Co&t=321s) | **Ejemplo del volcán y probabilidad de resbalar** | Se analiza hasta qué probabilidad de caer al volcán conviene todavía cruzar la isla, y cómo baja el valor esperado al aumentar esa probabilidad. |
| [09:00](https://www.youtube.com/watch?v=9g32v7bK3Co&t=540s) | **Juego de dados: stay o quit como ejemplo** | Se juega una ronda voluntaria con dados donde quit da 10 seguro y stay da 4 con probabilidad de continuar, como ejemplo de la lógica de decisiones probabilísticas. |
| [13:09](https://www.youtube.com/watch?v=9g32v7bK3Co&t=789s) | **Formalización del MDP: estados, acciones y chance nodes** | Se modela el juego de dados como MDP, introduciendo los chance nodes como pares estado-acción donde la naturaleza decide la transición. |
| [19:01](https://www.youtube.com/watch?v=9g32v7bK3Co&t=1141s) | **Comparación entre search y MDP** | Se comparan los componentes de search problems (successor y costo) con los de MDPs (probabilidades de transición y recompensa) y se verifica que las probabilidades de cada par estado-acción suman 1. |
| [21:34](https://www.youtube.com/watch?v=9g32v7bK3Co&t=1294s) | **Problema del tranvía formalizado como MDP** | Se codifica el problema del tranvía con fallas probabilísticas, definiendo actions, transiciones y recompensas, y se prueban los resultados para distintos estados. |
| [28:36](https://www.youtube.com/watch?v=9g32v7bK3Co&t=1716s) | **Propiedad de Markov y definición de policy** | Se explica que la propiedad de Markov depende solo del estado actual y que una solución de un MDP es una policy, es decir, una función de estado a acción. |
| [31:17](https://www.youtube.com/watch?v=9g32v7bK3Co&t=1877s) | **Utilidad, valor esperado y factor de descuento** | Se definen la utilidad como suma descontada de recompensas sobre un camino aleatorio, el valor como su esperanza, y el rol del factor de descuento gamma en el diseño del problema. |
| [41:48](https://www.youtube.com/watch?v=9g32v7bK3Co&t=2508s) | **Policy evaluation: recurrencias de V_pi y Q_pi** | Se deducen las ecuaciones recursivas que relacionan V_pi de un estado con Q_pi de los pares estado-acción y con los valores de los estados siguientes. |
| [49:48](https://www.youtube.com/watch?v=9g32v7bK3Co&t=2988s) | **Ejemplo resuelto y policy evaluation iterativa** | Se resuelve en forma cerrada el valor 12 de la policy stay y luego se muestra el algoritmo iterativo que inicializa en cero y actualiza valores, con un criterio de convergencia por diferencia máxima. |
| [59:21](https://www.youtube.com/watch?v=9g32v7bK3Co&t=3561s) | **Value iteration: valor óptimo y política argmax** | Se pasa de evaluar una policy a buscar la óptima, definiendo V_opt como el máximo sobre acciones de Q_opt y la política óptima como el argmax de Q_opt. |
| [1:04:46](https://www.youtube.com/watch?v=9g32v7bK3Co&t=3886s) | **Implementación de value iteration en el tranvía** | Se programa value iteration sobre el problema del tranvía y se muestran cómo cambian la política y los valores al variar la probabilidad de falla del tranvía. |
| [1:11:40](https://www.youtube.com/watch?v=9g32v7bK3Co&t=4300s) | **Convergencia de value iteration y cierre de MDPs** | Se explica que value iteration converge si el grafo es acíclico o si gamma es menor a 1, y se resume lo visto sobre MDPs antes de cambiar de tema. |
| [1:14:49](https://www.youtube.com/watch?v=9g32v7bK3Co&t=4489s) | **Relajaciones de problemas para construir heurísticas** | Se repasa la clase anterior: al relajar restricciones de un search problem (por ejemplo quitando paredes) se obtiene un problema más fácil cuyo costo futuro sirve como heurística para A*. |
| [1:20:02](https://www.youtube.com/watch?v=9g32v7bK3Co&t=4802s) | **Heurísticas consistentes y trade-off con tightness** | Se muestra que el costo futuro de un problema relajado es una heurística consistente, y que hay que equilibrar cuántas restricciones quitar para que la heurística siga siendo ajustada. |
| [1:21:36](https://www.youtube.com/watch?v=9g32v7bK3Co&t=4896s) | **Structured perceptron y anuncio del proyecto** | Se aclara que el structured perceptron converge a los mismos caminos óptimos aunque no a los mismos pesos, y se cierra anunciando que el próximo día se habla del proyecto. |
