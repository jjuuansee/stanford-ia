# Lecture 18: Frontiers

**CS224R — Deep Reinforcement Learning** · Clase 19 de 19 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=FacJ_1tTSx4)

## Resumen

Última clase del curso de Deep RL de Stanford. Primero se repasan problemas abiertos del campo (definición de recompensas, uso de conocimiento previo, world models, escalado, seguridad, calibración y evaluación) y después se da una guía práctica de cómo hacer investigación: elegir problemas, manejar el riesgo, depurar, comunicar los resultados y mantener la confianza.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Preference optimization, Reward shaping y verificación, Pre-training vs. inicialización del replay buffer, Action-conditioned video models, Value functions a gran escala, Batch online RL, Diffusion policies, Calibración tras RLHF, Evaluación offline de políticas, Front-loading del riesgo, Research problem-driven vs. idea-driven, Sunk cost fallacy y pivoteo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FacJ_1tTSx4) | **Introducción a los problemas abiertos** | Se presentan tres categorías de desafíos: definición del problema, métodos, y despliegue y evaluación. |
| [01:07](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=67s) | **Recompensas difíciles de definir** | Se muestran los problemas de la preference optimization en chatbots, la personalización, la robótica, las recomendaciones de YouTube y el razonamiento científico, donde las recompensas son ambiguas o no existen. |
| [07:56](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=476s) | **Aprovechar datos y conocimiento previos** | Se discute cuándo el pre-training puede ser demasiado restrictivo y cómo ir más allá de lo que saben los humanos. |
| [11:07](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=667s) | **World models y video generation para robótica** | Se explican los límites de los modelos de video condicionados por acciones y la alternativa de planificar en el espacio de video con una policy goal-conditioned. |
| [14:16](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=856s) | **Escalar RL: horizontes largos y batch online** | Se tratan los value functions a gran escala, la recolección de datos en batch o asíncrona, las diffusion policies y el offline RL. |
| [19:31](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=1171s) | **Seguridad y exploración segura** | Se plantea la dificultad de garantizar seguridad en dominios críticos y la necesidad de aprender qué es inseguro sin datos dañinos ni labeling traumático. |
| [24:18](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=1458s) | **Alucinaciones, colaboración humano-IA y calibración** | Se ve que los humanos con asistentes de IA rinden peor que la IA sola y que el RL deteriora la calibración de los modelos. |
| [27:32](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=1652s) | **Alta confiabilidad sin supervisión humana** | Se discute cómo lograr sistemas muy confiables cuando no hay una persona verificando cada decisión. |
| [29:06](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=1746s) | **Evaluación de políticas en RL** | Se explica por qué no hay métricas offline confiables en RL, con el ejemplo del rollback del modelo adulador de ChatGPT. |
| [32:13](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=1933s) | **Preguntas: por qué RLHF desajusta la calibración** | Se explica que el RL sharpens la distribución y fomenta la sobreconfianza porque las preferencias premian la confianza. |
| [33:52](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=2032s) | **Cómo hacer investigación: contexto y realidades** | Se cuenta el camino personal a la investigación y se explica que pocas ideas funcionan y que la investigación es incremental. |
| [38:38](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=2318s) | **Elegir qué problema atacar** | Se plantea que un buen proyecto necesita un problema importante y un plan, y se compara el enfoque idea-driven con el problem-driven, buscando el bottleneck. |
| [44:59](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=2699s) | **Cruzar fronteras temáticas y no ser perfeccionista** | Se cuenta la historia del video generation model durante la pasantía y se recomienda no encasillarse en un área. |
| [48:09](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=2889s) | **Manejar el riesgo y iterar rápido** | Se recomienda poner el riesgo al principio, testear los core unknowns con experimentos simples e iterar sobre muchas ideas. |
| [54:54](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=3294s) | **Depurar, simplificar y decidir pivotar** | Se aconseja empezar desde algo que funcione, simplificar el problema, revisar supuestos, reducir el alcance y evitar la sunk cost fallacy. |
| [1:01:14](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=3674s) | **Preguntas sobre velocidad y rigor en evaluación** | Se discute el equilibrio entre publicar rápido por miedo a que te adelanten y ejecutar y evaluar bien. |
| [1:03:52](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=3832s) | **Cómo compartir la investigación** | Se explica que el impacto requiere difundir el conocimiento y se dan consejos de comunicación clara, práctica y feedback. |
| [1:07:31](https://www.youtube.com/watch?v=FacJ_1tTSx4&t=4051s) | **Mentoría, confianza y reflexiones finales** | Se habla de apoyarse en mentores, mantener la confianza y por qué hoy es un excelente momento para investigar en deep RL. |
