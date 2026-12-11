# Part 9 · Future Research Areas

**CS329A — Self-Improving AI Agents** · Clase 9 de 9 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=AyO6wyu4DEg)

## Resumen

Clase de cierre de CS329A: repasa el curso (test-time y train-time scaling, evolución, tool-use, retrieval, planning) y presenta áreas de investigación futuras. Se ven tres papers sobre diversidad de reasoning chains, verificación y propuesta autónoma de tareas, luego un estudio sobre eficiencia de inferencia local (intelligence per watt) y direcciones abiertas como continual learning.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** Self-improvement loop, Test-time scaling, Multi-agent fine-tuning, Diversidad de reasoning chains, Meta-verification, DeepSeekMath-V2, Absolute Zero (proposer/solver), Curriculum learning, Synthetic data flywheel, Intelligence per watt, Inferencia local vs cloud, Continual learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=AyO6wyu4DEg) | **Repaso del curso y qué es un agente** | Se recorren los temas del trimestre (test-time/train-time scaling, open-endedness, tool-use, retrieval, planning) y se recuerda cómo un agente generaliza a un LLM con workflows, verifiers y búsqueda. |
| [04:22](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=262s) | **Motivación de las áreas de investigación futuras** | Se plantean los tres cuellos de botella (diversidad, verificación, selección de datos) y el eje de eficiencia de la inteligencia. |
| [06:57](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=417s) | **Multi-agent fine-tuning y diversidad de razonamiento** | Agentes generadores y críticos entrenados con debate y votación por mayoría evitan que el fine-tuning con datos sintéticos se estanque por falta de diversidad. |
| [14:18](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=858s) | **Verificación y DeepSeekMath-V2** | Un verifier y un meta-verifier entrenados sin soluciones de referencia permiten un loop generador-verificador para demostraciones matemáticas, rompiendo el cuello de botella de verificación. |
| [22:52](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1372s) | **Absolute Zero: el modelo propone sus tareas** | Un mismo modelo propone y resuelve tareas de código (deducción, abducción, inducción) con recompensa por dificultad moderada, logrando curriculum learning sin datos humanos. |
| [31:41](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1901s) | **Síntesis: synthetic data, generalización y dominios no verificables** | Se conecta con SWiRL, se resumen diversidad, verificación y selección de datos, y se discuten dominios difíciles de verificar y reward models que predicen simulaciones. |
| [39:49](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2389s) | **Costo de la inteligencia: eficiencia y demanda de compute** | Se introduce el trabajo sobre la explosión de demanda de compute en cloud y la energía necesaria para servirla. |
| [43:06](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2586s) | **Tipos de consultas y aceleradores locales** | La mayoría de las consultas a chatbots son simples y resolubles por modelos chicos, mientras la memoria de los aceleradores locales crece rápido. |
| [45:48](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2748s) | **Intelligence per watt: metodología y resultados** | Se define la métrica y se muestra que los modelos locales resuelven ~88.7% de las consultas, con mejora de 5.3x en dos años por modelos y hardware. |
| [51:49](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=3109s) | **Direcciones abiertas: continual learning e infraestructura** | Se plantean preguntas sobre principios del test-time scaling, continual learning, infra para test-time scaling, serving híbrido local/cloud y optimización por energía. |
| [58:52](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=3532s) | **Preguntas: memoria vs pesos y entornos** | Se discute si el continual learning pasa por memoria o actualización de pesos, in-context learning, cartridges y cómo se crean entornos para agentes. |
| [1:05:41](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=3941s) | **Cierre del curso** | Las docentes agradecen a la clase y desean éxito en los proyectos y pósters. |
