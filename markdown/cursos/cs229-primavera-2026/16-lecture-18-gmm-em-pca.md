# Lecture 18: GMM (EM), PCA

**CS229 — Machine Learning (Primavera 2026)** · Clase 16 de 17 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=xveNBYVTrqw)

## Resumen

Primera clase de reinforcement learning del curso: se introducen el marco de Markov decision processes (estados, acciones, dinámicas de transición, reward, discount factor), la value function y la ecuación de Bellman. Al final se deriva el algoritmo policy gradient (REINFORCE) con el truco del log-derivative, que es la base para entrenar LLMs con RL.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** sequential decision making, exploration vs exploitation, Markov decision process, transition dynamics, reward y reward shaping, discount factor, policy, value function, ecuación de Bellman, policy gradient (REINFORCE), log-derivative trick, reducción de varianza

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xveNBYVTrqw) | **Introducción al reinforcement learning** | Se presenta el plan: RL básico hoy con robótica como ejemplo y RL para LLMs la semana próxima, con policy gradient como algoritmo central. |
| [01:08](https://www.youtube.com/watch?v=xveNBYVTrqw&t=68s) | **Decisiones secuenciales y exploración vs explotación** | Se explica qué significa tomar decisiones secuenciales con consecuencias futuras y el trade-off entre exploration y exploitation. |
| [04:46](https://www.youtube.com/watch?v=xveNBYVTrqw&t=286s) | **Aprender de reward sin supervisión** | En RL no hay acciones óptimas etiquetadas: se aprende de un reward escalar y de datos que el propio agente recolecta por prueba y error. |
| [07:22](https://www.youtube.com/watch?v=xveNBYVTrqw&t=442s) | **MDP: estados y acciones** | Se introduce el Markov decision process con el ejemplo de un robot en una cinta 1D, definiendo el conjunto de estados y de acciones. |
| [12:09](https://www.youtube.com/watch?v=xveNBYVTrqw&t=729s) | **Transition dynamics e interacción con el entorno** | Se define la distribución de probabilidad del próximo estado dado estado y acción, y el ciclo de interacción agente-entorno. |
| [18:10](https://www.youtube.com/watch?v=xveNBYVTrqw&t=1090s) | **Función de reward y reward shaping** | Se define el reward como función del estado, cómo codificar una meta y los riesgos y beneficios del reward shaping. |
| [25:27](https://www.youtube.com/watch?v=xveNBYVTrqw&t=1527s) | **Trayectorias, return y discount factor** | Se define el return de una trayectoria como suma de rewards descontados con gamma, que además acota el payoff en horizontes infinitos. |
| [29:39](https://www.youtube.com/watch?v=xveNBYVTrqw&t=1779s) | **MDP completo y preguntas sobre el estado** | Se resume el MDP como tupla y se discute cómo definir el espacio de estados en casos reales como drones, incluso continuos. |
| [32:21](https://www.youtube.com/watch?v=xveNBYVTrqw&t=1941s) | **Propiedad de Markov y policy** | Por la propiedad de Markov la acción óptima depende solo del estado actual, lo que lleva al concepto de policy determinística y aleatorizada. |
| [39:49](https://www.youtube.com/watch?v=xveNBYVTrqw&t=2389s) | **Value function y política óptima** | Se definen V^pi, V* y la política óptima como el argmax del return esperado desde cada estado. |
| [43:12](https://www.youtube.com/watch?v=xveNBYVTrqw&t=2592s) | **Ecuación de Bellman** | Se deriva la recursión de V^pi con la idea de la suma geométrica y se ve que es un sistema lineal de ecuaciones resoluble. |
| [55:44](https://www.youtube.com/watch?v=xveNBYVTrqw&t=3344s) | **Policy gradient: parametrización de la política** | Se presenta REINFORCE, que usa una policy estocástica parametrizada por una red neuronal y maximiza el return esperado eta(theta). |
| [1:01:11](https://www.youtube.com/watch?v=xveNBYVTrqw&t=3671s) | **Truco del log-derivative para el gradiente** | Como theta aparece en la distribución de muestreo y no en la función, se reescribe el gradiente con el log-derivative trick como una esperanza estimable por sampling. |
| [1:09:15](https://www.youtube.com/watch?v=xveNBYVTrqw&t=4155s) | **Estimador final y simplificación del gradiente** | Se aplica la fórmula a las trayectorias, se descartan los términos de transition dynamics que no dependen de theta y queda un estimador computable. |
| [1:14:08](https://www.youtube.com/watch?v=xveNBYVTrqw&t=4448s) | **Preguntas: sampling y varianza** | Se aclara que no se enumeran todas las trayectorias sino que se samplean algunas, y que la varianza se reducirá la próxima clase. |
