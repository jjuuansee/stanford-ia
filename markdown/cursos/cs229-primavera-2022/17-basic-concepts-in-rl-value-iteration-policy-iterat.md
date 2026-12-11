# Basic concepts in RL, Value iteration, Policy iteration · Lecture 17

**CS229 — Machine Learning (Primavera 2022)** · Clase 17 de 19 · 1 h 30 min · [Ver en YouTube](https://www.youtube.com/watch?v=6ZYx_1NlYbI)

## Resumen

Primera de dos clases de introducción a Reinforcement Learning en CS229 (Stanford, 2022). Explica la diferencia con el aprendizaje supervisado, define formalmente un Markov decision process (estados, acciones, transiciones, recompensa y descuento) con un ejemplo de robot en una línea, y presenta policy evaluation, la ecuación de Bellman y value iteration para encontrar la política óptima.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Markov decision process (MDP), Reward function, Dinámica de transición P(s'|s,a), Propiedad de Markov, Política (policy) determinística, Retorno descontado y factor gamma, Función de valor V^π, Ecuación de Bellman, Policy evaluation, Valor óptimo V* y π*, Ecuación de Bellman de optimalidad, Value iteration, Policy iteration

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6ZYx_1NlYbI) | **Logística: RL en dos clases y tarea 4** | El profesor explica que esta clase y la siguiente cubren lo básico de RL, que sirve para resolver la tarea 4, y que la clase intermedia es una charla invitada. |
| [01:07](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=67s) | **RL frente a aprendizaje supervisado: decisiones secuenciales** | Se contrasta predecir con decidir, y se introduce la idea de que las decisiones tienen efectos a largo plazo y también generan información. |
| [06:55](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=415s) | **Reward function, supervisión y trial and error** | Se explica que RL aprende de una función de recompensa en vez de imitar expertos, se responden preguntas sobre supervisión humana y observaciones, y se mencionan recompensas múltiples y restricciones. |
| [16:33](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=993s) | **Ejemplo del robot en 1-D, estados y acciones** | Se presenta el robot que se mueve en una cinta de 1-D hacia una meta como ejemplo, y se definen el conjunto de estados S y el conjunto de acciones A con ejemplos como Go. |
| [20:44](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=1244s) | **Dinámica de transición y ejemplo numérico** | Se define P_sa como distribución del próximo estado y se ilustra con probabilidades concretas para las acciones L y R en el robot, incluyendo transiciones deterministas. |
| [28:53](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=1733s) | **Interacción secuencial y función de recompensa** | Se describe el bucle de interacción: estado inicial, acción, transición muestreada y nueva acción según el historial, y luego se define R(s) con un ejemplo de recompensa en el estado meta. |
| [34:54](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=2094s) | **Retorno descontado, horizonte infinito y factor gamma** | Se justifica el descuento con gamma por la acotación del retorno y la analogía con finanzas, se compara con horizonte finito y se estima el horizonte efectivo 1/(1-gamma). |
| [44:00](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=2640s) | **Definición formal del MDP y objetivo** | Se resumen los componentes del MDP (estados, acciones, transiciones, gamma y recompensa) y se fija el objetivo de maximizar el retorno descontado esperado. |
| [47:52](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=2872s) | **Propiedad de Markov y políticas** | Se explica que la decisión depende solo del estado actual, lo que permite buscar una política π: S→A en vez de trayectorias completas, y se aclara que esto no es greedy. |
| [53:16](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=3196s) | **Función de valor V^π y reformulación como optimización** | Se define V^π(s) como el retorno esperado al ejecutar π desde s, se responde una pregunta sobre cómo se simula el futuro y se reformula el problema como maximizar V^π(s0). |
| [1:01:23](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=3683s) | **Policy evaluation con sistema lineal de Bellman** | Se deriva la ecuación de Bellman para V^π, que es un sistema lineal de M ecuaciones con M incógnitas, y se muestra cómo se resuelve con un solver lineal. |
| [1:13:41](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=4421s) | **Valor óptimo V* y política óptima π*** | Se definen V*(s) como el máximo de V^π sobre todas las políticas y π* como el argmax, que son los objetos a encontrar. |
| [1:17:54](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=4674s) | **Ecuación de Bellman de optimalidad no lineal** | Se escribe la recursión para V* con un max sobre acciones, que da un sistema de M ecuaciones no lineales y por eso no sirve un solver lineal estándar. |
| [1:24:32](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=5072s) | **Value iteration: algoritmo y punto fijo** | Se presenta value iteration como iterar V ← B(V) desde V = 0 hasta llegar al punto fijo V* que cumple V = B(V). |
| [1:29:45](https://www.youtube.com/watch?v=6ZYx_1NlYbI&t=5385s) | **Convergencia, tarea 4 y policy iteration** | Se menciona que value iteration converge a un único V* con una distancia que se achica en cada paso, que esto aparece en la tarea, y que policy iteration queda como lectura opcional. |
