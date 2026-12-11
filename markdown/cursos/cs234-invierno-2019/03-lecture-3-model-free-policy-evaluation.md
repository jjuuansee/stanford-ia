# Lecture 3 -  Model-Free Policy Evaluation

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 3 de 15 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=dRIhrn8cc9w)

## Resumen

La clase introduce la evaluación de políticas sin modelo (model-free policy evaluation) en procesos de decisión de Markov. Repasa dynamic programming cuando se conoce el modelo y luego compara Monte Carlo y temporal difference learning en cuanto a sesgo, varianza, consistencia y uso de bootstrapping. Cierra con un ejemplo en modo batch que muestra cómo TD y Monte Carlo pueden converger a estimaciones distintas.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Policy evaluation, Dynamic programming con modelo conocido, Bootstrapping, Monte Carlo policy evaluation, First-visit y every-visit Monte Carlo, Sesgo, varianza y consistencia de estimadores, Temporal difference learning (TD(0)), TD error, Supuesto de Markov, Setting batch / offline, Certainty equivalence, Mars Rover (ejemplo didáctico)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=4s) | **Repaso de MDPs y el problema de policy evaluation** | Se recuerdan los procesos de Markov, las recompensas y dinámicas, y la necesidad de evaluar una política para mejorarla. |
| [01:38](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=98s) | **Retorno, función de valor y función Q** | Se repasan la definición del retorno descontado, la función de valor de estado y la función Q con su uso en policy improvement. |
| [03:43](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=223s) | **Dynamic programming para evaluar políticas** | Se explica cómo iterar la función de valor cuando se conocen el modelo de transición y de recompensas, y el criterio de convergencia. |
| [08:26](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=506s) | **Bootstrapping y árbol de futuros posibles** | Se interpreta DP como una expectativa sobre un árbol de trayectorias que se aproxima usando el valor de la iteración anterior. |
| [12:42](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=762s) | **Idea general de Monte Carlo policy evaluation** | Se define el valor como el promedio de retornos de trayectorias muestreadas, sin modelo y sin bootstrapping, válido solo en tareas episódicas. |
| [15:20](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=920s) | **Algoritmo first-visit Monte Carlo** | Se presenta el pseudocódigo que usa solo la primera visita a cada estado en un episodio y promedia los retornos. |
| [18:28](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=1108s) | **Sesgo, varianza y error cuadrático medio** | Se definen sesgo, varianza, MSE y consistencia para estimadores estadísticos, y se aplican al estimador de Monte Carlo. |
| [21:03](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=1263s) | **Every-visit Monte Carlo y su sesgo** | Se compara usar todas las visitas a un estado con usar solo la primera, mostrando que la versión every-visit es sesgada pero suele tener menor varianza. |
| [26:22](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=1582s) | **Actualización incremental y no estacionariedad** | Se muestra la forma incremental con tasa alpha, que equivale a every-visit con 1/N, y por qué alpha constante sirve en dominios no estacionarios. |
| [27:53](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=1673s) | **Ejercicio con Mars Rover y Monte Carlo** | Se calculan a mano los valores de first-visit y every-visit Monte Carlo para una trayectoria del Mars Rover, con gamma igual a uno. |
| [34:10](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=2050s) | **Limitaciones de Monte Carlo: varianza y episodios** | Se discute la alta varianza, la necesidad de procesos que terminen y el rol del factor gamma en procesos con ciclos. |
| [37:50](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=2270s) | **Temporal difference learning como híbrido** | Se introduce TD como combinación de muestreo de Monte Carlo y bootstrapping de dynamic programming, sin modelo explícito. |
| [40:25](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=2425s) | **Regla de actualización TD y TD error** | Se escribe la actualización TD(0) con un solo paso muestreado y se define el TD error como diferencia entre el target y la estimación actual. |
| [44:16](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=2656s) | **Convergencia, tasa de aprendizaje y sesgo de TD** | Se analiza la necesidad de decaer alpha para converger y por qué el bootstrapping introduce sesgo, aunque reduce la varianza. |
| [47:00](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=2820s) | **Ejemplo Mars Rover con TD(0)** | Se recorre paso a paso la actualización TD sobre la misma trayectoria y se compara con Monte Carlo, notando que solo cambia el estado final. |
| [52:19](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3139s) | **Relación con Q-learning y uso de replay buffers** | Se conecta TD con Q-learning como su análogo para control y se discute el orden de las tuplas y el uso de replay buffers. |
| [55:28](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3328s) | **TD como puente entre DP y Monte Carlo** | Se resume que TD bootstrapea como DP y muestrea como Monte Carlo, y que la elección depende de datos, cómputo y memoria. |
| [57:02](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3422s) | **Comparación de propiedades entre los tres métodos** | Se completa una tabla con uso sin modelo, dominios continuos, supuesto de Markov, convergencia y sesgo para DP, Monte Carlo y TD. |
| [1:01:08](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3668s) | **Consistencia frente a insesgadez y estimadores no convergentes** | Se distingue entre estimador insesgado para datos finitos y consistente para datos infinitos, y se menciona que en función de aproximación algunos métodos ni convergen. |
| [1:04:19](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3859s) | **Por qué TD es sesgado y trade-offs generales** | Se explica que el sesgo de TD viene de bootstrapear con un valor incorrecto, y se resumen los trade-offs de sesgo, varianza, eficiencia de datos y cómputo. |
| [1:05:22](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=3922s) | **Evaluación batch y ejemplo de Sutton y Barto** | Se plantea el escenario offline con ocho episodios reutilizables, donde se calcula el valor de B bajo Monte Carlo. |
| [1:09:36](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=4176s) | **Monte Carlo, TD y máxima verosimilitud en batch** | Se muestra que Monte Carlo da V(A)=0 mientras TD da 3/4 porque aprovecha la estructura de Markov, y que TD equivale a DP con el modelo de máxima verosimilitud. |
| [1:12:48](https://www.youtube.com/watch?v=dRIhrn8cc9w&t=4368s) | **Cierre y anuncio del tema de control** | Se cierra la clase mencionando que la próxima sesión tratará control, es decir, cómo aprender la política óptima. |
