# Lecture 15 - Reinforcement Learning - II

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 15 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=4BbHU2_wphg)

## Resumen

Cierre del bloque de aprendizaje por refuerzo: se repasan los MDP, las funciones de política y de valor, y los algoritmos value iteration y policy iteration. Después se extienden los métodos a casos sin modelo conocido (aprendizaje de Psa), a estados continuos (discretización, aproximación de funciones y fitted value iteration) y se presenta un mapa general de enfoques como Q-learning, TD learning y deep RL.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Markov decision process (MDP), Política y función de valor, Ecuación de Bellman, Factor de descuento gamma, Value iteration y operador de Bellman, Policy iteration, Estimación de Psa por máxima verosimilitud, Discretización y maldición de la dimensionalidad, Modelo lineal con ruido gaussiano, Fitted value iteration, Q-learning y TD learning, Model-based vs model-free

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4BbHU2_wphg) | **Introducción y plan de la clase** | Se anuncia que se cierra el bloque de RL, con modelos aprendidos y extensiones a estados continuos, y que luego habrá un panorama general del campo. |
| [01:03](https://www.youtube.com/watch?v=4BbHU2_wphg&t=63s) | **Repaso de MDP, política y función de valor** | Se repasan los cinco elementos de un MDP (estados, acciones, transiciones, descuento y recompensa) y las nociones de política y función de valor. |
| [04:17](https://www.youtube.com/watch?v=4BbHU2_wphg&t=257s) | **Ecuación de Bellman y cota del factor gamma** | Se explica la recursión de Bellman para el valor esperado y por qué gamma menor que 1 hace que la función de valor esté acotada. |
| [07:28](https://www.youtube.com/watch?v=4BbHU2_wphg&t=448s) | **Valor óptimo y política óptima** | Se define V* como el mejor valor posible sobre todas las políticas, con la ecuación recursiva con max y la política óptima asociada. |
| [10:14](https://www.youtube.com/watch?v=4BbHU2_wphg&t=614s) | **Relación entre política y valor** | Se muestra cómo una política induce una función de valor (evaluación de política) y cómo un valor induce una política greedy, con la sutileza de que no siempre se recupera el mismo valor. |
| [12:25](https://www.youtube.com/watch?v=4BbHU2_wphg&t=745s) | **Value iteration y contracción de Bellman** | Se describe el algoritmo iterativo de value iteration y se argumenta su convergencia porque el operador de Bellman es una contraction mapping. |
| [15:02](https://www.youtube.com/watch?v=4BbHU2_wphg&t=902s) | **Policy iteration** | Se presenta el algoritmo que alterna evaluación de la política y mejora greedy hasta que la política converge a pi*. |
| [17:39](https://www.youtube.com/watch?v=4BbHU2_wphg&t=1059s) | **Aprendizaje de Psa cuando el modelo no es dado** | Se introduce la distinción model-based vs model-free y se estiman las probabilidades de transición con conteos tipo máxima verosimilitud a partir de trayectorias de un simulador. |
| [25:27](https://www.youtube.com/watch?v=4BbHU2_wphg&t=1527s) | **Algoritmo de aprendizaje de modelo con value iteration** | Se describe el loop que alterna ejecutar la política, estimar Psa con los datos acumulados, correr value iteration sobre el modelo estimado y actualizar la política, con preguntas sobre exploración exhaustiva. |
| [37:26](https://www.youtube.com/watch?v=4BbHU2_wphg&t=2246s) | **Discretización de estados continuos y maldición de la dimensionalidad** | Se propone discretizar el espacio de estados y se muestran sus problemas: mala generalización frente a regresión lineal y explosión combinatoria en espacios de muchas dimensiones. |
| [48:41](https://www.youtube.com/watch?v=4BbHU2_wphg&t=2921s) | **Modelo lineal del simulador con estados continuos** | Se plantea aprender un simulador con forma St+1 = A St + B at, ajustado por mínimos cuadrados sobre tuplas (s, a, s') de múltiples trayectorias. |
| [1:03:24](https://www.youtube.com/watch?v=4BbHU2_wphg&t=3804s) | **Modelo estocástico con ruido gaussiano** | Se agrega un término de ruido epsilon con media cero y covarianza Sigma estimada por MLE a partir de los residuos, para representar mejor la incertidumbre del sistema. |
| [1:10:26](https://www.youtube.com/watch?v=4BbHU2_wphg&t=4226s) | **Función de valor continua y aproximación lineal** | Se escribe la ecuación de Bellman con integral sobre estados continuos y se aproxima V(s) = theta^T phi(s) con un feature map definido por el problema. |
| [1:16:27](https://www.youtube.com/watch?v=4BbHU2_wphg&t=4587s) | **Algoritmo de fitted value iteration** | Se detalla el procedimiento: muestrear estados, estimar Q por Monte Carlo con el modelo aprendido, tomar el máximo como etiqueta Y_i y ajustar theta por mínimos cuadrados. |
| [1:31:24](https://www.youtube.com/watch?v=4BbHU2_wphg&t=5484s) | **Interpretación de fitted value iteration y falta de convergencia** | Se compara con value iteration exacta: el ajuste proyecta el valor objetivo sobre el subespacio de funciones parametrizadas, lo que puede impedir la convergencia garantizada. |
| [1:41:41](https://www.youtube.com/watch?v=4BbHU2_wphg&t=6101s) | **Mapa de enfoques: basados en valor vs en política** | Se ubican value iteration, policy iteration y fitted value iteration, y se distingue entre métodos model-based y model-free, donde en los segundos se aprende la función Q sin modelar las transiciones. |
| [1:45:06](https://www.youtube.com/watch?v=4BbHU2_wphg&t=6306s) | **Función Q, Q-learning y deep RL** | Se explica por qué conocer V* no alcanza sin el modelo, por qué se aprende Q(s, a) y cómo usar redes neuronales como aproximadores, lo que da lugar a deep RL. |
| [1:48:13](https://www.youtube.com/watch?v=4BbHU2_wphg&t=6493s) | **Métodos exactos, Monte Carlo y TD learning** | Se comparan la evaluación exacta, los métodos Monte Carlo que siguen la política hasta el final y TD learning, que combina ambos y es el más usado en la práctica. |
| [1:49:53](https://www.youtube.com/watch?v=4BbHU2_wphg&t=6593s) | **On-policy vs off-policy y conexión con causal inference** | Se diferencia aprender con la misma política que genera los datos de aprender sobre una política distinta, y se relaciona con la pregunta contrafáctica de la inferencia causal. |
| [1:50:57](https://www.youtube.com/watch?v=4BbHU2_wphg&t=6657s) | **Historia del campo y cierre de la clase** | Se menciona el origen del RL en el control óptimo, el uso de redes neuronales para aproximar valor o política, y se anuncia que la próxima clase empieza aprendizaje no supervisado. |
