# Homework 2

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 14 de 50 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=NQUxBVOJM14)

## Resumen

Christopher Potts presenta el assignment 2 y su bakeoff, centrados en Few-shot OpenQA: responder preguntas sin passages de referencia, usando solo modelos congelados (LLM y retriever) y el framework DSP. Explica las variantes de QA, cómo funcionan las llamadas al LM, los templates, ColBERT y la estructura de un programa DSP mínimo, y cierra con las preguntas de la tarea y el notebook intro de Omar.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Few-shot OpenQA, Retrieve-then-read, In-context learning, Modelos congelados (frozen LMs), DSP (Demonstrate-Search-Predict), ColBERT, dsp.transformation, Templates de prompts, dsp.generate, inspect_history, Demonstraciones desde SQuAD, Primitiva annotate

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NQUxBVOJM14) | **Presentación del assignment 2 y el bakeoff** | Se introduce la tarea de Few-shot OpenQA con DSP y el objetivo de desarmar su título complejo. |
| [00:36](https://www.youtube.com/watch?v=NQUxBVOJM14&t=36s) | **Tipos de QA: estándar y OpenQA** | Se comparan QA estándar con passage de referencia y OpenQA, donde hay que recuperar los passages con un retriever. |
| [01:40](https://www.youtube.com/watch?v=NQUxBVOJM14&t=100s) | **Few-shot QA frente a Few-shot OpenQA** | Se explica Few-shot QA como la tarea de GPT-3 sin entrenamiento específico y cómo Few-shot OpenQA combina sus dificultades con las de OpenQA. |
| [02:44](https://www.youtube.com/watch?v=NQUxBVOJM14&t=164s) | **Restricciones del bakeoff: solo preguntas y modelos congelados** | Se aclara que en test solo hay preguntas, no se pueden entrenar LLMs y todo debe resolverse con in-context learning. |
| [03:16](https://www.youtube.com/watch?v=NQUxBVOJM14&t=196s) | **Ejemplo de GPT-3 y baseline retrieve-then-read** | Se muestra el ejemplo de SQuAD del paper de GPT-3, se prueba text-davinci-2 y se presenta retrieve-then-read como baseline con demostraciones. |
| [04:48](https://www.youtube.com/watch?v=NQUxBVOJM14&t=288s) | **Fuentes de demostraciones y filosofía de DSP** | Se discute de dónde obtener demostraciones realistas y por qué DSP trata el prompt engineering como programación de software. |
| [06:22](https://www.youtube.com/watch?v=NQUxBVOJM14&t=382s) | **Setup: API keys, LMs y servidor ColBERT** | Se describe cómo configurar las API de OpenAI y Cohere con claves propias, el servidor ColBERT y los objetos LM y RM de DSP. |
| [07:24](https://www.youtube.com/watch?v=NQUxBVOJM14&t=444s) | **Rol de SQuAD y costos de evaluación** | Se explica que SQuAD train aporta demostraciones y SQuAD dev simula el test, con una muestra de 200 ejemplos para evaluar con moderación por el costo de las API. |
| [08:57](https://www.youtube.com/watch?v=NQUxBVOJM14&t=537s) | **Llamadas directas al LM e inspect_history** | Se muestra cómo llamar al modelo con temperature, obtener varias respuestas y revisar los prompts previos con lm.inspect_history. |
| [10:01](https://www.youtube.com/watch?v=NQUxBVOJM14&t=601s) | **Templates de QA y dsp.generate** | Se arma un template con pregunta, respuesta e instrucciones, se combina con demostraciones muestreadas y se genera la respuesta con dsp.generate. |
| [11:37](https://www.youtube.com/watch?v=NQUxBVOJM14&t=697s) | **Retrieval con ColBERT: dsp.retrieve y RM** | Se explica cómo recuperar passages con dsp.retrieve y cómo acceder al retriever directamente para obtener scores y otra información. |
| [12:40](https://www.youtube.com/watch?v=NQUxBVOJM14&t=760s) | **Programa DSP de Few-shot OpenQA y decorador** | Se recorre un programa DSP completo que muestrea demostraciones, aplica el template y devuelve la respuesta, usando dsp.transformation para no modificar los ejemplos originales. |
| [14:16](https://www.youtube.com/watch?v=NQUxBVOJM14&t=856s) | **Preguntas del assignment: con contexto y annotate** | Se describen la pregunta 1, que suma passages recuperados con ColBERT, y la pregunta 2, que usa la primitiva annotate para construir demostraciones efectivas. |
| [15:21](https://www.youtube.com/watch?v=NQUxBVOJM14&t=921s) | **Sistema original libre y notebook intro de Omar** | Se invita a diseñar un sistema original con cualquier técnica y se recomienda el intro notebook con programas avanzados de DSP para QA difícil. |
