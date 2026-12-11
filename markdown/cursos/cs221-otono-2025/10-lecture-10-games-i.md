# Lecture 10: Games I

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 10 de 20 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=SMOD_GiRzb8)

## Resumen

Clase sobre juegos de dos jugadores y suma cero, que completa los modelos de espacio de estados tras búsqueda y MDPs. Se definen los juegos formalmente, se derivan las recurrencias de game evaluation, expectimax, minimax y expectiminimax, y se muestran dos formas de acelerar minimax: alpha-beta pruning (exacto) y evaluation functions con depth-limited search (aproximado).

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** game tree, juegos de suma cero, game evaluation, expectimax, minimax, perfect play, expectiminimax, alpha-beta pruning, branch and bound, orden de los sucesores, evaluation function, depth-limited search

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SMOD_GiRzb8) | **Juego de las tres bins y el oponente** | Se plantea un juego donde se elige una bin y el oponente elige el número, para mostrar que la estrategia depende de lo que haga el oponente, a diferencia de los MDPs. |
| [02:40](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=160s) | **Roadmap y game tree** | Se presenta el plan de la clase y se dibuja el game tree, con rollouts de raíz a hoja y nodos controlados por agente u oponente. |
| [04:00](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=240s) | **Definición formal de un juego de suma cero** | Se formalizan juegos de dos jugadores y suma cero con start state, is end, player y successors, utilidad solo al final y políticas por jugador. |
| [09:00](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=540s) | **Ejemplo: el halving game** | Se introduce un segundo juego donde agente y oponente alternan decrementando o dividiendo a la mitad un número, y gana quien llega a cero. |
| [10:50](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=650s) | **Game evaluation con políticas fijas** | Se define el valor de un juego como utilidad esperada, se simula con Monte Carlo y se calcula exacto con una recurrencia en tiempo exponencial, análogo a policy evaluation. |
| [20:30](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=1230s) | **Expectimax contra oponente fijo** | Se reemplaza la suma por un max en los nodos del agente para hallar la política óptima frente a un oponente conocido, análogo a value iteration. |
| [25:30](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=1530s) | **Principio minimax y su implementación** | Se asume un oponente adversarial que minimiza la utilidad, se deriva la recurrencia con max y min y se muestra en código y en el game tree. |
| [29:30](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=1770s) | **Minimax en el halving game y juegos resueltos** | El agente minimax le gana siempre a una política aleatoria, se interpretan los valores 1 y -1 y se distingue entre juegos resueltos fuerte, débil y no resueltos como ajedrez y go. |
| [35:00](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=2100s) | **Relaciones entre políticas minimax y expectimax** | Se prueban desigualdades entre los valores de pi max, pi min y expectimax frente a un oponente fijo, y que minimax es una cota inferior contra cualquier oponente. |
| [46:30](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=2790s) | **Expectiminimax y extensiones del modelo** | Se agrega un nodo de azar (la moneda) con tres casos recursivos, y se discuten variantes como más jugadores, y límites como información imperfecta, juegos no suma cero y simultáneos. |
| [52:00](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=3120s) | **Alpha-beta pruning: idea y branch and bound** | Se motiva podar subárboles usando intervalos de valores posibles, con cotas inferiores (alpha) en nodos max y superiores (beta) en nodos min. |
| [58:20](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=3500s) | **Ejemplo en pizarra y orden de sucesores** | Se recorre un árbol aplicando alpha-beta, se responde por qué no aplica directo a expectimax y se explica cómo el orden de los hijos determina cuánto se poda. |
| [1:06:30](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=3990s) | **Evaluation functions y depth-limited search** | Se usa una evaluation function (ej. ajedrez con material y movilidad) para estimar un estado y cortar la búsqueda a cierta profundidad, de forma aproximada. |
| [1:11:50](https://www.youtube.com/watch?v=SMOD_GiRzb8&t=4310s) | **Cierre y conexión con aprendizaje** | Se resume la clase y se adelanta que la evaluation function puede aprenderse, análoga a los Q values, con TD learning en la próxima clase. |
