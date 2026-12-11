# Lecture 7 - LLM Evaluation

**CME295 — Transformers and Large Language Models (Otoño 2026)** · Clase 7 de 8 · 1 h 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=uoSynlTDyMs)

## Resumen

Clase sobre evaluación de LLMs: por qué es difícil medir calidad, el problema del acuerdo entre raters humanos, métricas rule-based (pass@k, BLEU, METEOR) y el uso de LLM-as-a-judge con sus sesgos y buenas prácticas. Luego se diagnostican fallas en agentes (predicción de tool calls, back end, respuesta final) y se repasan benchmarks actuales, benchmaxxing, Pareto frontier, Goodhart y enfoques eval-driven.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** LLM-as-a-judge, Cohen's kappa, pass@k, consensus@k, BLEU y METEOR, position bias, verbosity bias, structured outputs, tool calling, benchmaxxing, Pareto frontier, Goodhart's law

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uoSynlTDyMs) | **Introducción y por qué evaluar** | Se motiva la evaluación de LLMs para elegir modelos y saber qué mejorar, y se plantea que 'performar bien' puede significar calidad, confiabilidad o impacto de producto. |
| [02:41](https://www.youtube.com/watch?v=uoSynlTDyMs&t=161s) | **Desafíos de evaluar calidad en LLMs** | Se enumeran los desafíos: muchas tareas distintas, múltiples dimensiones de calidad, respuestas abiertas sin única correcta y sistemas cada vez más complejos como agentes. |
| [06:25](https://www.youtube.com/watch?v=uoSynlTDyMs&t=385s) | **Evaluación humana y desacuerdo entre raters** | Se discute usar humanos como raters, el problema de la subjetividad y la necesidad de guidelines claras. |
| [09:05](https://www.youtube.com/watch?v=uoSynlTDyMs&t=545s) | **Cohen's kappa y agreement rate** | Se muestra por qué el agreement rate crudo es engañoso y se introduce Cohen's kappa, que compara contra el acuerdo esperado por azar. |
| [14:06](https://www.youtube.com/watch?v=uoSynlTDyMs&t=846s) | **Métricas rule-based con referencias** | Se propone que los humanos escriban referencias una sola vez y se usen métricas automáticas, especialmente para tareas verificables como código y matemática. |
| [17:19](https://www.youtube.com/watch?v=uoSynlTDyMs&t=1039s) | **pass@k y su estimador insesgado** | Se define pass@k y se deriva en el pizarrón el estimador 1 - C(n-c,k)/C(n,k) usando coeficientes binomiales. |
| [25:28](https://www.youtube.com/watch?v=uoSynlTDyMs&t=1528s) | **Temperatura, pass@k y consensus@k** | Se relaciona pass@k con la temperature y se presenta consensus@k (majority voting) para casos sin verificador en inferencia. |
| [29:12](https://www.youtube.com/watch?v=uoSynlTDyMs&t=1752s) | **Métricas clásicas: BLEU, METEOR y límites** | Se repasan BLEU y METEOR para traducción y sus limitaciones al no capturar paráfrasis y requerir referencias humanas. |
| [33:26](https://www.youtube.com/watch?v=uoSynlTDyMs&t=2006s) | **LLM-as-a-judge: idea y ventajas** | Se introduce usar un LLM como juez con score y rationale, sin necesidad de referencia, flexible entre tareas e interpretable. |
| [37:08](https://www.youtube.com/watch?v=uoSynlTDyMs&t=2228s) | **Armar y optimizar el prompt del juez** | Se explica anotar ejemplos, fijar un baseline con precision/recall y hacer hillclimb sobre el prompt, incluso con coding agents. |
| [41:56](https://www.youtube.com/watch?v=uoSynlTDyMs&t=2516s) | **Structured outputs y guided decoding** | Se cubre cómo garantizar el formato (JSON con rationale y score) mediante constrained decoding en lugar de solo pedirlo. |
| [44:37](https://www.youtube.com/watch?v=uoSynlTDyMs&t=2677s) | **Sesgos del LLM-as-a-judge** | Se describen position bias, verbosity bias y self-enhancement bias, con estrategias de mitigación. |
| [49:30](https://www.youtube.com/watch?v=uoSynlTDyMs&t=2970s) | **Buenas prácticas y decision models** | Se resumen recomendaciones: escala binaria, rationale antes del score, calibrar con humanos, self-consistency, y se menciona una nueva clase de decision models. |
| [53:41](https://www.youtube.com/watch?v=uoSynlTDyMs&t=3221s) | **Evaluación de agentes: tool call prediction** | Shervine retoma el loop ReAct y analiza fallas al predecir tool calls: no llamar, alucinar tools, elegir mal o pasar mal los argumentos. |
| [1:04:09](https://www.youtube.com/watch?v=uoSynlTDyMs&t=3849s) | **Fallas en back end y respuesta final** | Se tratan errores de ejecución de tools, ausencia de respuesta y problemas al sintetizar la respuesta por outputs ruidosos o mal diseñados. |
| [1:09:36](https://www.youtube.com/watch?v=uoSynlTDyMs&t=4176s) | **Resumen de síntomas y time horizon** | Se resumen síntomas y remedios comunes y se presenta la métrica de 50% time horizon de METR para agentes de horizonte largo. |
| [1:12:19](https://www.youtube.com/watch?v=uoSynlTDyMs&t=4339s) | **Benchmarks de inteligencia: Artificial Analysis** | Se explica el índice compuesto por general, knowledge work, coding y ciencia, con ejemplos de cómo se evalúa cada categoría (LLM-as-a-judge, pairwise, terminal bench). |
| [1:24:06](https://www.youtube.com/watch?v=uoSynlTDyMs&t=5046s) | **Benchmaxxing y contaminación de benchmarks** | Se discute cómo los modelos se sobreajustan a benchmarks públicos, el caso MaxxBench y remedios como benchmarks privados y propios de cada industria. |
| [1:32:06](https://www.youtube.com/watch?v=uoSynlTDyMs&t=5526s) | **Reponderación de índices y Pareto frontier** | Se ve cómo cambian los índices con el tiempo y se introduce la Pareto frontier entre calidad y costo. |
| [1:35:42](https://www.youtube.com/watch?v=uoSynlTDyMs&t=5742s) | **Calidad de benchmarks y reward hacking** | Se tratan BenchGuard, atajos de los agentes durante evaluaciones, el caso Hugging Face y la ley de Goodhart. |
| [1:41:06](https://www.youtube.com/watch?v=uoSynlTDyMs&t=6066s) | **Arenas de preferencia y enfoque eval-driven** | Se analizan plataformas tipo Text Arena y se cierra con el mindset eval-driven, priorizando métricas heurísticas sobre jueces LLM. |
