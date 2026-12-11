# In-context Learning, Part 3: Current Moment

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 22 de 50 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=a9KQkvcuV3I)

## Resumen

La clase presenta el 'momento actual' de los LLMs, con foco en que el comportamiento de los modelos depende cada vez más del instruct fine-tuning y no solo del preentrenamiento no supervisado. Recorre el método self-instruct y su aplicación en Alpaca, y cierra con las implicancias para el in-context learning y la posibilidad de modelos más chicos y eficientes.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Self-supervision, Instruct fine-tuning, Self-instruct, Alpaca, LLaMA, C4 (Colossal Clean Crawled Corpus), Auditoría de datasets, Task pool, In-context learning, Generación de datos sintéticos, Escalado de parámetros, Democratización de modelos grandes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=a9KQkvcuV3I) | **Presentación de la serie y del momento actual** | Se introduce la tercera parte de la serie sobre in-context learning y se aclara que el campo va a cambiar rápido, pero que las lecciones van a seguir siendo útiles. |
| [00:37](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=37s) | **Datos de preentrenamiento y auditoría de C4** | Se explica que los datos de self-supervision son clave para entender a los modelos, y se presenta el corpus C4 del proyecto T5 junto con su auditoría de Dodge et al. (2021). |
| [01:40](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=100s) | **Era del instruct fine-tuning y supervisión humana** | Se explica que se pasó del preentrenamiento no supervisado puro al instruct fine-tuning, donde los labs pagan a personas para escribir ejemplos de comportamiento deseado. |
| [02:43](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=163s) | **Uso de modelos propios y el dataset SHP** | Se infiere que los labs usan sus propios modelos para generar y evaluar ejemplos, y se recomienda el Stanford Human Preferences Dataset para experimentar con instruct data. |
| [03:18](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=198s) | **Idea general de self-instruct** | Se presenta self-instruct como un método de bootstrap donde un modelo genera instrucciones y ejemplos a partir de 175 tareas escritas por humanos, con filtrado de calidad y diversidad. |
| [04:21](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=261s) | **Prompts de self-instruct paso a paso** | Se recorren los dos prompts clave: la generación de instrucciones con 8 demostraciones y la identificación de tareas de clasificación, que decide qué prompt de generación de salida usar. |
| [05:55](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=355s) | **Alpaca: LLaMA con datos de self-instruct** | Se explica cómo Alpaca usó LLaMA de 7B, las 175 tareas semilla y text-davinci-003 para generar 52.000 ejemplos y lograr un modelo chico muy capaz. |
| [06:56](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=416s) | **Implicancias para el diseño de prompts** | Se plantea que conviene alinear los prompts con los datos de instruct fine-tuning que vieron los modelos, algo difícil de saber en los modelos más grandes donde esos datos no son visibles. |
| [07:28](https://www.youtube.com/watch?v=a9KQkvcuV3I&t=448s) | **Modelos más chicos y acceso democrático** | Se contrasta la tendencia a modelos cada vez más grandes (PaLM de 540B) con la expectativa de que el instruct fine-tuning permita modelos más chicos y performantes, lo que facilitaría el acceso a los LLMs. |
