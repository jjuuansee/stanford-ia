# Common Sense Reasoning

**CS25 — Transformers United** · Clase 16 de 50 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=sTQaJyrI-zg)

## Resumen

Nathan Lambert... no, la charla es de Yejin Choi (Stanford CS25) y trata sobre razonamiento de sentido común con modelos de lenguaje. Presenta tres trabajos: Maieutic prompting para mejorar la consistencia lógica de GPT-3, symbolic knowledge distillation para construir grafos de conocimiento de sentido común con GPT-3 y un crítico, y Delphi, un modelo de juicios morales con sus riesgos y polémicas.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Sentido común (commonsense reasoning), Maieutic prompting, Consistencia lógica, Max-SAT, Symbolic knowledge distillation, ATOMIC y COMET, Crítico con RoBERTa, Commonsense Norm Bank, Delphi (juicios morales), Ética descriptiva, Sesgos: racismo y sexismo, Generalización sistemática

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sTQaJyrI-zg) | **Introducción: ¿los LLM ya resolvieron el sentido común?** | Se plantea la pregunta frecuente de si ChatGPT resolvió el sentido común, se muestran ejemplos frágiles de Winograd y se anuncian los tres trabajos de la charla. |
| [02:14](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=134s) | **Maieutic prompting para mejorar la consistencia de GPT-3** | Se construye un árbol de explicaciones por el método socrático y se resuelven las inconsistencias lógicas con inferencia tipo max-SAT, mejorando el desempeño sin supervisión. |
| [10:35](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=635s) | **Por qué fallan los transformers en sentido común** | Se define el sentido común como conocimiento práctico compartido por la mayoría y se explica que los transformers aprenden patrones superficiales y no comprensión conceptual del mundo. |
| [14:49](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=889s) | **ATOMIC y COMET: grafos de sentido común crowdsourced** | Se presenta ATOMIC, un grafo de conocimiento causal y de sentido común construido con crowdsourcing, y COMET, el modelo entrenado sobre él que supera a GPT-3 en calidad humana. |
| [20:44](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=1244s) | **Symbolic knowledge distillation: grafos generados por GPT-3** | Se generan millones de inferencias con GPT-3, un crítico RoBERTa filtra las de baja calidad y el resultado supera en escala, precisión y diversidad al grafo escrito por humanos. |
| [29:09](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=1749s) | **Moralidad de sentido común y demo de Delphi** | Se motiva la necesidad de que los modelos razonen sobre valores morales y se muestra la demo de Delphi con ejemplos de juicios sobre acciones cotidianas. |
| [36:34](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=2194s) | **Commonsense Norm Bank: datos de juicios morales** | Se describe el dataset de 1,7 millones de juicios éticos armado a partir de cinco fuentes, con 300.000 reglas de dedo anotadas con atributos sociales y culturales como Social Chemistry. |
| [41:47](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=2507s) | **Delphi sobre Unicorn y riesgos de seguridad de la IA** | Se explica que Delphi se entrena sobre Unicorn (T5-11B) y se argumenta con ejemplos como paperclip maximizer que la seguridad de la IA requiere sentido común y valores humanos. |
| [45:30](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=2730s) | **Polémica pública tras el lanzamiento de Delphi** | Se cuentan los abusos masivos de la demo, la retirada del modo relativo por sesgos raciales y de género, y la discusión sobre si el modelo se toma como autoridad moral. |
| [49:09](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=2949s) | **Delphi hybrid: razonamiento neurosimbólico con max-SAT** | Se descompone la consulta en eventos, se evalúan con COMET y se combinan con max-SAT para corregir errores graves sin perder rendimiento. |
| [52:51](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3171s) | **Pluralismo, valores y colaboración interdisciplinaria** | Se cierra la charla proponiendo un enfoque pluralista y la colaboración entre IA, humanidades, filosofía y políticas públicas para definir valores. |
| [53:26](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3206s) | **Preguntas: derecho, comprensión y generación** | Se responde si el derecho penal puede servir como datos de juicios descriptivos y se señala que hoy los modelos generan mejor de lo que comprenden. |
| [55:29](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3329s) | **Preguntas: escala, datos y algoritmos de decodificación** | Se discute cuándo alcanzan modelos chicos con mejores datos e instruction tuning y por qué los algoritmos de decodificación cierran la brecha con modelos grandes. |
| [58:10](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3490s) | **Preguntas: benchmarks de ética y falta de datos abiertos** | Se comentan los benchmarks de ética existentes, sus desacuerdos de anotación y la necesidad de compartir datos de anotación humana porque las empresas no los publican. |
| [1:00:47](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3647s) | **Preguntas: Delphi como filtro de seguridad** | Se propone usar Delphi como filtro para otros modelos, ya que los chatbots que validan contenido dañino son peligrosos, y se menciona la desinformación como problema abierto. |
| [1:03:57](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3837s) | **Preguntas: costo computacional de Maieutic prompting** | Se aclara que el método es lento por las muchas consultas recursivas al modelo, mientras que el solver max-SAT es rápido. |
| [1:05:03](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3903s) | **Preguntas: tamaño vs complejidad de la información** | Se compara COMET con GPT-3 ajustado y se sostiene que la calidad y complejidad de los datos importan más que su cantidad o el tamaño del modelo. |
| [1:06:39](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=3999s) | **Preguntas: modelos críticos para filtrar generaciones** | Se propone invertir más en modelos críticos que evalúen la salida de los generativos, como el pensar antes de hablar humano. |
| [1:07:42](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=4062s) | **Preguntas: ¿deben los modelos evitar temas morales?** | Se opina que la IA puede evitar preguntas morales o al menos reconocer contenido inadecuado, y que Delphi busca hacer explícitos los juicios implícitos. |
| [1:08:44](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=4124s) | **Preguntas: sentido común emergente y límites de los LLM** | Se considera que el sentido común emerge en modelos grandes, pero que el objetivo de predecir la siguiente palabra no equivale a construir modelos de conocimiento. |
| [1:10:52](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=4252s) | **Preguntas: valores, universales y particulares** | Se discute si conviene incluir todos los sistemas de valores y se propone definir universales básicos y respetar particularidades culturales. |
| [1:14:02](https://www.youtube.com/watch?v=sTQaJyrI-zg&t=4442s) | **Cierre y agradecimientos** | La oradora cierra la sesión de preguntas y agradece al público. |
