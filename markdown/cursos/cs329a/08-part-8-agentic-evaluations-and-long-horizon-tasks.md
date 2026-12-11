# Part 8 · Agentic Evaluations and Long Horizon Tasks

**CS329A — Self-Improving AI Agents** · Clase 8 de 9 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=8JAqLnTaZu4)

## Resumen

Clase sobre cómo evaluar agentes de IA en tareas de largo horizonte. Se analizan tres benchmarks: METR (duración de las tareas que un modelo completa con cierta confiabilidad), GDPVal (win rate contra profesionales en tareas económicamente valiosas) y DeepScholar-Bench (síntesis de investigación con citas verificables), junto con sus modos de falla y limitaciones.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** time horizon, tasa de éxito 50% vs 80%, HCAST y RE-Bench, GDPVal win rate, modos de falla de agentes, context engineering, instruction following, DeepScholar-Bench, verifiability de citas, retrieval quality, confiabilidad y error recovery, data contamination

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8JAqLnTaZu4) | **Introducción y experiencia con evaluaciones agénticas** | Se pregunta a la clase qué benchmarks agénticos usaron en sus proyectos y se presentan los tres papers de la clase. |
| [02:44](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=164s) | **Por qué medir capacidad e impacto económico** | Los benchmarks tradicionales de chatbots se saturan, así que se necesitan métricas de duración de tareas y de valor económico. |
| [04:23](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=263s) | **METR: horizonte temporal y suites de tareas** | Se describe cómo METR usa tiempos de profesionales humanos y las suites SWAA, HCAST y RE-Bench para ajustar una curva de éxito vs duración. |
| [07:31](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=451s) | **Ejemplos de tareas y baselines humanos** | La clase propone tareas a delegar y se explican los ejemplos de tareas y cómo se obtiene el tiempo humano de referencia. |
| [12:41](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=761s) | **Tendencias: duplicación cada siete meses** | El horizonte con 50% de éxito pasó de segundos con GPT-2 a casi una hora con Claude 3.7 Sonnet, duplicándose cada siete meses. |
| [15:22](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=922s) | **Qué impulsa la mejora: razonamiento, tools, contexto** | Se discuten razonamiento, código, uso de tools, recuperación de errores, planning y context engineering como motores del progreso. |
| [20:06](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=1206s) | **Confiabilidad al 80% y modos de falla** | Al exigir 80% de éxito el horizonte baja a minutos, y se analizan fallas como mal planning, mala elección de tools y loops repetitivos. |
| [25:22](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=1522s) | **Limitaciones del benchmark METR** | Se señalan sesgos en SWE-bench, tareas desordenadas y la diferencia entre contratistas y maintainers de un codebase. |
| [28:01](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=1681s) | **GDPVal: tareas reales de profesionales** | Se presenta el benchmark de OpenAI con tareas de sectores y ocupaciones variadas, evaluadas por win rate contra expertos. |
| [33:45](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=2025s) | **Diseño del dataset GDPVal** | Cobertura de 44 ocupaciones, 1.320 tareas, mayoría digitales, multimodales y verificadas por expertos. |
| [35:26](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=2126s) | **Resultados de GDPVal y modos de falla** | El win rate sube de forma casi lineal hasta 47,6% con Claude Opus 4.1, y los errores comunes son de instruction following y formato. |
| [41:48](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=2508s) | **Variación por ocupación, sector y duración** | Se recorren las ocupaciones donde los modelos igualan a los expertos y cómo rinden según duración y prompts subespecificados. |
| [47:29](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=2849s) | **Implicancias y preguntas sobre valor económico** | Se discute que el asistente de IA es costo-efectivo con supervisión humana y qué tareas conviene delegar. |
| [51:42](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3102s) | **DeepScholar-Bench: síntesis de investigación** | Benchmark vivo de Stanford que evalúa la generación de related work en knowledge synthesis, retrieval quality y verifiability. |
| [55:23](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3323s) | **Resultados y fallas en deep research** | Ningún sistema supera el 19%, y fallan al encontrar fuentes fundacionales, extraer hechos clave y equilibrar síntesis con verificabilidad. |
| [58:33](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3513s) | **Preguntas sobre DeepScholar y comparación de benchmarks** | Se explica por qué se eligió este benchmark y se comparan los supuestos de METR, GDPVal y DeepScholar. |
| [1:04:19](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3859s) | **Resumen: capacidades y brechas de los modelos** | Síntesis de dónde los modelos son fuertes y de dónde faltan contexto, confiabilidad y fuentes de calidad. |
| [1:08:31](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=4111s) | **Preguntas finales sobre el futuro y la cola larga** | Debate sobre el trabajo futuro, el cálculo del 50% de éxito en METR y por qué la cola larga de problemas es difícil. |
