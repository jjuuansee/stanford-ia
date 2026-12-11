# Stanford Webinar - Making GenAI Useful: Lessons from Research and Deployment

**Generative AI Program** · Clase 2 de 2 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=9-eXLFvAoKM)

## Resumen

Panel de Stanford con Michelle Pokrass (OpenAI, post-training) y Chris Potts (Stanford), moderado por Aditya Chalapathy (Microsoft), sobre cómo se forma el comportamiento de los modelos de lenguaje y cómo hacerlos útiles en la práctica. Se habla de base models vs. post-training, alineación con la model spec, el peso de los sistemas que rodean al modelo, evals y oportunidades de despliegue.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** base models, post-training, next token prediction, SFT (supervised fine-tuning), capacidades emergentes, model spec, steerability, evals, LLM as a judge, datos sintéticos, few-shot examples, context engineering, alucinación y grounding, instruction following, interpretabilidad, capabilities overhang

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9-eXLFvAoKM) | **Presentación de los panelistas y del panel** | El moderador presenta a Michelle Pokrass y Chris Potts y explica la dinámica del panel con preguntas de la audiencia. |
| [02:16](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=136s) | **Base models vs. post-training** | Se explica por qué los base models son más capaces de lo que parece, qué hace el post-training y por qué ChatGPT fue un punto de quiebre. |
| [06:26](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=386s) | **Capacidades emergentes y lanzamiento de GPT-4.1** | Las capacidades emergentes del preentrenamiento a escala y qué priorizó GPT-4.1 para desarrolladores: contexto largo, tool calling, coding e instruction following. |
| [10:35](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=635s) | **Sistemas alrededor del modelo y su utilidad** | El rendimiento de un producto depende tanto del software, el muestreo y las herramientas como del modelo en sí. |
| [12:40](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=760s) | **Truthfulness, alucinaciones y confianza del usuario** | Tensión entre generalizar y ser fiel a las fuentes; cuándo se quiere precisión y cuándo creatividad, y el riesgo de que los usuarios dejen de verificar. |
| [18:27](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=1107s) | **Quién define los valores del modelo** | Cómo se llega a un comportamiento 'bueno': la curación de datos, el pretraining, el post-training y el system prompt, y por qué el swearing ilustra la dificultad. |
| [24:07](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=1447s) | **Model spec, transparencia y defaults para developers** | La model spec como artefacto público y evolutivo, cómo se recoge feedback diverso y por qué los defaults de la API difieren de ChatGPT. |
| [26:12](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=1572s) | **Oportunidades subexploradas y el overhang de capacidades** | Dónde faltan aplicaciones (soporte, enterprise, educación, legal) y por qué el problema son los sistemas alrededor del modelo más que el modelo. |
| [30:49](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=1849s) | **Riesgo de construir infraestructura que el modelo reemplace** | La API como vía de distribución: qué primitivas construye OpenAI (vector stores, file search, structured outputs) y qué queda para startups verticales. |
| [34:27](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=2067s) | **Que los modelos expliquen cómo usarlos** | Los modelos desactualizados sobre sí mismos y la importancia de enseñar al usuario a sacar provecho; las startups exitosas usan evals del sistema completo. |
| [38:34](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=2314s) | **Evals prácticos y few-shot examples en prompts** | Consejos concretos: una docena de casos ya ayuda, usar tests unitarios, incluir ejemplos few-shot y revisar contradicciones en los prompts. |
| [42:09](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=2529s) | **Buenas prácticas de evals: LLM judges y datos sintéticos** | Los LLM judges son útiles si se evalúa al juez; dividir criterios y combinar datos sintéticos con humanos reduce sesgos de anotación. |
| [46:20](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=2780s) | **Instruction following y interpretabilidad de los modelos** | Instruction following como problema complejo con categorías tratables; los modelos grandes son más interpretables de lo que se cree, con estructura sistemática. |
| [49:28](https://www.youtube.com/watch?v=9-eXLFvAoKM&t=2968s) | **Cierre del panel** | El moderador agradece y cierra la sesión tras responder las preguntas de la audiencia. |
