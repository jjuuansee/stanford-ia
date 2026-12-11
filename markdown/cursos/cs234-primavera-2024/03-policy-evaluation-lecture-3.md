# Policy Evaluation · Lecture 3

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 3 de 16 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=jjq51TRNVvk)

## Resumen

La clase es la continuación de la lección sobre MDPs tabulares, centrada en evaluar una política fija a partir de la experiencia directa, sin modelo de dinámica ni de recompensa. Se comparan Monte Carlo, TD(0) y certainty equivalence según consistencia, sesgo, varianza y eficiencia de datos, y se muestra con un ejemplo de batch que cada método puede converger a cosas distintas con datos finitos.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Policy evaluation, Monte Carlo policy evaluation, TD(0) y TD target, Bootstrapping, Sesgo, varianza y consistencia, First-visit vs every-visit MC, Incremental MC y learning rate, Certainty equivalence (MLE MDP), Batch policy evaluation, Mars Rover (ejemplo)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jjq51TRNVvk) | **Repaso de convergencia en value y policy iteration** | Se discuten las preguntas de la encuesta sobre MDPs y se muestra con un ejemplo de un solo estado que value iteration puede necesitar muchas más iteraciones que policy iteration. |
| [08:35](https://www.youtube.com/watch?v=jjq51TRNVvk&t=515s) | **Introducción sin modelos y logística de proyectos** | Se presenta el objetivo de aprender por experiencia sin dinámica ni recompensa conocidas, y después se dan anuncios de office hours y pautas para los proyectos. |
| [10:40](https://www.youtube.com/watch?v=jjq51TRNVvk&t=640s) | **Policy evaluation: retorno, valor y bootstrapping** | Se recuerdan las definiciones de G, V y Q para una política fija y se repasa la evaluación con modelo, donde se usa el valor estimado del siguiente estado. |
| [14:20](https://www.youtube.com/watch?v=jjq51TRNVvk&t=860s) | **Monte Carlo policy evaluation y sus supuestos** | Se estima el valor promediando retornos de episodios simulados, sin asumir que el sistema es Markov, y se aclara que solo aplica a tareas episódicas. |
| [17:34](https://www.youtube.com/watch?v=jjq51TRNVvk&t=1054s) | **Monte Carlo: first-visit, every-visit e incremental** | Se comparan las variantes que actualizan con la primera visita, con todas las visitas o de forma incremental con learning rate, y se discute el efecto de los estados raros. |
| [25:27](https://www.youtube.com/watch?v=jjq51TRNVvk&t=1527s) | **Árboles de expectativa y Monte Carlo tree search** | Se representa la evaluación como un árbol de expectimax que Monte Carlo aproxima por muestreo, y se conecta con Monte Carlo tree search y AlphaGo. |
| [29:37](https://www.youtube.com/watch?v=jjq51TRNVvk&t=1777s) | **Consistencia, sesgo y varianza de los estimadores** | Se definen sesgo, varianza, error cuadrático medio y consistencia, y se evalúa si first-visit, every-visit e incremental MC cumplen cada propiedad. |
| [36:49](https://www.youtube.com/watch?v=jjq51TRNVvk&t=2209s) | **Temporal difference learning: idea y TD target** | Se introduce TD(0) como una combinación de muestreo y bootstrapping que actualiza el valor después de cada transición, sin esperar al final del episodio. |
| [41:36](https://www.youtube.com/watch?v=jjq51TRNVvk&t=2496s) | **Ejemplo de TD(0) en el Mars Rover** | Se recorre paso a paso una trayectoria fija con inicialización en cero para ver cómo se propagan los valores, comparando con el resultado de Monte Carlo. |
| [47:25](https://www.youtube.com/watch?v=jjq51TRNVvk&t=2845s) | **Learning rate, estocasticidad y TD(n)** | Se discute cómo alpha afecta la convergencia en MDPs estocásticos y deterministas, y se mencionan métodos intermedios que mezclan retornos parciales y bootstrapping. |
| [1:01:44](https://www.youtube.com/watch?v=jjq51TRNVvk&t=3704s) | **Certainty equivalence con modelos de máxima verosimilitud** | Se estiman el modelo de dinámica y de recompensa por conteos sobre los datos y se resuelve con programación dinámica, lo que es muy eficiente en datos pero costoso computacionalmente. |
| [1:05:30](https://www.youtube.com/watch?v=jjq51TRNVvk&t=3930s) | **Batch policy evaluation: el ejemplo de Sutton y Barto** | Se presentan ocho episodios fijos y se plantea qué valores de A y B convergen TD y Monte Carlo al repetir las actualizaciones sobre el mismo batch. |
| [1:11:26](https://www.youtube.com/watch?v=jjq51TRNVvk&t=4286s) | **Qué converge MC y TD con datos finitos** | Se muestra que Monte Carlo minimiza el error cuadrático sobre los retornos observados, mientras TD converge al resultado del MDP de máxima verosimilitud al aprovechar la propiedad de Markov. |
| [1:19:22](https://www.youtube.com/watch?v=jjq51TRNVvk&t=4762s) | **Cierre y adelanto: control y function approximation** | Se resume la evaluación tabular y se anuncia que la próxima clase verá control y aproximación de funciones. |
