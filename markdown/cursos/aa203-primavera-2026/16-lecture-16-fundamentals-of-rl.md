# Lecture 16: Fundamentals of RL

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 16 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=cqPbt3OfRK4)

## Resumen

Clase de Stanford AA203 que introduce el aprendizaje por refuerzo model-free. Repasa los métodos exactos (policy iteration y value iteration) y sus limitaciones, y presenta Monte Carlo y TD learning como formas de estimar value functions solo con interacciones. Cierra con exploración epsilon-greedy y un primer algoritmo completo de RL aplicado a blackjack.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Markov decision process, Bellman equations, value function y Q function, policy iteration, policy evaluation y policy improvement, Monte Carlo learning, TD learning y bootstrapping, bias y varianza de estimadores, generalized policy iteration, epsilon-greedy, exploración vs explotación, model-free

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cqPbt3OfRK4) | **Recap y agenda: de imitation a RL** | Se resume imitation learning y su límite de desempeño, y se presenta el plan de la clase sobre RL model-free. |
| [02:44](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=164s) | **MDPs, value functions y ecuaciones de Bellman** | Se repasa la tupla del MDP, el objetivo de maximizar el reward descontado, las funciones V y Q, y sus ecuaciones de optimalidad y de expectation. |
| [07:26](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=446s) | **Policy iteration y ejemplo de gridworld** | Se detalla policy iteration (evaluation más improvement greedy) y se la aplica a un gridworld de 16 celdas con política inicial aleatoria. |
| [18:32](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=1112s) | **Límites de los métodos exactos** | Se explica que requieren conocer la dinámica y que escalan mal en memoria y convergencia con espacios grandes. |
| [20:39](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=1239s) | **Monte Carlo: estimar valores con retornos** | Se aproxima el valor esperado con la media empírica de los retornos de episodios, con variantes first visit y every visit. |
| [30:42](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=1842s) | **Ejemplo de blackjack con Monte Carlo** | Se evalúa una política fija de blackjack con 10.000 y 500.000 episodios y se interpreta la value function resultante. |
| [37:04](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=2224s) | **Actualización incremental de la media** | Se muestra la forma incremental del promedio, similar a un paso de gradient descent con step size alpha. |
| [39:09](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=2349s) | **Temporal difference learning y bootstrapping** | TD actualiza el valor hacia el TD target (reward más valor estimado siguiente), pudiendo aprender online y sin episodios terminados. |
| [49:20](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=2960s) | **Sesgo y varianza de Monte Carlo vs TD** | Monte Carlo es insesgado pero de alta varianza, mientras que TD tiene menor varianza pero introduce sesgo por usar un estimado. |
| [54:18](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=3258s) | **Diagramas de backup y visión unificada** | Con árboles de backup se comparan Monte Carlo, TD, dynamic programming y exhaustive search según ancho (sampling) y alto (bootstrapping). |
| [1:00:14](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=3614s) | **Generalized policy iteration y exploración** | Se arma un RL con evaluación Monte Carlo de Q, y se muestra con el ejemplo de las dos puertas por qué hace falta exploración. |
| [1:06:03](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=3963s) | **Epsilon-greedy y política óptima de blackjack** | Se introduce la exploración epsilon-greedy y se muestra la política óptima aprendida para blackjack. |
| [1:09:12](https://www.youtube.com/watch?v=cqPbt3OfRK4&t=4152s) | **Recap y esqueleto común de algoritmos de RL** | Se resume la clase y se presenta el esqueleto de generar muestras, estimar valores o modelo y mejorar la política, como adelanto de las próximas clases. |
