# Part 1 · Course Overview

**CS329A — Self-Improving AI Agents** · Clase 1 de 9 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=6YnLB0XbTnI)

## Resumen

Clase introductoria de CS329A (Stanford) sobre agentes de IA que se auto-mejoran. Repasa el escalado de LLMs, fine-tuning, RLHF, inference scaling y modelos de razonamiento, la transición de LLMs a agentes con workflows agénticos, y cierra con la logística del curso (homeworks, proyecto, notas).

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** scaling laws, few-shot learning, chain of thought, comportamiento emergente, instruction tuning, RLHF, inference scaling, repeated sampling, verifiers, reasoning models, agentic workflows, coding agents, LLM as a judge

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6YnLB0XbTnI) | **Presentación del curso y agenda** | Las docentes se presentan, mencionan el sitio del curso y adelantan que la clase tiene un repaso de LLMs y luego la logística. |
| [02:09](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=129s) | **Scaling laws y tamaño de modelos** | Se muestra cómo más compute, datos y parámetros reducen la loss y cómo los modelos crecieron de BERT a GPT-4. |
| [04:47](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=287s) | **Few-shot learning y capacidades emergentes** | Al crecer los modelos aparecen el few-shot y zero-shot learning y comportamientos emergentes que no se podían predecir. |
| [06:54](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=414s) | **Chain of thought como propiedad emergente** | Se explica el prompting con razonamiento paso a paso y cómo solo ayuda a partir de cierto tamaño de modelo. |
| [10:42](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=642s) | **ChatGPT y pipeline de post-entrenamiento** | Se recorre el pipeline: pre-training, fine-tuning con datos de calidad, instruction tuning y RLHF con reward models. |
| [19:21](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1161s) | **Inference scaling: Large Language Monkeys** | El repeated sampling con verifiers muestra que modelos chicos resuelven más problemas con muchas muestras; se discuten latencia, temperatura y dominios sin verifier. |
| [28:20](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1700s) | **Modelos de razonamiento y test-time scaling** | DeepSeek y o1 combinan test-time scaling con fine-tuning sobre datos sintéticos, con relación log-lineal entre cómputo y accuracy. |
| [31:33](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1893s) | **Cómo razonan: análisis, descomposición y autocorrección** | Ejemplo de o1 con análisis del problema, task decomposition y self-correction, más preguntas sobre trazas propias y reward models. |
| [40:36](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2436s) | **De LLMs a agentes** | Los agentes tienen un objetivo, actúan sobre el entorno, reciben feedback y deciden cuándo parar, usando tools y memoria. |
| [43:43](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2623s) | **Workflows agénticos y patrones de orquestación** | Se describen prompt chaining, routing, paralelización, orchestrator, evaluadores y verifiers, y qué le falta al LLM para planificar y autocorregirse. |
| [47:59](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2879s) | **Coding agents y debate sobre RL y verificación** | Se muestra el loop de un coding agent y se discute por qué mejoró con RL con rewards verificables y qué rol tiene el pre-training. |
| [53:16](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3196s) | **Aplicaciones: soporte, deep research y AI scientist** | Casos de uso en migraciones de código, atención al cliente, reportes de investigación y agentes que asisten a científicos. |
| [57:58](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3478s) | **Preguntas sobre reasoning y emergencia** | Se aclara que chain of thought fue descubierto como comportamiento emergente y que los reasoning models se entrenan luego para pensar. |
| [1:00:38](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3638s) | **Estructura, homeworks y proyecto del curso** | Temario con guest lectures, Canvas, tres homeworks y detalles del proyecto en equipos con ejemplos aceptables y no aceptables. |
| [1:05:32](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3932s) | **Hitos, evaluación y políticas** | Fechas de propuesta, presentación de medio término y póster, rubric de notas (50/50), honor code, Ed, Gradescope y late policy. |
