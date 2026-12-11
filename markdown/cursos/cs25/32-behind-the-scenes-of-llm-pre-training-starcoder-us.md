# Behind the Scenes of LLM Pre-training: StarCoder Use Case

**CS25 — Transformers United** · Clase 32 de 50 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=jm2hyJLFfN8)

## Resumen

Loubna, ingeniera de Hugging Face y parte del equipo BigCode, explica qué hace falta para entrenar un buen LLM usando StarCoder como caso de estudio. Repasa las leyes de escalado, de dónde salen los datos (web, código y sintéticos), cómo filtrarlos y deduplicarlos, y cómo evaluar modelos de código. Cierra con preguntas del público sobre datos sintéticos, RLHF, multimodalidad y fine-tuning.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Leyes de escalado (Kaplan vs Chinchilla), Compute overhead e inferencia, Datos repetidos (data-constrained), CommonCrawl y FineWeb, The Stack v1 y v2, Datos sintéticos (Cosmopedia, Phi), Deduplicación exacta y near-dedup (MinHash), Ablation studies con varias seeds, Detección de PII (StarPII), Decontaminación de benchmarks, HumanEval, MultiPL-E y pass@1, Contaminación y LiveCodeBench

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jm2hyJLFfN8) | **Brecha entre modelos abiertos y cerrados** | Se presenta la pregunta central de qué hace falta para entrenar un buen LLM y se muestra cómo los modelos abiertos se acercan a los cerrados, aunque la falta de detalles sobre datos limita la transparencia. |
| [03:49](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=229s) | **Arquitectura, GPUs y peso de los datos** | Se dice que las arquitecturas están bastante estandarizadas, así que la calidad de los datos es lo que marca la diferencia para un presupuesto dado. |
| [05:27](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=327s) | **Leyes de escalado: Kaplan y Chinchilla** | Se revisa cómo las leyes de escalado de Kaplan subestimaron los datos y cómo Chinchilla propuso escalar modelo y datos por igual, con ejemplos como GPT-3 y el punto óptimo de 65B con 1.6T tokens. |
| [09:40](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=580s) | **Costo de inferencia y datos repetidos** | Se explica por qué modelos como Llama entrenan modelos chicos muchas más tokens que el óptimo de Chinchilla, para bajar el costo de inferencia, y se muestra que repetir datos hasta cuatro épocas sirve casi tanto como datos únicos. |
| [14:54](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=894s) | **Fuentes de datos: web, código y sintéticos** | Se describen CommonCrawl, FineWeb, The Stack v1 y v2 y el auge de los datos sintéticos a partir de la serie Phi y de Cosmopedia. |
| [23:18](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=1398s) | **Filtrado y deduplicación de datos web** | Se presenta el pipeline de Yi (filtro de idioma, calidad, perplexity y deduplicación) y se insiste en que hay que validar cada filtro con ablations usando varias seeds. |
| [30:09](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=1809s) | **Curación de The Stack para StarCoder** | Se muestra cómo se eligieron lenguajes, se ajustaron umbrales de calidad por extensión y por qué el filtro de stars fue un fracaso, mientras que la near-deduplication dio la mejora más grande. |
| [33:22](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2002s) | **PII, decontaminación, formato y repo-aware** | Se explica cómo se detectó y removió información personal con un modelo NER, cómo se decontaminaron los benchmarks, cómo se formatearon los archivos con tokens especiales y por qué se agruparon archivos del mismo repositorio. |
| [38:12](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2292s) | **Code LLMs: de Codex al ecosistema BigCode** | Se repasa cómo Codex mostró que el código se puede tratar como texto con next token prediction y cómo BigCode construyó un ecosistema abierto con The Stack y los modelos StarCoder. |
| [42:28](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2548s) | **Releases abiertos y responsables** | Se argumenta que un release abierto necesita datasets accesibles, herramientas de opt-out, documentación completa y remoción de PII, y se menciona la alta puntuación de StarCoder en el índice de transparencia de Stanford. |
| [44:31](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2671s) | **Evaluación de StarCoder y atribución de código** | Se justifica evaluar con varios benchmarks a la vez para detectar contaminación y se muestra la herramienta de atribución en VS Code que compara el código generado contra los datos de entrenamiento. |
| [46:07](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2767s) | **Fine-tuning de un copilot personal con PEFT** | Se describe el pipeline para ajustar un modelo de código sobre el propio código con PEFT, que permite entrenar un modelo de 7B hasta en una Google Colab. |
| [46:41](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2801s) | **Benchmarks de código y contaminación** | Se explican HumanEval y pass@1, la traducción a otros lenguajes con MultiPL-E y los riesgos de contaminación en datos de instruction tuning, con LiveCodeBench como respuesta. |
| [49:55](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2995s) | **Q&A: datos sintéticos y distribución natural** | Se discuten los riesgos de entrenar con datos generados por IA (sesgos y contaminación) y por qué conviene mezclar datos sintéticos con web filtrado para cubrir la distribución natural del lenguaje. |
| [53:38](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3218s) | **Q&A: RLHF, instruction tuning y multimodalidad** | Se aclara que el instruction tuning supervisado y métodos como DPO pueden reemplazar a RLHF para un asistente, y se comenta que los modelos multimodales siguen usando una porción grande de texto. |
| [55:13](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3313s) | **Q&A: texto vs código, compute y dominio** | Se comparan las diferencias entre entrenar modelos de texto y de código, como contexto largo y MQA/GQA para inferencia, y se discute cómo los scaling laws cambian según el dominio. |
| [59:30](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3570s) | **Q&A: fine-tuning, tokenizers y publicación de datasets** | Se responde que para fine-tuning conviene priorizar calidad sobre cantidad, como en LIMA, y se cierra con recomendaciones para publicar datasets grandes: herramientas de filtrado, documentación, licencias, opt-out y gating cuando hay datos sensibles. |
