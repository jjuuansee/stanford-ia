# How AI Chatbots Work: LLMs, Tokens & Hallucination

**CS193T — Thinking with AI (Otoño 2026)** · Clase 7 de 7 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=I7zvCSGMkoc)

## Resumen

Primera clase del curso CS193T de Stanford, que presenta qué entendemos hoy por AI (LLMs y modelos multimodales generativos) y cómo funcionan: predicción del próximo token, redes neuronales con weights, pre-training, fine-tuning e inference. Introduce la importancia del context y el transformer con attention, las limitaciones por falta de explicabilidad, y modos de falla como hallucination, sycophancy y estilo AI. Cierra con la primera tarea: probar guardrails en un chatbot y redactar la política de honor code para la clase.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** LLM, multimodal generative AI, token, next-token prediction, weights / parámetros, pre-training, fine-tuning y RLHF, inference, temperature, transformer y attention, context window, hallucination, sycophancy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=I7zvCSGMkoc) | **Presentación de la clase y de la instructora** | Agenda de la clase, el concepto de context engineering, la herramienta Stanford AI Playground y la trayectoria de Cynthia Bailey en CS, data centers y política de AI en el Senado. |
| [02:11](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=131s) | **A quién está dirigido el curso** | El curso es para todos (frosh, seniors, investigadores, STEM, humanidades, profesionales, fans y críticos de AI) y no requiere experiencia técnica previa. |
| [05:56](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=356s) | **Qué es AI: una definición cambiante** | La definición de AI fue un blanco móvil desde la aritmética de los 50 hasta el chat y la generación de texto y video en los 2020s. |
| [09:05](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=545s) | **Definición de LLM, multimodal y generative AI** | En el curso AI significa LLMs o AI generativa multimodal, contrastada con los classifiers que solo ordenan elementos existentes en categorías. |
| [12:48](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=768s) | **Predicción del próximo token con tablas** | Con la encuesta de 'Welcome, please have a…' se muestra la intuición de una huella estadística del uso del lenguaje y qué es un token. |
| [18:09](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=1089s) | **La red neuronal: nodos, conceptos y weights** | Una red flexible reemplaza las tablas: los nodos representan conceptos no diseñados (black box), los weights conectan capas como promedios ponderados y la profundidad aumenta la sofisticación. |
| [29:25](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=1765s) | **Cómo se entrena la red y temperature** | Los weights arrancan al azar y se ajustan reforzando las predicciones correctas hasta igualar las probabilidades de los datos; la temperature hace más probables las salidas inusuales. |
| [33:44](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=2024s) | **Pre-training, GPUs y fine-tuning con RLHF** | Pre-training con enormes datos en data centers de GPUs, seguido de fine-tuning con datos curados y feedback humano (RLHF) para limpiar comportamientos indeseados. |
| [39:10](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=2350s) | **Inference y preguntas sobre weights fijos** | Tras el entrenamiento los weights quedan fijos y el modelo genera token a token; en las preguntas se aclara por qué parece que aprende en el chat y cómo emergen los conceptos de cada nodo. |
| [45:32](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=2732s) | **La importancia del context** | Siguiendo a Firth ('a word by the company it keeps'), se muestra cómo el contexto visual y situacional cambia las probabilidades del próximo token. |
| [49:16](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=2956s) | **Transformer, attention y context window** | El transformer pondera de forma distinta las partes del input ('Attention Is All You Need'), y la context window es un recurso finito que hay que administrar. |
| [55:10](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=3310s) | **Otros modelos y falta de explicabilidad** | Existen algoritmos explicables (regresión logística, SVM, Bayesianos) preferibles cuando la ley exige justificar decisiones, como denegar un préstamo. |
| [57:20](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=3440s) | **Hallucination y debate sobre antropomorfizar** | La hallucination es inherente a la generalización del LLM; se discute si el término antropomorfiza la AI y se ejercita con ejemplos cotidianos. |
| [1:04:53](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=3893s) | **Sycophancy y estilo típico de AI** | El fine-tuning que premia amabilidad y claridad puede derivar en sycophancy y en el reconocible estilo de escritura de AI. |
| [1:08:02](https://www.youtube.com/watch?v=I7zvCSGMkoc&t=4082s) | **Tarea 1: guardrails y honor code** | Se pide probar guardrails con prompts para un chatbot que ayude sin dar la respuesta y redactar una política matizada de uso de AI para la clase. |
