# Stanford Seminar - Why would we want a multi-agent system unstable

**Videos sueltos de IA** · Clase 50 de 98 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=PXzdn-Ig904)

## Resumen

La charla, dada por un investigador de la Universidad de Michigan, analiza sistemas multiagente en los que cada agente debe evitar colisiones sin una comunicación central. Se presentan las control barrier functions (CBF) como filtro de seguridad y se estudia por qué ciertos algoritmos se traban en gridlock, mientras que otros, con modos inestables, negocian mejor. La conclusión principal es que una cierta inestabilidad entre agentes puede ser deseable para resolver conflictos de paso.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Control barrier functions (CBF), Sistemas multiagente, Programa cuadrático (QP), Convexidad vs. no convexidad, Co-optimización, Reciprocal collision avoidance, Gridlock (bloqueo mutuo), Estabilidad de equilibrios e inestabilidad, Retardo de comunicación y filtrado, Robust CBF (perturbaciones), Dynamic window, Sistemas holonómicos vs. no holonómicos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PXzdn-Ig904) | **Presentación y agenda de la charla** | El expositor introduce la charla, sus datos de contacto y el recorrido general por CBF, multiagentes y análisis de estabilidad. |
| [00:41](https://www.youtube.com/watch?v=PXzdn-Ig904&t=41s) | **Por qué querer inestabilidad en los lazos** | Se plantea la pregunta central de por qué sería deseable un lazo de realimentación inestable y se relaciona la fluidez de movimiento con la estabilidad de los lazos entre agentes. |
| [01:45](https://www.youtube.com/watch?v=PXzdn-Ig904&t=105s) | **Complejidad computacional y convexidad** | Se compara la escalabilidad de los enfoques descentralizados, centralizados y de co-optimización según el número de agentes, y por qué la convexidad es clave. |
| [04:21](https://www.youtube.com/watch?v=PXzdn-Ig904&t=261s) | **Definición de control barrier functions** | Se introduce la condición de barrera H-punto + lambda H > 0, que garantiza que el estado se mantenga dentro de un conjunto seguro. |
| [06:25](https://www.youtube.com/watch?v=PXzdn-Ig904&t=385s) | **CBF como filtro de seguridad cuadrático** | La CBF se usa como filtro que corrige una acción nominal resolviendo un QP convexo, sin parámetros adicionales de ajuste. |
| [08:00](https://www.youtube.com/watch?v=PXzdn-Ig904&t=480s) | **Robustez frente a perturbaciones e incertidumbre** | Se agranda la región segura para absorber perturbaciones acotadas y se define la robust control barrier function con el peor caso de perturbación. |
| [09:33](https://www.youtube.com/watch?v=PXzdn-Ig904&t=573s) | **Barreras para paredes, obstáculos y márgenes** | Se explica cómo construir barreras para paredes, patas de mesa y robots, incluyendo márgenes de seguridad y sistemas de orden superior. |
| [12:41](https://www.youtube.com/watch?v=PXzdn-Ig904&t=761s) | **Experimento con vehículo real y sillas** | Se muestra un vehículo que esquiva sillas movidas en tiempo real, usando planificación nominal con pure pursuit y el filtro CBF. |
| [13:44](https://www.youtube.com/watch?v=PXzdn-Ig904&t=824s) | **Tráfico real y agentes con intenciones propias** | Se usa el video de tráfico en París para mostrar que no es posible predecir con certeza lo que harán los otros agentes en pocos segundos. |
| [14:48](https://www.youtube.com/watch?v=PXzdn-Ig904&t=888s) | **Trabajos previos: reciprocal collision avoidance** | Se revisan métodos como ORCA y el problema del robot congelado, donde optimizar sólo para uno mismo puede volver imposible el paso. |
| [16:23](https://www.youtube.com/watch?v=PXzdn-Ig904&t=983s) | **Algoritmos CBF multiagente: follower y reciprocal** | Se describen los algoritmos centralized follower, decentralized follower y reciprocal, con sus garantías de factibilidad y sus fallas de evitación de colisiones. |
| [20:08](https://www.youtube.com/watch?v=PXzdn-Ig904&t=1208s) | **Co-optimización frente al enfoque centralizado** | Se discute la co-optimización al estilo de Tesla y se propone un control centralizado con conjuntos de restricciones completos, aunque sin conocer las aceleraciones deseadas de los demás. |
| [21:12](https://www.youtube.com/watch?v=PXzdn-Ig904&t=1272s) | **PCCA: predictor-corrector con filtros** | Se presenta el algoritmo predictor-corrector para evitar colisiones (PCCA), que usa la CBF robusta y un filtro o retardo para romper el lazo algebraico, con cotas de error según el tiempo de muestreo. |
| [23:45](https://www.youtube.com/watch?v=PXzdn-Ig904&t=1425s) | **Simulaciones Monte Carlo y conteo de gridlocks** | Se comparan los métodos en simulaciones Monte Carlo, midiendo violaciones de seguridad tiempo de cruce y cantidad de bloqueos. |
| [26:52](https://www.youtube.com/watch?v=PXzdn-Ig904&t=1612s) | **Análisis de estabilidad: por qué no se traba** | Se simplifica el problema a un solo grado de libertad en una intersección y se muestra que el equilibrio del algoritmo centralizado es inestable, por eso casi nunca se bloquea. |
| [32:36](https://www.youtube.com/watch?v=PXzdn-Ig904&t=1956s) | **Instabilidad exponencial y parámetros de diseño** | Se muestra que la inestabilidad depende de qué tan rápido quiere ir cada agente y no de los parámetros de diseño lambda o tiempo de muestreo. |
| [36:13](https://www.youtube.com/watch?v=PXzdn-Ig904&t=2173s) | **Modos estables indeseables y dynamic window** | Se argumenta que la estabilidad no siempre es buena: los algoritmos estables pueden producir danza recíproca y el dynamic window choca por cambios bruscos de decisión. |
| [37:48](https://www.youtube.com/watch?v=PXzdn-Ig904&t=2268s) | **Intersección con cuatro vehículos y comparación de ancho de banda** | Se muestran simulaciones de cuatro vehículos sin prioridad ni comunicación, comparando ancho de banda bajo y alto, y cómo cambia la velocidad de negociación. |
| [41:01](https://www.youtube.com/watch?v=PXzdn-Ig904&t=2461s) | **Conclusiones: instabilidad como recurso para negociar** | Se resume que la inestabilidad parece esencial para la negociación entre agentes, aunque todavía no se sabe cómo diseñar algoritmos inestables de forma controlada. |
| [42:34](https://www.youtube.com/watch?v=PXzdn-Ig904&t=2554s) | **Preguntas: holonómicos, no holonómicos y asimetrías** | En la ronda de preguntas se discute el impacto de la holonomía, la geometría de los agentes, las ponderaciones distintas y el caso del camión en las rotondas. |
