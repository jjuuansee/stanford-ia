# Lecture 3: Full Cycle of a DL project

**CS230 — Deep Learning (Otoño 2025)** · Clase 3 de 9 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=MGqQuQEUXhk)

## Resumen

Andrew Ng recorre el ciclo completo de un proyecto de deep learning usando como ejemplo un sistema de reconocimiento facial para abrir puertas: especificar el problema, conseguir datos, diseñar y entrenar el modelo, hacer error analysis, deployar y monitorear. Insiste en que el desarrollo es empírico e iterativo y en priorizar la velocidad de iteración. También trata data drift, concept drift y el diseño de dashboards y alarmas para mantener el sistema.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** desarrollo iterativo y empírico, face recognition, Siamese network, velocidad de iteración, data-centric AI, error analysis, calidad vs. cantidad de datos, visual activity detection (VAD), edge vs. cloud, human-level performance, data drift y concept drift, dashboards y alarmas de monitoreo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MGqQuQEUXhk) | **Por qué los proyectos de IA son distintos** | A diferencia del software tradicional, en IA el código y los datos importan, y como no se sabe qué hay en los datos el desarrollo es iterativo y empírico, también con LLMs. |
| [04:16](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=256s) | **Más allá del modelo: el ciclo completo** | Muchos cursos se enfocan solo en entrenar modelos, pero un sistema real requiere especificar el problema, obtener datos, diseñar, entrenar, iterar, deployar y mantener. |
| [05:18](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=318s) | **Caso de estudio: face recognition con Siamese network** | Se presenta el ejemplo de desbloquear una puerta o validar una key card con una red Siamese que compara dos fotos y decide si son la misma persona. |
| [11:06](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=666s) | **Pregunta: cómo conseguir datos sin descargar de internet** | Los estudiantes proponen ideas (videos de streaming, cámara con opt-in, amigos, emails de Stanford) para recolectar fotos de caras rápidamente. |
| [16:08](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=968s) | **La velocidad de iteración guía la recolección** | Ng recomienda conseguir un dataset en uno o dos días, entrenar y descubrir qué falla, en lugar de invertir meses en datos cuyo valor se desconoce. |
| [22:28](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=1348s) | **Empirismo, prompts y desarrollo responsable** | Se aplica la misma lógica experimental a LLMs y a la seguridad: construir y probar en un sandbox antes de exponer el sistema al mundo. |
| [26:09](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=1569s) | **Error analysis y data-centric AI** | Se explica cómo usar el análisis de errores para decidir qué datos agregar, y por qué juntar más datos de todo tipo es ineficiente frente a datos de calidad dirigidos. |
| [31:23](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=1883s) | **Calidad de datos y distribución de entrenamiento** | Se discute que la calidad importa y que las redes grandes toleran datos algo fuera de distribución, a diferencia de lo que se creía hace 10-15 años. |
| [36:11](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=2171s) | **Deployment y arquitectura de inferencia** | El modelo se hostea en la nube o servidor local, pero streamear video 24/7 es costoso, por lo que se agrega un filtro previo de detección de actividad. |
| [39:52](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=2392s) | **VAD: umbral de píxeles vs. red chica** | Se compara un método simple de cambio de píxeles contra una red neuronal liviana, con opiniones y pros y contras de cada una desde la clase. |
| [48:05](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=2885s) | **Empezar rápido y aprender del sistema real** | Ng recomienda implementar primero lo más veloz, que enseña cosas como seleccionar frames nítidos antes de reconocer, y luego pasar a la red neuronal. |
| [52:56](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=3176s) | **Human-level performance como referencia** | Responde que el desempeño humano sirve como objetivo para diagnosticar bias y variance, y que en face recognition la IA ya supera a la mayoría de las personas. |
| [54:28](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=3268s) | **Monitoreo: data drift y concept drift** | Tras deployar, el mundo cambia (bufandas en invierno, semáforos en Texas), así que el trabajo es que el sistema funcione, no solo que rinda en el test set. |
| [59:44](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=3584s) | **Modelos simples frente a drift** | Un método con un solo parámetro es más robusto al cambio de distribución que una red con muchos parámetros que puede sobreajustar. |
| [1:01:21](https://www.youtube.com/watch?v=MGqQuQEUXhk&t=3681s) | **Dashboards, métricas y alarmas** | Se aconseja hacer brainstorming de fallas, armar muchos dashboards (reautenticación, latencia, tasa de aceptación), podar los aburridos y fijar alarmas con límites. |
