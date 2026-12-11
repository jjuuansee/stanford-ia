# In-context Learning, Pt 1: Origins

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 20 de 50 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=eyNLkiQ89KI)

## Resumen

Christopher Potts presenta el primer capítulo de su serie sobre in-context learning y recorre sus orígenes en NLP. Repasa los trabajos decaNLP, GPT, GPT-2 y GPT-3, que mostraron que un modelo congelado puede resolver tareas guiado solo por texto y ejemplos en el prompt.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** in-context learning, few-shot learning, zero-shot learning, prompting, demostraciones en el prompt, modelos frozen (sin fine-tuning), modelos n-gram masivos, decaNLP y multitarea con instrucciones, GPT-2 y prompt TL;DR, GPT-3 y escalado a 175 mil millones de parámetros, task-agnostic few-shot, contaminación de datos en corpus web

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eyNLkiQ89KI) | **Bienvenida y contexto de la serie** | Se presenta la serie sobre in-context learning, su relación con la serie de information retrieval y los trabajos prácticos Homework 2 y Bakeoff 2. |
| [00:38](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=38s) | **ChomskyBot: un modelo de patrones como broma** | Se usa el ChomskyBot, un modelo simple basado en patrones, para reflexionar sobre lo que podrían estar haciendo los LLM actuales. |
| [01:08](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=68s) | **Modelos n-gram masivos antes del deep learning** | Se describen los modelos n-gram gigantes de la era pre-deep learning, como el de 300 mil millones de parámetros de Brants et al. 2007 usado en traducción automática. |
| [01:40](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=100s) | **decaNLP y los primeros indicios en GPT-1** | decaNLP entrena multitarea con instrucciones en lenguaje natural, y el paper de GPT de 2018 deja propuestas tentativas de experimentos con prompts. |
| [02:45](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=165s) | **GPT-2: tareas en zero-shot sin modificar el modelo** | El paper de GPT-2 muestra que un modelo preentrenado puede resolver tareas downstream sin cambios en sus parámetros ni en su arquitectura. |
| [03:17](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=197s) | **Demostraciones y prompts: TL;DR, traducción y QA** | GPT-2 usa el token TL;DR para resumir y pares de ejemplos en el contexto para traducir y responder preguntas, lo que muestra que las demostraciones guían la tarea. |
| [04:53](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=293s) | **GPT-3 y el escalado few-shot sin gradientes** | Se lee el abstract de GPT-3, que destaca el escalado a 175 mil millones de parámetros y un desempeño few-shot agnóstico a la tarea, sin gradient updates ni fine-tuning. |
| [06:28](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=388s) | **Modelo completamente congelado: sin fine-tuning** | Se explica por qué los autores insisten en que el modelo está totalmente congelado, algo poco familiar para la comunidad de la época. |
| [06:59](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=419s) | **Diversidad de tareas y límites de GPT-3** | GPT-3 se evalúa en traducción, QA, cloze, razonamiento al vuelo y aritmética, y el paper reconoce tareas donde el few-shot todavía falla. |
| [07:31](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=451s) | **Contaminación de datos en corpus web** | Los autores admiten problemas metodológicos por entrenar con corpus web que podían contener datos relevantes para las tareas de test. |
| [08:02](https://www.youtube.com/watch?v=eyNLkiQ89KI&t=482s) | **Cierre: apertura de los papers de GPT** | Se cierra destacando la transparencia y la exploración amplia de GPT-2 y GPT-3 como antecedentes directos del in-context learning. |
