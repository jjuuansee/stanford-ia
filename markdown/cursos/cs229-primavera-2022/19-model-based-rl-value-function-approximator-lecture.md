# Model-based RL, Value function approximator · Lecture 20

**CS229 — Machine Learning (Primavera 2022)** · Clase 19 de 19 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=gPCd0xx_OYI)

## Resumen

La clase cierra el curso de reinforcement learning repasando el MDP, las funciones de valor y las ecuaciones de Bellman. Después explica el model-based RL cuando la dinámica del entorno es desconocida: primero en el caso tabular, estimando las transiciones por conteo, y luego en espacios continuos, aproximando el modelo y la función de valor con modelos paramétricos.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** MDP (estados, acciones, transiciones, descuento, recompensa), Función de valor V pi y V star, Política óptima y política greedy, Ecuación de Bellman, Value iteration, Model-based vs model-free RL, Estimación de transiciones por conteo, Exploración vs explotación, Discretización de espacios continuos, Modelo de dinámica f(s,a) con ruido gaussiano, Aproximación de V con parámetros theta, Target de Bellman con muestras

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gPCd0xx_OYI) | **Repaso del MDP y las funciones de valor** | Se recuerdan los componentes del MDP, la noción de política y las funciones de valor V pi y V star. |
| [03:16](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=196s) | **Política óptima y ecuaciones de Bellman** | Se define la política óptima como greedy respecto de V star y se plantean las ecuaciones de Bellman para V pi (lineal) y V star (con max). |
| [09:49](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=589s) | **Value iteration con dinámica conocida** | Se explica value iteration como actualización iterativa de Bellman y se señala que tanto ella como resolver el sistema lineal requieren conocer P(s'\|s,a). |
| [11:25](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=685s) | **Dinámica desconocida: model-based vs model-free** | Se discute por qué la dinámica suele no conocerse, se asume acceso a muestras del entorno y se distingue entre aprender el modelo explícitamente o no. |
| [19:09](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=1149s) | **Casos tabulares y espacios continuos** | Se definen los casos tabulares y los espacios de estados o acciones grandes o continuos, con ejemplos como robots y Atari. |
| [22:34](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=1354s) | **Model-based tabular: estimación de transiciones por conteo** | A partir de trayectorias, la estimación de máxima verosimilitud de P(s'\|s,a) es la frecuencia empírica de cada transición observada. |
| [28:39](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=1719s) | **Algoritmo model-based: recolectar, estimar y planificar** | Se describe el ciclo de recolectar datos con la política actual, estimar el modelo con esos datos y resolver el MDP estimado con value iteration. |
| [34:54](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=2094s) | **Exploración vs explotación** | Se explica por qué hace falta un loop externo, porque los datos de una política inicial mala son pobres, y se analiza el trade-off entre explorar y explotar con ejemplos del robot aspiradora y los restaurantes. |
| [46:05](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=2765s) | **Espacios continuos: límites de la discretización** | Se discretiza el espacio en celdas, lo que funciona en dimensión 2, pero el número de celdas crece como 1/epsilon elevado a d, por lo que no escala. |
| [51:32](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=3092s) | **Aprendizaje del modelo dinámico con regresión** | Se modela s' como f(s,a) más ruido gaussiano, se parametriza f (lineal, con features o red neuronal) y se entrena con pérdida L2 como problema supervisado. |
| [1:03:25](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=3805s) | **Value iteration con aproximación de funciones** | Se parametriza V con theta y se ajusta la ecuación de Bellman solo en los estados visitados, estimando el target con muestras y minimizando una pérdida cuadrática. |
| [1:15:17](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=4517s) | **Algoritmo completo en espacios continuos** | Se arma el loop completo de recolectar datos, ajustar el modelo y hacer value iteration aproximado, y se compara con el caso tabular. |
| [1:18:23](https://www.youtube.com/watch?v=gPCd0xx_OYI&t=4703s) | **Cierre y recapitulación del curso** | El profesor resume el curso de supervised, unsupervised y reinforcement learning, y destaca la importancia de los fundamentos matemáticos. |
