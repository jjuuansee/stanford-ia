# In-context Learning, Part 2: Core Concepts

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 21 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=7OOCV8XfMbo)

## Resumen

Christopher Potts arranca la segunda parte de la serie sobre in-context learning fijando la terminología: qué significan few-shot y zero-shot cuando el modelo está congelado. Después repasa cómo funcionan los modelos tipo GPT, con la loss autoregresiva, teacher forcing y la generación por greedy decoding y beam search. Cierra con la idea de que buena parte del comportamiento sofisticado viene del instruction fine-tuning con supervisión humana.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** in-context learning, few-shot vs. zero-shot, modelo congelado (sin gradient updates), loss autoregresiva, teacher forcing, score vectors sobre el vocabulario, one-hot vectors y embedding layer, greedy decoding, beam search, instruction fine-tuning, ranking humano de salidas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7OOCV8XfMbo) | **Introducción y terminología de la serie** | Potts presenta la clase como repaso de conceptos básicos y propone fijar un vocabulario común para hablar de in-context learning. |
| [00:35](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=35s) | **In-context learning y few-shot** | Se define in-context learning como una tarea resuelta solo condicionando el prompt, sin gradient updates, y few-shot como el caso con ejemplos en el prompt. |
| [02:12](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=132s) | **Zero-shot y el rol de las instrucciones** | Zero-shot es el caso sin ejemplos, y Potts discute si las instrucciones y descripciones del prompt cuentan como demostración o no. |
| [03:14](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=194s) | **Arquitectura GPT y loss autoregresiva** | Se recuerda que la predicción depende del embedding del token objetivo y del estado oculto previo, y se muestra la arquitectura con one-hot vectors, embedding layer y atención causal. |
| [06:29](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=389s) | **Teacher forcing y predicción de score vectors** | Se explica que el modelo en realidad produce score vectors sobre el vocabulario, que se comparan con los one-hot vectors para calcular los gradientes, y en qué consiste el teacher forcing. |
| [07:33](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=453s) | **Generación: greedy decoding y beam search** | En la generación, la regla de decodificación elige el token a partir de los scores, y greedy decoding y beam search pueden dar comportamientos muy distintos. |
| [09:08](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=548s) | **Los LMs predicen scores, no tokens** | Potts sostiene que lo intrínseco al modelo es predecir score vectors, mientras que generar tokens es una regla externa que se decide aparte, y discute si basta con decir que predice el siguiente token. |
| [10:45](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=645s) | **Mecanismo uniforme y ejemplos de continuaciones** | Con ejemplos como 'Better late than' o 'The president of the US is', se muestra que lo que parece conocimiento del mundo es una continuación de alta probabilidad del prompt. |
| [12:16](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=736s) | **Instruction fine-tuning: el caso de ChatGPT** | Se describen los tres pasos del instruction fine-tuning de ChatGPT: supervised learning con ejemplos curados por humanos y ranking humano de las salidas. |
| [13:53](https://www.youtube.com/watch?v=7OOCV8XfMbo&t=833s) | **Supervisión humana y el feedback loop con prompts** | Potts concluye que el comportamiento sofisticado se debe en buena parte a la supervisión humana, y que los prompts que usamos hoy influyen en el fine-tuning futuro. |
