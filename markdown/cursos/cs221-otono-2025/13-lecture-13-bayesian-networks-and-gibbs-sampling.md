# Lecture 13: Bayesian Networks and Gibbs Sampling

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 13 de 20 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=Dk7Kqqehzjk)

## Resumen

Clase de CS221 sobre Bayesian networks: repasa la inferencia exacta y el rejection sampling, y presenta Gibbs sampling como alternativa incremental, junto con el Markov blanket para hacerlo más eficiente. Compara cuándo fallan cada uno de los dos métodos y cierra con independencia y conditional independence en el grafo, incluyendo el algoritmo para decidirlas.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Bayesian network, joint distribution, probabilistic inference, rejection sampling, Gibbs sampling, MCMC, Markov blanket, conditional independence, explaining away, marginalización, probabilistic program

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Dk7Kqqehzjk) | **Repaso de Bayesian networks y ejemplo de la alarma** | Se repiten los cuatro pasos para definir una red (variables, grafo, local conditional distributions, joint) con el ejemplo burglary/earthquake/alarm. |
| [06:05](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=365s) | **Inferencia exacta: condicionar y marginalizar** | Se calcula P(B \| A=1) sobre el tensor conjunto con slicing, marginalización y normalización, y se nota que escala exponencialmente. |
| [10:26](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=626s) | **Probabilistic programs y rejection sampling** | Se retoma el programa probabilístico como forma de muestrear y el algoritmo de rejection sampling, cuyo problema es que rechaza mucho si la evidencia es rara. |
| [15:45](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=945s) | **Idea general de Gibbs sampling y MCMC** | Se contrastan muestras independientes de rejection sampling con muestras correlacionadas pero sin rechazo de Gibbs sampling, un caso de Markov chain Monte Carlo. |
| [18:54](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=1134s) | **Ejemplo del teléfono descompuesto** | Se modela una cadena A→B→C con ruido y se estima P(A \| C=1) con rejection sampling como línea base. |
| [22:38](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=1358s) | **Gibbs sampling paso a paso** | Se calcula la distribución condicional de una variable dado el resto usando la joint, se muestrea un nuevo valor y se recorren las variables en round robin. |
| [34:15](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=2055s) | **Visualización, conteo y costo computacional** | Se dibuja la secuencia de muestras, se estima la probabilidad contando valores de la query y se analiza el tiempo de ejecución. |
| [39:20](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=2360s) | **Markov blanket y optimización de Gibbs** | Se muestra que solo importan los factores que tocan a la variable (padres, hijos y co-padres), lo que acelera el cálculo sin cambiar el resultado. |
| [49:30](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=2970s) | **Gibbs sampling en la red de la alarma** | Se aplica el algoritmo al ejemplo de burglary/earthquake y se observa que las estimaciones son ruidosas respecto al valor exacto de 0.51. |
| [51:06](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=3066s) | **Cuándo fallan rejection y Gibbs sampling** | Rejection sampling sufre con evidencia rara y Gibbs con variables muy correlacionadas, donde se queda atascado; se menciona Metropolis-Hastings y mixing times. |
| [58:41](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=3521s) | **Independencia y estructura del grafo** | Se define independencia y se analizan casos simples: sin arista, con arista, estructura colisionadora (A→C←B) y estructura de causa común (A←C→B). |
| [1:07:19](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=4039s) | **Conditional independence y explaining away** | Se contrastan los dos casos clave: independientes marginalmente pero no condicionalmente (alarma) y al revés (causa común), conectándolo con explaining away. |
| [1:11:33](https://www.youtube.com/watch?v=Dk7Kqqehzjk&t=4293s) | **Algoritmo gráfico y resumen final** | Se presenta el procedimiento de sombrear, quitar hojas, casar padres y buscar caminos, con ejemplos de diagnóstico médico, y se resume la clase adelantando el aprendizaje de parámetros. |
