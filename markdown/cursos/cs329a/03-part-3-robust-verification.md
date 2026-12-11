# Part 3 · Robust Verification

**CS329A — Self-Improving AI Agents** · Clase 3 de 9 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=p7TdPUcPoik)

## Resumen

Clase sobre verificación de respuestas de LLMs para cerrar la brecha entre generación y verificación. Recorre cuatro papers: verifiers para problemas de matemática (GSM8K), process vs outcome reward models (PRM800K), Math-Shepherd con anotación automática de pasos y Weaver, que combina verifiers débiles con weak supervision. Cierra con preguntas sobre coding, modelos de razonamiento y diversidad de soluciones.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** generation-verification gap, verifier, GSM8K, repeated sampling, outcome reward model (ORM), process reward model (PRM), PRM800K, Math-Shepherd, majority voting, weak supervision, Weaver, distillation de verifiers

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=p7TdPUcPoik) | **Introducción: verificación y generation-verification gap** | Se retoma el problema de elegir la respuesta correcta entre muchas muestras y se presentan los cuatro papers de la clase. |
| [01:07](https://www.youtube.com/watch?v=p7TdPUcPoik&t=67s) | **Verifiers para math: GSM8K** | Motivación del paper de OpenAI 2021 y presentación del dataset GSM8K de problemas de matemática de primaria con razonamiento multi-paso. |
| [03:20](https://www.youtube.com/watch?v=p7TdPUcPoik&t=200s) | **Entrenamiento y arquitectura del verifier** | Se generan 100 soluciones por problema, se etiquetan por correctitud final y se entrena un verifier con scalar head, doble loss y score tomado del último token. |
| [10:58](https://www.youtube.com/watch?v=p7TdPUcPoik&t=658s) | **Resultados: verificación vs fine-tuning** | El verifier supera al fine-tuning con más datos, y conviene un generador grande con verifier chico; el rendimiento cae pasadas ~400 muestras. |
| [15:19](https://www.youtube.com/watch?v=p7TdPUcPoik&t=919s) | **Preguntas sobre el primer paper** | Se discute por qué baja la precisión con muchas muestras, el etiquetado con ground truth y el test-time scaling del propio verifier. |
| [21:08](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1268s) | **Let's Verify Step by Step: ORM vs PRM** | Se comparan reward models de resultado y de proceso, con supervisión paso a paso y reward como producto de las probabilidades de cada paso. |
| [26:25](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1585s) | **Dataset PRM800K y resultados del PRM** | Recolección con active learning de pasos 'convincing wrong', y resultados donde el PRM supera a ORM y majority voting con mejor eficiencia de datos y generalización. |
| [31:43](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1903s) | **Preguntas sobre PRM y reward hacking** | Se debaten la comparabilidad de labels, el significado de majority voting y el riesgo de que el generador salte pasos de razonamiento. |
| [37:39](https://www.youtube.com/watch?v=p7TdPUcPoik&t=2259s) | **Math-Shepherd: anotación automática de pasos** | Se reemplazan las anotaciones humanas por rollouts desde cada paso con estimación hard o soft, y se discuten sus limitaciones en problemas difíciles. |
| [44:09](https://www.youtube.com/watch?v=p7TdPUcPoik&t=2649s) | **Resultados de Math-Shepherd y RL con PPO** | El PRM automático supera a self-consistency, ORM y PRM800K, y se usa también como reward para PPO sobre el generador. |
| [47:38](https://www.youtube.com/watch?v=p7TdPUcPoik&t=2858s) | **Preguntas: self-correction, tools y compute** | Se habla de incentivar la autocorrección con rubrics y herramientas, y de cómo comparar ORM y PRM a igual compute. |
| [51:27](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3087s) | **Weaver: ensamble de verifiers débiles** | Se motiva el uso de un ensamble de verifiers (PRMs, ORMs, LLM judges) y cómo ponderarlos con Naive Bayes o regresión logística. |
| [55:47](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3347s) | **Weak supervision: score, weight y select** | Se explica el filtrado de verifiers y la estimación de sus pesos asumiendo independencia entre ellos, con mejoras sobre el ensamble naive. |
| [1:00:07](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3607s) | **Escalado de compute y resultados de Weaver** | Weaver supera a majority voting y multi-agent verification, y un generador de 8B alcanza el nivel de 70B y modelos como o3-mini. |
| [1:04:25](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3865s) | **Distillation de Weaver y recap** | Se destila el ensamble en un modelo de 400M que retiene 97% de la accuracy con muchísimo menos compute, y se resumen las conclusiones de los cuatro papers. |
| [1:08:09](https://www.youtube.com/watch?v=p7TdPUcPoik&t=4089s) | **Preguntas finales: coding, razonamiento y familias** | Se discute verificación en coding con unit tests, su rol en modelos de razonamiento, la convergencia a pass@1 y si generador y verifier deben ser de la misma familia. |
