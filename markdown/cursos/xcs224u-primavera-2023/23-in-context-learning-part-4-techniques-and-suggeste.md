# In-context Learning, Part 4: Techniques and Suggested Methods

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 23 de 50 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=0mXbM2j3Dzs)

## Resumen

Cuarta y última parte de la serie sobre in-context learning, dedicada a técnicas de prompting como demonstrations, chain of thought, self-consistency y Self-Ask, usadas en el marco de DSP para preguntas y respuestas de dominio abierto. El profesor también plantea que el prompt debe pensarse como diseño de sistemas de IA y da recomendaciones prácticas, como crear dev y test sets y combinar el LM con otras herramientas.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** in-context learning, demonstrations, few-shot prompting, selección de demostraciones, chain of thought, generic step-by-step con instrucciones, self-consistency, Self-Ask, reescritura iterativa de prompts, DSP, dsp.majority, dev y test sets

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0mXbM2j3Dzs) | **Introducción y advertencia sobre técnicas vigentes** | El profesor anuncia la última parte de la serie y aclara que las técnicas pueden quedar obsoletas pronto, aunque las lecciones sobre lo que funciona seguirán vigentes. |
| [00:35](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=35s) | **Demonstrations en prompts de QA de dominio abierto** | Se explica por qué incluir pares pregunta-respuesta como ejemplos ayuda al modelo, y por qué conviene usar respuestas y pasajes recuperados o generados por el propio LM en lugar de los gold. |
| [03:11](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=191s) | **Estrategias para elegir y transformar demostraciones** | Se presentan formas de seleccionar demostraciones por similitud o por cobertura de etiquetas, filtrarlas y reescribirlas con el LM para ajustarlas a su estilo y capacidades. |
| [05:18](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=318s) | **Prompts con texto generado por el mismo modelo** | Se advierte que los substrings del prompt pueden haber sido generados por otras llamadas al mismo LM, incluso de forma recursiva, y que esto es clave para alinear el comportamiento del sistema. |
| [05:50](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=350s) | **Validación automática de demostraciones con el LM** | Con el ejemplo de BERT y ELMo se muestra cómo usar el propio modelo para detectar demostraciones con evidencia irrelevante y descartarlas comparando su respuesta con el gold. |
| [08:58](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=538s) | **Chain of thought para problemas complejos** | Se explica que pedir la respuesta directa puede ser demasiado, y que las demostraciones con razonamiento paso a paso guían al modelo hacia respuestas más correctas, aunque también puede equivocarse. |
| [10:31](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=631s) | **Generic step-by-step con instrucciones explícitas** | Se muestra una variante genérica que usa instrucciones de alto nivel y un formato aprendido en el instruct fine-tuning, con un ejemplo de razonamiento lógico condicional donde el modelo mejora. |
| [12:05](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=725s) | **Self-consistency y votación por mayoría** | Se describe muestrear varios caminos de razonamiento y quedarse con la respuesta más frecuente, y cómo dsp.majority simplifica esta técnica dentro de un programa DSP. |
| [14:13](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=853s) | **Self-Ask combinado con búsqueda externa** | Self-Ask hace que el modelo descomponga preguntas multi-hop en subpreguntas, y estas pueden responderse con un motor de búsqueda como Google en lugar de confiar en el modelo. |
| [15:15](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=915s) | **Reescritura iterativa del prompt en multi-hop** | Se muestra cómo sintetizar evidencia de varias fuentes reescribiéndola con el LM, útil cuando la ventana de prompt es limitada o la información es muy compleja. |
| [16:21](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=981s) | **Resultados de DSP en benchmarks intensivos en conocimiento** | Se presentan los resultados de DSP en competencias de QA y diálogo de búsqueda de información, con ventajas grandes en datasets poco explorados como MuSiQue y PopQA, y se advierte que la brecha probablemente se cierre. |
| [17:56](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=1076s) | **Recomendaciones prácticas para trabajar con prompts** | Se sugiere crear dev y test sets antes de explorar, conocer el modelo y su instruct fine-tuning, y escribir código sistemático que trate el prompt como parte del diseño del sistema. |
| [19:30](https://www.youtube.com/watch?v=0mXbM2j3Dzs&t=1170s) | **Prompts con componentes preentrenados y herramientas** | Se propone combinar el LM con otros modelos preentrenados y herramientas como calculadoras o APIs del clima, y el video cierra invitando a explorar esa línea. |
