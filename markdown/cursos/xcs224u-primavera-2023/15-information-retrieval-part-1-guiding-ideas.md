# Information Retrieval, Part 1: Guiding Ideas

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 15 de 50 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=enRb6fp5_hw)

## Resumen

El video es la primera clase de recuperación de información (IR) del curso XCS224U de Stanford, dictada por Christopher Potts. Explica por qué los transformers están cambiando los buscadores, cómo el paso de QA estándar a OpenQA vuelve el problema más difícil y realista, y por qué la evidencia verificable importa cuando los LLM fabrican respuestas. Cierra introduciendo la idea de conectar recuperación e in-context learning en la tarea del curso.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** recuperación de información (IR), BERT en buscadores, OpenQA, QA estándar (SQuAD), tareas intensivas en conocimiento, IR clásica: índice y ranking, IR neuronal con representaciones densas, retrieve-then-read, in-context learning con demostraciones, alucinaciones y evidencia fabricada, proveniencia y ground truth, búsqueda web con LLM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=enRb6fp5_hw) | **Transformers y BERT en los buscadores comerciales** | Se repasa cómo Google, Microsoft Bing, You.com y Morgan Stanley incorporaron modelos de lenguaje en sus sistemas de búsqueda. |
| [02:07](https://www.youtube.com/watch?v=enRb6fp5_hw&t=127s) | **La IR como problema difícil de NLU** | Un ejemplo sin solapamiento léxico muestra que relacionar consulta y documento exige comprensión semántica profunda. |
| [03:08](https://www.youtube.com/watch?v=enRb6fp5_hw&t=188s) | **De QA estándar (SQuAD) a OpenQA** | Se contrasta QA con contexto dado y respuesta como substring garantizada con OpenQA, donde el contexto debe recuperarse de un corpus grande. |
| [05:11](https://www.youtube.com/watch?v=enRb6fp5_hw&t=311s) | **Tareas intensivas en conocimiento** | Se propone extender tareas cerradas como summarization y NLI aumentando su entrada con información recuperada. |
| [06:44](https://www.youtube.com/watch?v=enRb6fp5_hw&t=404s) | **IR clásica: términos, índice y ranking** | Se describe el flujo tradicional de búsqueda con índice invertido, scoring de documentos y lista ordenada que el usuario debe revisar. |
| [07:46](https://www.youtube.com/watch?v=enRb6fp5_hw&t=466s) | **La tendencia de LLMs para todo y sus riesgos** | Se presenta la idea de que un LLM responda directamente la consulta, y se advierte que no se sabe de dónde sale la respuesta. |
| [08:48](https://www.youtube.com/watch?v=enRb6fp5_hw&t=528s) | **IR neuronal con representaciones densas** | Se explica cómo un LLM puede indexar documentos y consultas como vectores densos, manteniendo el esquema de ranking clásico en un espacio semántico más rico. |
| [10:56](https://www.youtube.com/watch?v=enRb6fp5_hw&t=656s) | **Puente hacia in-context learning y retrieve-then-read** | Se muestra cómo recuperar contextos y demostraciones de un train set para mejorar los prompts de un LLM en QA abierto. |
| [13:02](https://www.youtube.com/watch?v=enRb6fp5_hw&t=782s) | **Riesgos: evidencia inventada y caso de Google** | Se comenta la caída bursátil de Google por un error factual y ejemplos de evidencia con URLs falsas que devuelven 404. |
| [14:36](https://www.youtube.com/watch?v=enRb6fp5_hw&t=876s) | **El paper del grupo citado mal por Bing** | Se cuenta cómo Bing citó el paper Demonstrate-Search-Predict como evidencia para una pregunta de su figura, lo que muestra que tener búsqueda no equivale a buena búsqueda. |
| [15:40](https://www.youtube.com/watch?v=enRb6fp5_hw&t=940s) | **Biografía falsa generada por ChatGPT** | Se muestra una biografía del propio Potts donde casi todos los datos son falsos, y se advierte sobre los efectos sociales de estas alucinaciones. |
| [16:44](https://www.youtube.com/watch?v=enRb6fp5_hw&t=1004s) | **Cierre: proveniencia y visión de búsqueda con IA** | Se mencionan dos blog posts de 2021 sobre modelos con retrieval y se plantea la proveniencia como eje de la búsqueda web futura que guía la unidad. |
