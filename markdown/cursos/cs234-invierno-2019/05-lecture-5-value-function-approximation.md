# Lecture 5 - Value Function Approximation

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 5 de 15 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=buptHUzDKcE)

## Resumen

La clase introduce la aproximación de funciones de valor (value function approximation) en aprendizaje por refuerzo, para reemplazar las tablas por funciones paramétricas que generalizan a espacios de estados enormes. Repasa gradient descent y SGD para evaluación de políticas con aproximación lineal, compara Monte Carlo y TD learning, y muestra con el ejemplo de Baird por qué combinar función de valor, bootstrapping y aprendizaje off-policy puede volver inestable el entrenamiento.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Value function approximation, Aproximación lineal de la función de valor, Trade-off entre capacidad de representación y datos, Gradient descent y SGD, Monte Carlo con aproximación de funciones, TD learning con bootstrapping, Distribución estacionaria y MSVE, Ejemplo de Baird, Aliasing de estados y propiedad de Markov, Deadly triad, Contracción vs. expansión del operador de Bellman, Aprendizaje off-policy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=buptHUzDKcE) | **Logística de la clase y tareas** | Se anuncian la entrega del homework 1, el lanzamiento del homework 2 y el tutorial de TensorFlow, junto con los prerrequisitos de deep learning. |
| [01:06](https://www.youtube.com/watch?v=buptHUzDKcE&t=66s) | **Por qué usar funciones en lugar de tablas** | Se explica que en problemas con espacios enormes, como los pixeles de Atari, no alcanza con tablas y hace falta generalizar desde la experiencia previa. |
| [03:13](https://www.youtube.com/watch?v=buptHUzDKcE&t=193s) | **Representación paramétrica y trade-off de capacidad** | Se presenta la función de valor parametrizada por un vector w y el compromiso entre expresividad, memoria, cómputo y cantidad de datos necesarios. |
| [08:31](https://www.youtube.com/watch?v=buptHUzDKcE&t=511s) | **Elección del aproximador y interpretabilidad** | Se comparan redes neuronales, árboles de decisión y otros aproximadores, y se justifica enfocarse en funciones diferenciables y en la aproximación lineal. |
| [11:11](https://www.youtube.com/watch?v=buptHUzDKcE&t=671s) | **Repaso de gradient descent y SGD** | Se repasa el descenso por gradiente para minimizar una función objetivo diferenciable y su versión estocástica muestreando un punto a la vez. |
| [13:48](https://www.youtube.com/watch?v=buptHUzDKcE&t=828s) | **Evaluación de políticas con oráculo y SGD** | Se plantea ajustar la función de valor a pares estado-valor verdadero minimizando el error cuadrático medio, mostrando que el SGD converge al gradiente completo en esperanza. |
| [18:39](https://www.youtube.com/watch?v=buptHUzDKcE&t=1119s) | **Features de estado y aliasing parcial** | Con el ejemplo del robot y el laser range finder se muestra cómo la elección de features puede generar aliasing y romper la propiedad de Markov. |
| [23:29](https://www.youtube.com/watch?v=buptHUzDKcE&t=1409s) | **Aproximación lineal del valor y su gradiente** | Se define la función de valor como producto punto entre w y las features, y se deriva la regla de actualización como error de predicción ponderado por las features. |
| [29:20](https://www.youtube.com/watch?v=buptHUzDKcE&t=1760s) | **Monte Carlo con aproximación lineal** | Se reemplaza el valor verdadero por el retorno Monte Carlo como estimador insesgado y se describe el algoritmo de evaluación por episodios con first visit. |
| [36:13](https://www.youtube.com/watch?v=buptHUzDKcE&t=2173s) | **Ejemplo de Baird y su motivación** | Se introduce el MDP de Baird con siete estados y features sobrepuestas como caso que ilustra los desafíos de combinar aproximación y control. |
| [44:12](https://www.youtube.com/watch?v=buptHUzDKcE&t=2652s) | **Distribución estacionaria y error MSVE** | Se define la distribución estacionaria de la cadena de Markov inducida por la política y se usa como ponderación del error cuadrático medio de valor. |
| [50:02](https://www.youtube.com/watch?v=buptHUzDKcE&t=3002s) | **Convergencia de MC lineal y batch Monte Carlo** | Se enuncia que Monte Carlo lineal converge al mínimo MSVE posible y se presenta la versión por lotes, que se resuelve analíticamente como regresión lineal. |
| [53:44](https://www.youtube.com/watch?v=buptHUzDKcE&t=3224s) | **TD learning con aproximación lineal** | Se introduce TD(0) combinando bootstrapping y muestreo, con el target de recompensa más el valor estimado del siguiente estado, y su regla de actualización lineal. |
| [1:00:32](https://www.youtube.com/watch?v=buptHUzDKcE&t=3632s) | **Comparación de MC y TD en el ejemplo de Baird** | Se calcula a mano la actualización de pesos en el ejemplo de Baird y se observa que TD cambia los pesos menos que Monte Carlo. |
| [1:04:17](https://www.youtube.com/watch?v=buptHUzDKcE&t=3857s) | **Error MSVE con representación tabular y factor 1/(1-γ)** | Se discute que con representación tabular ambos métodos convergen al valor correcto y que TD queda dentro de un factor 1/(1-γ) del mínimo error. |
| [1:10:02](https://www.youtube.com/watch?v=buptHUzDKcE&t=4202s) | **Control con aproximación y deadly triad** | Se extienden SARSA y Q-learning a funciones Q lineales sobre features de estado-acción y se advierte que la combinación de aproximación, bootstrapping y off-policy puede fallar. |
| [1:13:44](https://www.youtube.com/watch?v=buptHUzDKcE&t=4424s) | **Operador de Bellman como contracción o expansión** | Se explica que el backup de Bellman es una contracción, pero que la proyección sobre el espacio de funciones representables puede volverlo una expansión. |
| [1:16:24](https://www.youtube.com/watch?v=buptHUzDKcE&t=4584s) | **Divergencia off-policy en el ejemplo de Baird** | Se muestra que descartar datos inconsistentes con la política objetivo produce una distribución de estados distinta y los pesos pueden divergir. |
| [1:19:34](https://www.youtube.com/watch?v=buptHUzDKcE&t=4774s) | **Resumen de convergencia: tabular, lineal y no lineal** | Se resume que el caso tabular converge, el lineal puede oscilar o divergir en off-policy y el no lineal tiene pocas garantías, aunque hay trabajos recientes. |
| [1:21:06](https://www.youtube.com/watch?v=buptHUzDKcE&t=4866s) | **Proyección del error y cierre con homework 2** | Con la figura de Sutton y Barto se muestra la proyección de los backups sobre el plano de funciones lineales y se cierra indicando qué implementar en el homework 2. |
