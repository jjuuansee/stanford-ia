# Emergent Abilities and Scaling in LLMs

**CS25 — Transformers United** · Clase 13 de 50 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=tVtOevLrt5U)

## Resumen

La charla presenta el concepto de habilidades emergentes en LLMs: capacidades que aparecen de forma abrupta solo en modelos grandes y no se pueden predecir mirando modelos chicos. Muestra ejemplos como MMLU, BIG-bench y tareas de inverse scaling, y se centra en chain-of-thought prompting y self-consistency como técnicas que funcionan recién a cierta escala.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** habilidades emergentes, scaling laws, training FLOPS, few-shot prompting, inverse scaling, chain-of-thought, self-consistency, RLHF, perplexity, BIG-bench, MMLU, calidad de datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tVtOevLrt5U) | **Scaling predecible y origen de la emergencia** | Se recuerdan las scaling laws de Kaplan et al. y se introduce la idea de emergencia tomada de la física, con los ejemplos del uranio y el ADN. |
| [02:42](https://www.youtube.com/watch?v=tVtOevLrt5U&t=162s) | **Definición operativa de emergencia y ejes de escala** | Se define una habilidad como emergente si está ausente en modelos chicos y presente en grandes, y se explican FLOPS, parámetros y tamaño de datos como medidas de escala. |
| [05:22](https://www.youtube.com/watch?v=tVtOevLrt5U&t=322s) | **Ejemplos de emergencia en MMLU y BIG-bench** | Se muestran curvas de accuracy casi aleatorias en modelos chicos que saltan por encima del azar al superar cierto umbral de cómputo, con los casos de MMLU y la transliteración IPA. |
| [09:03](https://www.youtube.com/watch?v=tVtOevLrt5U&t=543s) | **Inverse scaling: tareas que empeoran con la escala** | Se analiza el caso del premio de Anthropic donde un modelo mediano repite la frase conocida en lugar de la pedida, y cómo el modelo más grande vuelve a resolverla bien. |
| [14:19](https://www.youtube.com/watch?v=tVtOevLrt5U&t=859s) | **RLHF y técnicas que solo ayudan en modelos grandes** | Se muestra que RLHF empeora el rendimiento zero-shot en modelos chicos pero lo mejora en los grandes, lo que vuelve difícil sacar conclusiones con modelos pequeños. |
| [15:58](https://www.youtube.com/watch?v=tVtOevLrt5U&t=958s) | **Marco conceptual de emergencia y calidad de datos** | Se presenta el diagrama de habilidades por escala, se comparan PaLM, LaMDA y GPT-3 en BIG-bench y se muestra con un ablation de verbos que más datos in-domain mejoran la tarea. |
| [21:49](https://www.youtube.com/watch?v=tVtOevLrt5U&t=1309s) | **Destilación de comportamientos y perplexity como eje** | Se explica cómo inducir instruction following en modelos chicos con RLHF y se propone usar la perplexity de WikiText-103 como eje alternativo a FLOPS para medir emergencia. |
| [25:00](https://www.youtube.com/watch?v=tVtOevLrt5U&t=1500s) | **Cambio de mentalidad: few-shot frente a fine-tuning** | Se muestra que el few-shot prompting de modelos enormes puede igualar o superar el estado del arte logrado con fine-tuning, y se discute cuándo conviene cada uno. |
| [27:38](https://www.youtube.com/watch?v=tVtOevLrt5U&t=1658s) | **Emergencia frente a tareas de producción** | Se contrasta la emergencia, útil para modelos generales pero costosa, con tareas de producción concretas donde conviene un modelo chico entrenado con datos específicos. |
| [29:42](https://www.youtube.com/watch?v=tVtOevLrt5U&t=1782s) | **Predicción de emergencia y escalado de arquitecturas** | Se plantea la predicción de habilidades futuras como línea de investigación abierta y se discute que no hay métodos principiados para escalar la arquitectura, más allá de la experiencia de ingeniería. |
| [32:55](https://www.youtube.com/watch?v=tVtOevLrt5U&t=1975s) | **Modelos accesibles para estudiar emergencia** | Se mencionan la API de OpenAI, UL2, BLOOM y OPT como opciones para investigar emergencia, y se aclara que hay habilidades que aparecen ya en modelos de 8B a 60B. |
| [34:33](https://www.youtube.com/watch?v=tVtOevLrt5U&t=2073s) | **Enfoques de empresas y foco en seguridad** | Se comenta que Anthropic adopta un enfoque centrado en seguridad para anticipar habilidades no deseadas, mientras que el ponente solo habla de lo que sucede en Google. |
| [37:49](https://www.youtube.com/watch?v=tVtOevLrt5U&t=2269s) | **Chain-of-thought: motivación y ejemplos básicos** | Se presenta chain-of-thought prompting como forma de guiar el razonamiento multi-paso con ejemplos que muestran los pasos intermedios, como el caso de las manzanas y las letras de nombres. |
| [41:26](https://www.youtube.com/watch?v=tVtOevLrt5U&t=2486s) | **Resultados de chain-of-thought en GSM8K y StrategyQA** | Se muestran curvas por escala donde chain-of-thought supera al prompting estándar y al estado del arte fine-tuneado en matemática escolar y razonamiento de sentido común. |
| [45:12](https://www.youtube.com/watch?v=tVtOevLrt5U&t=2712s) | **BIG-bench Hard y diferencias con RLHF** | Se describe el subconjunto BIG-bench Hard, donde chain-of-thought lleva a PaLM por encima del humano promedio en la mayoría de las tareas, y se aclara que no es lo mismo que RLHF. |
| [48:24](https://www.youtube.com/watch?v=tVtOevLrt5U&t=2904s) | **Por qué funciona chain-of-thought** | Se discute si el efecto depende de haber visto datos similares en el preentrenamiento, la analogía con el pensamiento humano en lenguaje y la pregunta abierta de por qué funciona. |
| [52:45](https://www.youtube.com/watch?v=tVtOevLrt5U&t=3165s) | **Emergencia de chain-of-thought en aritmética multi-paso** | Se muestra que tareas de aritmética multi-paso que no emergen con prompting estándar alcanzan cerca de 50% de accuracy con pasos intermedios, y se discuten los límites de los tokens y la arquitectura. |
| [56:57](https://www.youtube.com/watch?v=tVtOevLrt5U&t=3417s) | **Interpretabilidad de CoT y razonamiento multilingüe** | Se aclara que el chain-of-thought no garantiza ser el razonamiento real del modelo, y se muestra que el prompting en idiomas poco representados como bengalí o swahili funciona sorprendentemente bien. |
| [1:00:36](https://www.youtube.com/watch?v=tVtOevLrt5U&t=3636s) | **Por qué la escala mejora chain-of-thought** | Se analizan los errores corregidos al escalar de 62B a 540B parámetros y se concluye que el lenguaje guía el razonamiento, no solo el cómputo extra de prompts más largos. |
| [1:03:45](https://www.youtube.com/watch?v=tVtOevLrt5U&t=3825s) | **Self-consistency: muestreo y voto mayoritario** | Se explica cómo muestrear varias cadenas de razonamiento con temperatura y tomar la respuesta por mayoría, lo que sube la accuracy en GSM8K de 56 a 74 con unas 40 muestras. |
| [1:05:52](https://www.youtube.com/watch?v=tVtOevLrt5U&t=3952s) | **Direcciones futuras: prompting, benchmarks y eficiencia** | Se cierra señalando como líneas de trabajo abiertas la caracterización del prompting, la necesidad de benchmarks nuevos porque los actuales se saturan rápido y los métodos eficientes para usar LLMs. |
