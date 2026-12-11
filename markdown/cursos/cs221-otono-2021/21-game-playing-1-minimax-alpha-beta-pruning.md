# Game Playing 1 - Minimax, Alpha-beta Pruning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 21 de 60 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=3pU-Hrz_xy4)

## Resumen

Clase de CS221 sobre juegos de dos jugadores con turnos y suma cero. Se formaliza el juego como árbol, se comparan las políticas expectimax y minimax, y se extiende el modelo a nodos de azar (expectiminimax). Cierra con dos formas de hacer la búsqueda más rápida: funciones de evaluación y alpha-beta pruning.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Juegos de suma cero de dos jugadores, Game tree, Utilidad solo en estados terminales, Política determinística y estocástica, Expectimax, Minimax, Expectiminimax (nodos de azar), Complejidad O(b^2d) y límite de profundidad, Función de evaluación, Alpha-beta pruning, Orden de los nodos en la poda

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3pU-Hrz_xy4) | **Anuncios del curso: accommodations y proyectos** | Se recuerda la fecha límite del 31 de octubre para accommodations de OAE y la entrega de las project proposals del jueves. |
| [00:34](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=34s) | **Juegos frente a agentes estocásticos y plan de la clase** | Se contrasta jugar contra la naturaleza (MDPs) con jugar contra otro agente inteligente, y se presenta el plan: expectimax, minimax, evaluación y alpha-beta. |
| [01:38](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=98s) | **Ejemplo de los tres baldes y supuestos sobre el oponente** | Con tres baldes de números, se muestra que la elección cambia según si se asume un oponente adversarial, aleatorio o si se promedian los valores. |
| [04:13](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=253s) | **Game tree y juegos de suma cero de dos jugadores** | Se define el game tree como un search tree con nodos de decisión por jugador, y se fija el marco de juegos de turnos, observación completa y suma cero. |
| [06:19](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=379s) | **Componentes formales del juego y utilidad al final** | Se definen start state, actions, successor, isEnd, player y utility, con el ejemplo de ajedrez y la aclaración de que la utilidad solo aparece en el estado final. |
| [12:03](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=723s) | **Juego de halving: formalización en código y partida** | Se modela en código el juego de restar 1 o dividir por 2 hasta llegar a cero, y se juega una partida entre humanos con políticas humanas. |
| [22:11](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=1331s) | **Políticas y evaluación de políticas mediante recurrencia** | Se distinguen políticas deterministas y estocásticas, y se escribe la recurrencia que propaga la utilidad desde las hojas según las políticas de ambos jugadores. |
| [26:58](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=1618s) | **Expectimax: maximizar frente a un oponente conocido** | Si la política del oponente es conocida, el agente elige la acción que maximiza el valor esperado, lo que lleva a la recurrencia de expectimax, análoga a value iteration. |
| [30:14](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=1814s) | **Minimax: oponente adversarial e implementación en halving** | Se asume que el oponente minimiza, se escribe la recurrencia de minimax con max y min, se implementa en código y se juega contra un agente minimax. |
| [38:45](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=2325s) | **Propiedades: cotas de minimax frente a otras políticas** | Se demuestra que el valor minimax es cota superior si el oponente es adversarial y cota inferior si el oponente juega otra política, con preguntas sobre oponentes estocásticos. |
| [53:02](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=3182s) | **Nodos de azar y expectiminimax** | Se agrega una moneda como jugador de azar en el juego de los baldes, dando lugar a expectiminimax, con la misma recurrencia pero con un término de chance. |
| [57:23](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=3443s) | **Complejidad exponencial y motivación de las funciones de evaluación** | El costo de minimax es O(b^2d) en tiempo y O(d) en espacio, lo que no escala a ajedrez; por eso se limita la profundidad y se usa una función de evaluación. |
| [1:01:07](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=3667s) | **Funciones de evaluación con features de dominio** | La evaluación estima el valor minimax con features específicos del juego, como diferencia de piezas, movilidad o seguridad del rey, con el ejemplo de ajedrez. |
| [1:03:11](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=3791s) | **Alpha-beta pruning: intervalos y poda de subárboles** | Se mantienen cotas inferiores en nodos max y superiores en nodos min, y se descarta un subárbol cuando los intervalos dejan de solaparse. |
| [1:08:27](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=4107s) | **Ejemplo de poda con cotas a_s, b_s y versión alpha-beta** | Se recorren dos ejemplos paso a paso con las cotas a_s y b_s, y luego se resume la idea con un único alpha y un único beta. |
| [1:19:31](https://www.youtube.com/watch?v=3pU-Hrz_xy4&t=4771s) | **Orden de los nodos: peor y mejor caso de la poda** | El orden de los sucesores determina cuánto se poda: el peor caso es O(b^2d), el mejor O(b^d), y ordenar con la función de evaluación ayuda a acercarse al mejor caso. |
