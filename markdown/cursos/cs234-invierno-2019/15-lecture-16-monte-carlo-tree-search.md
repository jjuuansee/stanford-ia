# Lecture 16 - Monte Carlo Tree Search

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 15 de 15 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=vDF1BYWhqL8)

## Resumen

La clase cierra el curso de Reinforcement Learning de Stanford con una introducción a Monte Carlo Tree Search (MCTS), el método de búsqueda detrás de AlphaGo. Antes repasa el aprendizaje de modelos (model-based RL), sus ventajas y riesgos, y cómo usar un modelo aprendido para planificar. Termina con el caso del juego de Go, la importancia del self-play y un cierre con los aprendizajes clave del curso.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Model-based reinforcement learning, Planning con modelo aprendido, Certainty equivalence model, Simulation-based search, Expectimax tree, Monte Carlo Tree Search (MCTS), Tree policy y rollout policy, Upper Confidence Tree (UCT), Self-play, Exploración vs explotación, Zero-shot transfer con modelo de dinámica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=4s) | **Entregas, posters y fechas del curso** | Se recuerdan las fechas de entrega del proyecto y del poster, la falta de late days y el cierre de office hours, además de los resultados del quiz. |
| [01:38](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=98s) | **Motivación: AlphaGo y model-based RL** | Se presenta a AlphaGo como logro clave de la IA, se explica por qué MCTS es relevante y se introduce el aprendizaje de modelos del mundo. |
| [05:19](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=319s) | **Ciclo model-based, ventajas y errores compuestos** | Se describe el ciclo experiencia, modelo, planificación y acción, junto con las ventajas de los modelos y el riesgo de errores que se acumulan. |
| [11:03](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=663s) | **Aprendizaje del modelo por máxima verosimilitud** | Se formaliza el modelo de transición y recompensa como problema supervisado y se muestra cómo estimarlo por conteo en el caso tabular. |
| [15:58](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=958s) | **Monte Carlo vs TD en el ejemplo AB** | Se compara Monte Carlo con TD sobre el ejemplo AB, mostrando que TD equivale al modelo de certeza y que Monte Carlo no asume Markov. |
| [19:45](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=1185s) | **Datos simulados y confianza en el modelo** | Se muestra cómo generar experiencia sintética desde el modelo estimado y se discute el riesgo de sobreconfianza al tratarla como real. |
| [29:14](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=1754s) | **Precisión predictiva vs calidad para decidir** | Se explica que un modelo más preciso en predicción puede decidir peor, y que conviene identificar qué features importan para la utilidad. |
| [31:17](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=1877s) | **Forward search, expectimax y simulation-based search** | Se describe la búsqueda hacia adelante con árboles expectimax (max sobre acciones, esperanza sobre estados) y su versión basada en simulaciones con una política. |
| [42:04](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=2524s) | **Idea central de MCTS: árbol parcial** | Se presenta MCTS como forma intermedia entre expectimax completo y un solo paso de mejora de política, construyendo el árbol de forma parcial por rollouts. |
| [48:21](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=2901s) | **UCT: bandits optimistas en cada nodo** | Se explica la tree policy UCT, que trata cada nodo como un bandit con optimismo ante la incertidumbre, y se discute su relación con exploración y explotación. |
| [52:41](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=3161s) | **Go y MCTS paso a paso** | Se describe el juego de Go como problema de gran espacio de búsqueda y se muestra cómo MCTS hace rollouts, expande el árbol y propaga valores hacia la raíz. |
| [57:31](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=3451s) | **Self-play y recompensas escasas** | Se explica por qué el self-play ayuda con recompensas muy escasas, funciona como curriculum y podría aplicarse a otros dominios. |
| [1:00:42](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=3642s) | **Ventajas de MCTS y bandits en nodos** | Se resaltan la eficiencia muestral, el carácter anytime y paralelizable de MCTS, y se discute cuándo el optimismo en cada nodo no es lo más eficiente. |
| [1:03:23](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=3803s) | **Cierre: aprendizajes clave del curso** | Se repasan las diferencias de RL frente a supervisado y planificación, la formulación de problemas, los algoritmos y el desafío de exploración y explotación. |
| [1:05:30](https://www.youtube.com/watch?v=vDF1BYWhqL8&t=3930s) | **Próximos cursos, aplicaciones y encuesta final** | Se mencionan otros cursos de RL, el potencial de aplicaciones fuera de juegos con enfoque seguro y responsable, y se pide completar la encuesta de evaluación. |
