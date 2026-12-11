# Lecture 17 - MDPs & Value/Policy Iteration

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 18 de 21 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=d5gaWTo6kDM)

## Resumen

La clase retoma el aprendizaje por refuerzo a partir de los MDP (Markov decision processes). Explica las funciones de valor V_π y V*, la ecuación de Bellman, y los algoritmos value iteration y policy iteration para encontrar la política óptima. Cierra con la estimación de las probabilidades de transición desde datos y el dilema de exploración vs. explotación.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** MDP (Markov decision process), Función de valor V_π, Función de valor óptima V*, Ecuación de Bellman, Value iteration, Policy iteration, Bellman backup, Actualización sincrónica vs. asincrónica, Estimación de P(s'|s,a) por máxima verosimilitud, Exploración vs. explotación, Epsilon-greedy, Intrinsic motivation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=d5gaWTo6kDM) | **Apertura, anécdota del Mars lander y agenda** | El profesor comenta el aterrizaje de InSight en Marte como ejemplo de robótica autónoma y anuncia los temas de la clase. |
| [01:39](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=99s) | **Repaso del MDP y hoja de ruta** | Se recuerda la tupla del MDP con el ejemplo de 11 estados y se plantea que buscar la política óptima por fuerza bruta es combinatoriamente inviable. |
| [06:29](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=389s) | **Función de valor de una política V_π** | Se define V_π(s) como el payoff total esperado al arrancar en s y seguir la política π, con un ejemplo numérico sobre el grid. |
| [11:36](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=696s) | **Ecuación de Bellman para V_π** | Se explica la ecuación como recompensa inmediata más γ por el valor esperado del siguiente estado, con el detalle de cómo S' se distribuye según P(s, π(s)). |
| [19:42](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=1182s) | **Resolver V_π como sistema lineal** | Las ecuaciones de Bellman para una política fija forman un sistema lineal de 11 ecuaciones con 11 incógnitas que se resuelve con un solver de álgebra lineal. |
| [25:12](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=1512s) | **Función de valor óptima V* y Bellman de optimalidad** | Se define V*(s) como el máximo de V_π(s) sobre todas las políticas y se deriva la versión de Bellman que usa max sobre las acciones. |
| [30:04](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=1804s) | **De V* a la política óptima π*** | Se muestra que π*(s) es el argmax sobre las acciones de la expectativa de V*(s'), y que V*(s) ≥ V_π(s) para cualquier otra política. |
| [35:03](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=2103s) | **Algoritmo de value iteration** | Se inicializa V en cero y se aplica repetidamente la ecuación de Bellman de optimalidad hasta que V converge a V*. |
| [38:20](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=2300s) | **Sincrónica vs. asincrónica y convergencia** | Se comparan las actualizaciones sincrónicas y asincrónicas de los valores, se introduce el Bellman backup y se explica que el error se reduce geométricamente en cada iteración. |
| [45:15](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=2715s) | **Ejemplo: acción óptima en un estado** | Con V* calculado, se comparan los valores esperados de ir al oeste y al norte en un estado para concluir cuál es la acción óptima. |
| [50:18](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=3018s) | **Policy iteration: algoritmo** | Se inicializa π al azar y se alternan dos pasos: evaluar V_π resolviendo el sistema lineal y mejorar π con argmax sobre las acciones. |
| [54:58](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=3298s) | **Pros y contras: value vs. policy iteration** | Policy iteration converge en un número finito de pasos y conviene con espacios chicos, mientras que value iteration escala mejor porque evita resolver sistemas grandes. |
| [58:41](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=3521s) | **Estimar P desde datos y workflow práctico** | Cuando P(s'\|s,a) es desconocida, se estima por conteos, se usa un heurístico para pares nunca visitados y se itera entre explorar, estimar y resolver el MDP. |
| [1:05:52](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=3952s) | **Recompensas desconocidas o aleatorias** | Se plantea que la recompensa también puede ser desconocida o estocástica, y que se puede estimar su valor esperado por estado con el mismo proceso. |
| [1:07:31](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=4051s) | **Exploración vs. explotación** | Se muestra que un agente greedy puede converger a un óptimo local, y se ilustra el trade-off con el ejemplo de los anuncios online. |
| [1:13:53](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=4433s) | **Epsilon-greedy y otras estrategias de exploración** | Se explica epsilon-greedy, su nombre engañoso, y se mencionan alternativas como decaer epsilon y Boltzmann exploration. |
| [1:17:34](https://www.youtube.com/watch?v=d5gaWTo6kDM&t=4654s) | **Preguntas finales y cierre de la clase** | Se responde sobre recompensas intrínsecas por descubrir estados nuevos y sobre la frecuencia de actualización de π, y se anuncia que el próximo día se verán estados continuos. |
