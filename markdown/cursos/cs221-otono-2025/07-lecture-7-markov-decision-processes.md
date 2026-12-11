# Lecture 7: Markov Decision Processes

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 7 de 20 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=2ZtF1j3n6XE)

## Resumen

Clase de CS221 que introduce los Markov Decision Processes (MDPs) como generalización de los problemas de búsqueda, donde las acciones tienen resultados estocásticos. Se definen políticas, rollouts, utilidad con discount y el valor de una política, y se presentan dos algoritmos basados en recurrencias: policy evaluation y value iteration.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** Markov Decision Process, transiciones probabilísticas, reward, policy, rollout, discount factor, utilidad esperada, Monte Carlo policy evaluation, Q-value, policy evaluation, value iteration, bootstrapping

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2ZtF1j3n6XE) | **Repaso de búsqueda y motivación de los MDPs** | Se recuerda que en búsqueda las acciones son deterministas y se motiva incorporar incertidumbre del mundo real con MDPs. |
| [02:11](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=131s) | **Qué significa Markov Decision Process** | Se explica el origen del término: Markov (el pasado y el futuro son independientes dado el estado), decision y process. |
| [03:47](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=227s) | **Ejemplo: el tranvía que falla (FlakyTramMDP)** | Se define el problema del tram con probabilidad de falla 0.4, sus successors con probabilidades y rewards, y su grafo con chance nodes. |
| [09:39](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=579s) | **Notación matemática y función de transición** | Se responde de dónde vienen las probabilidades y se traduce el código a Actions(s), Reward(s,a,s') y T(s,a,s'), que suma 1. |
| [13:18](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=798s) | **Ejemplo: juego de dados quit/stay** | Se plantea un juego con dos estados donde quedarse da $4 con chance de continuar y salirse da $10, y se compara MDP con búsqueda. |
| [17:33](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=1053s) | **Políticas como solución de un MDP** | Se define la policy como función de estado a acción, en lugar de una secuencia fija de acciones, con ejemplos de políticas simples. |
| [20:12](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=1212s) | **Rollouts, utilidad y discount** | Se simula una política con rollouts y se define la utilidad como suma descontada de rewards, mostrando los casos de discount 1, 0 y 0.5. |
| [26:36](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=1596s) | **Preguntas sobre discount y forma del reward** | Se discute la intuición del discount como valor presente o penalización de longitud y por qué el reward depende de s, a y s'. |
| [32:29](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=1949s) | **Valor de una política y Monte Carlo** | Se define el valor como utilidad esperada y se estima promediando rollouts, con error de orden 1/√n. |
| [39:27](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=2367s) | **Comparar quit vs stay en el juego de dados** | Con Monte Carlo, quedarse rinde cerca de 12.8 contra 10 de salirse, y se motiva calcular valores de forma exacta. |
| [42:12](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=2532s) | **Q-value y recurrencia para evaluar una política** | Se introduce el Q-value como suma ponderada sobre sucesores de reward más discount por valor siguiente, con un ejemplo en el estado 9. |
| [51:09](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=3069s) | **Algoritmo de policy evaluation y convergencia** | Se itera con bootstrapping hasta que la distancia L-infinito entre valores sea menor que la tolerancia, convergiendo a -12 en el tram. |
| [1:01:00](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=3660s) | **Recurrencia en matemática y fases de convergencia** | Se escribe la recurrencia de policy evaluation y se explica que primero se alcanzan los estados y luego el error decae exponencialmente. |
| [1:07:09](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=4029s) | **Policy evaluation en el juego de dados** | Se verifica que el valor de quedarse converge exactamente a 12 y se resume el rol del Q-value y el bootstrapping. |
| [1:09:19](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=4159s) | **Value iteration y política óptima** | Se reemplaza la acción de la política por un max sobre acciones, obteniendo el valor óptimo -7.3 y la política de caminar hasta 5 y luego tomar el tram. |
| [1:17:20](https://www.youtube.com/watch?v=2ZtF1j3n6XE&t=4640s) | **Políticas deterministas y resumen final** | Se aclara que en MDPs alcanza con políticas deterministas, se resume la clase y se anticipa reinforcement learning. |
