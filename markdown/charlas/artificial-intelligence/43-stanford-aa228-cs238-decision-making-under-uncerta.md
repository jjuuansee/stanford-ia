# Stanford AA228/CS238 Decision Making Under Uncertainty I Online Planning and Policy Search

**Artificial Intelligence** · Clase 43 de 58 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=iLMzsV0JOHk)

## Resumen

La clase compara la planificación offline y online, con foco en el espacio de estados alcanzable y el receding horizon planning. Después recorre algoritmos como look ahead with rollouts, forward search, branch and bound, sparse sampling y Monte Carlo tree search, y cierra con AlphaGo Zero y policy search (local search y cross-entropy method).

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** Planificación offline vs online, Espacio de estados alcanzable, Receding horizon planning, Policy rollouts, Look ahead with rollouts, Forward search y branching factor, Branch and bound y poda, Sparse sampling, Monte Carlo tree search (MCTS), Upper confidence bound (UCB), AlphaGo Zero y self-play, Policy search: local search y cross-entropy method

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iLMzsV0JOHk) | **Temario y objetivos de la clase de planificación** | Se presenta el recorrido de la clase: offline vs online, algoritmos de planificación online, enfoques híbridos y policy search. |
| [01:06](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=66s) | **Planificación offline vs online** | Las políticas offline se precalculan sobre todo el espacio de estados, mientras que las online razonan desde el estado actual sobre los estados alcanzables. |
| [01:39](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=99s) | **Estado alcanzable y receding horizon planning** | Se explica el concepto de espacio de estados alcanzable con analogías de la vida y de ajedrez, y cómo se planifica con horizonte que se desplaza al ejecutar acciones (ejemplo de Waymo). |
| [06:57](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=417s) | **Pensamiento sistema 1 vs sistema 2 en planificación** | Se compara la decisión rápida e intuitiva con la evaluación deliberada de futuros posibles, usando bullet chess como ejemplo. |
| [09:42](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=582s) | **Policy rollouts y estimación de utilidad** | Se define el rollout con una política estocástica y un modelo de transiciones y recompensas, y se promedian retornos de m trayectorias para estimar la utilidad. |
| [15:12](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=912s) | **Look ahead with rollouts** | Se reemplaza la utilidad exacta de la ecuación de look ahead por una estimación con rollouts, con sus limitaciones de varianza y costo computacional. |
| [20:56](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=1256s) | **Forward search y su complejidad exponencial** | Se construye el árbol completo de búsqueda hasta una profundidad d, con branching factor S×A y complejidad O((S·A)^d). |
| [24:26](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=1466s) | **Branch and bound y poda del árbol** | Se usan cotas inferiores y superiores sobre la función de valor para descartar ramas que no pueden superar la mejor utilidad ya encontrada. |
| [30:32](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=1832s) | **Sparse sampling para reducir el branching** | En lugar de ramificar sobre todos los estados sucesores se muestrean m transiciones, lo que baja la complejidad a m·A^d a costa de una aproximación. |
| [34:47](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=2087s) | **Monte Carlo tree search: fundamentos y cuatro pasos** | Se describe MCTS como ciclo de selección, expansión, simulación y actualización, manteniendo Q(s,a) y los contadores de visitas. |
| [38:59](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=2339s) | **Upper confidence bound y balance exploración-explotación** | Se explica la fórmula de UCB, donde el término de exploración con contador cero fuerza a probar acciones nuevas y la constante C regula el peso de cada término. |
| [42:08](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=2528s) | **Ejemplo de MCTS en el juego 2048** | Se recorre paso a paso un árbol de MCTS en 2048 con rollouts aleatorios de 10 acciones, mostrando cómo se actualizan las estimaciones y se eligen las acciones. |
| [57:58](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=3478s) | **Variantes de MCTS y dependencia del modelo** | Se distingue profundidad del árbol y del rollout, se mencionan variantes como progressive widening y se remarca que MCTS requiere un buen modelo de transiciones y recompensas. |
| [1:02:59](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=3779s) | **AlphaGo Zero: self-play con red neuronal y MCTS** | Se describe cómo una red que da probabilidades de acción y valor se combina con MCTS en partidas de self-play para entrenarse iterativamente hasta nivel sobrehumano. |
| [1:08:33](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4113s) | **Extensión de planificación híbrida a modelos de lenguaje** | Se compara la predicción autorregresiva de tokens como pensamiento sistema 1 con la búsqueda sobre secuencias futuras como pensamiento sistema 2. |
| [1:10:20](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4220s) | **Trade-off entre cómputo de entrenamiento y de test** | Se muestra el trabajo de Andy Jones en Hex, donde reducir el cómputo offline 10x requiere aumentar el cómputo online unas 15x para igualar el rendimiento. |
| [1:11:59](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4319s) | **Policy search: buscar en el espacio de políticas** | Se parametriza la política con un vector theta y se estima la utilidad U(theta) con rollouts, buscando directamente sobre los parámetros. |
| [1:14:10](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4450s) | **Local search sobre los parámetros de la política** | Se prueban pasos +/- alpha en cada parámetro, se avanza al mejor candidato y se reduce alpha cuando ninguno mejora. |
| [1:16:52](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4612s) | **Cross-entropy method para policy search** | Se muestrean parámetros de una distribución gaussiana, se reajusta la distribución a las mejores muestras y se discute el trade-off de cuántas muestras elite conservar. |
| [1:20:40](https://www.youtube.com/watch?v=iLMzsV0JOHk&t=4840s) | **Cierre y resumen de planificación online** | Se resumen las ideas de estados alcanzables, poda, muestreo y replanificación, y se cierra con preguntas. |
