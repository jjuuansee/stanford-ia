# Lecture 14 - Reinforcement Learning - I

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 14 de 23 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=jNevGGOkklE)

## Resumen

Es la clase 14 de CS229 (Stanford, verano 2019), que abre el bloque de aprendizaje por refuerzo. Antes hace un repaso del curso y del trade-off entre bias y variance, y después introduce los Markov Decision Processes, la función de valor, la ecuación de Bellman y los algoritmos value iteration y policy iteration. Cierra con anuncios sobre la logística del curso.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Markov Decision Process (MDP), Función de valor V^π, Política π, Factor de descuento γ, Función de recompensa, Ecuación de Bellman, Value iteration, Policy iteration, Operador de Bellman como contraction mapping, Bias-variance trade-off, Valor óptimo V*

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jNevGGOkklE) | **Anuncios sobre office hours, clases y tareas** | El profesor resume el feedback de los alumnos sobre office hours, el formato de las clases con pizarra, el ritmo de las preguntas y la carga de las tareas. |
| [06:17](https://www.youtube.com/watch?v=jNevGGOkklE&t=377s) | **Repaso del trade-off entre bias y variance** | Se explica el error de generalización como suma de error irreducible, bias y variance, y cómo usar error de entrenamiento y de validación para decidir qué problema atacar. |
| [12:43](https://www.youtube.com/watch?v=jNevGGOkklE&t=763s) | **Repaso general del curso hasta este punto** | Se recorren aprendizaje supervisado, GLMs, modelos generativos vs discriminativos, kernels, SVM, redes neuronales y uniform convergence. |
| [22:22](https://www.youtube.com/watch?v=jNevGGOkklE&t=1342s) | **Motivación del aprendizaje por refuerzo** | Se compara el aprendizaje supervisado con RL, donde en lugar de una etiqueta el agente recibe recompensas y debe maximizar la recompensa acumulada a lo largo del tiempo. |
| [26:47](https://www.youtube.com/watch?v=jNevGGOkklE&t=1607s) | **Definición de MDP y ejemplo de la grilla** | Se define la tupla (S, A, P_sa, γ, R) con un ejemplo de robot en una grilla, mostrando estados, acciones y transiciones estocásticas. |
| [32:57](https://www.youtube.com/watch?v=jNevGGOkklE&t=1977s) | **Recompensas, trayectorias y factor de descuento** | Se explica la función de recompensa, las trayectorias o episodios de estados y acciones, y cómo el factor γ descuenta las recompensas futuras. |
| [43:37](https://www.youtube.com/watch?v=jNevGGOkklE&t=2617s) | **Política, función de valor y ecuación de Bellman** | Se define la política π y el valor V^π como suma esperada de recompensas descontadas, y se llega a la forma recursiva de la ecuación de Bellman. |
| [56:25](https://www.youtube.com/watch?v=jNevGGOkklE&t=3385s) | **Recompensa inmediata vs. valor a largo plazo** | Se aclara que el valor es la perspectiva de largo plazo y que la dualidad entre política y valor permite pasar de uno al otro, con preguntas de los alumnos. |
| [1:04:34](https://www.youtube.com/watch?v=jNevGGOkklE&t=3874s) | **Evaluación de política resolviendo un sistema lineal** | Se escribe la ecuación de Bellman en forma matricial y se obtiene V^π = (I − γP^π)^-1 R para calcular el valor de una política dada. |
| [1:16:35](https://www.youtube.com/watch?v=jNevGGOkklE&t=4595s) | **Valor óptimo V* y política óptima π*** | Se define V* como el máximo de V^π sobre todas las políticas, se explica por qué el operador max impide resolverlo como un sistema lineal y se deriva π* a partir de V*. |
| [1:25:47](https://www.youtube.com/watch?v=jNevGGOkklE&t=5147s) | **Value iteration y el operador de Bellman contractivo** | Se presenta value iteration como algoritmo de actualización iterativa y se esboza por qué converge: el operador de Bellman es una contraction mapping con punto fijo en V*. |
| [1:36:31](https://www.youtube.com/watch?v=jNevGGOkklE&t=5791s) | **Policy iteration: alternar evaluación y mejora** | Se describe policy iteration, que alterna evaluar V^π con resolver el sistema lineal y mejorar la política con argmax, y se compara su costo computacional con value iteration. |
| [1:46:38](https://www.youtube.com/watch?v=jNevGGOkklE&t=6398s) | **Cierre y próximos temas de RL** | El profesor adelanta que se verán fitted value functions y una visión general del campo, y aclara qué parte de RL es necesaria para la tarea. |
