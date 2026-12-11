# Lecture 14 - Reasoning and Agents by Shikhar Murty

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 15 de 23 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=I0tj4Y7xaOQ)

## Resumen

La clase de CS224N (Stanford, primavera 2024) trata dos usos de los language models: razonar en dominios como matemática y razonamiento espacial, y actuar como agentes en entornos con instrucciones en lenguaje natural. Repasa técnicas de prompting como chain of thought y self-consistency, la distilación de razonamiento (Orca) y el self-training sobre rationales. También presenta evaluaciones contrafactuales que cuestionan si ese razonamiento es real o memorización, y cierra con benchmarks de agentes web y la brecha que todavía los separa de los humanos.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** chain of thought prompting, self-consistency, least-to-most prompting, distilación de razonamiento (Orca), REST (reinforced self-training), faithfulness de los rationales, evaluación contrafactual y memorización, agentes basados en lenguaje (language-conditioned policies), modelado de trayectorias como causal LM, relabeling iterativo de trayectorias, benchmarks MiniWoB, WebArena y WebLINX, modelos visión-lenguaje (LLaVA, Pix2Struct)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=I0tj4Y7xaOQ) | **Introducción: razonamiento y agentes con LLMs** | Se presentan los dos temas de la clase, razonamiento y agentes, y se aclara que gran parte del contenido es investigación reciente con muchas preguntas abiertas. |
| [00:35](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=35s) | **Tipos de razonamiento: deductivo, inductivo y abductivo** | Se define el razonamiento con ejemplos de cada tipo y se distingue entre formal e informal, usando el informal deductivo como foco de la clase. |
| [03:43](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=223s) | **Prompting para razonar: chain of thought y self-consistency** | Se explica chain of thought con ejemplos in-context y el prompt de 'let's think step by step', y luego self-consistency con votación mayoritaria sobre varios rationales, comparada con ensembling. |
| [06:49](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=409s) | **Descomposición en subproblemas: least-to-most prompting** | Se muestra cómo dividir un problema en sub-preguntas, resolverlas en orden y generalizar de pocos pasos de razonamiento a muchos más. |
| [10:05](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=605s) | **Distilación de razonamiento con Orca** | Se entrena un LLaMA de 13B con explicaciones paso a paso que produce GPT-4 sobre instrucciones de FLAN-v2, y se compara con Vicuna y ChatGPT en BigBench-Hard. |
| [16:34](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=994s) | **Self-training con rationales: REST** | Se alternan generar rationales, filtrarlos por respuesta correcta y hacer fine-tuning iterativo, con mejoras en GSM8K y Math que superan a rationales humanas. |
| [20:21](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=1221s) | **Fidelidad de los rationales de chain of thought** | Se prueba si la respuesta depende realmente del rationale mediante early exit y corrupción de pasos, lo que sugiere que en algunos datasets son explicaciones post-hoc. |
| [25:02](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=1502s) | **Contrafactuales: base 9, lógica y analogías** | Se evalúa si el rendimiento se mantiene al cambiar la base aritmética, la lógica o el alfabeto de las analogías, y se observa caída en modelos pero no en humanos. |
| [30:19](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=1819s) | **Agentes: definición, terminología y aplicaciones** | Se define el agente como una red que recibe observaciones y una instrucción y emite acciones, con ejemplos de navegación web, asistentes, programación y automatización de UI. |
| [34:04](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=2044s) | **Antecedentes pre-LLM: parsing, planes y RL** | Se repasan tres enfoques previos a los LLMs: semantic parsing de instrucciones a formas lógicas, aprendizaje de planes ejecutables y reinforcement learning directo sobre acciones. |
| [38:49](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=2329s) | **Agentes como modelado generativo de trayectorias** | Se factoriza la probabilidad de una trayectoria en dinámica del entorno y política del agente, y se propone usar un LM autorregresivo que prediga la siguiente acción, con prompting en loop. |
| [43:02](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=2582s) | **Benchmarks de agentes: MiniWoB, WebArena y WebLINX** | Se describen los entornos de evaluación, desde sandboxes simples de navegador hasta sitios con multi-tab y datos de interacciones reales con la posibilidad de consultar al usuario. |
| [46:45](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=2805s) | **Generación de datos sintéticos para entrenar agentes** | Se explora el entorno con un agente aleatorio, se usa un segundo LM para describir las trayectorias y relabelarlas iterativamente, y se usan esos ejemplos como demostraciones in-context con mejora de 13 puntos en MiniWoB. |
| [53:41](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=3221s) | **Modelos visión-lenguaje para agentes: LLaVA y Pix2Struct** | Se presentan agentes que leen screenshots en lugar de HTML, con LLaVA entrenado con datos de GPT-4 y Pix2Struct con un objetivo de preentrenamiento que predice HTML de parches enmascarados. |
| [57:25](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=3445s) | **Brecha de prompting y errores típicos de agentes** | Se muestra que el rendimiento cae al aumentar el horizonte de acciones y que los errores son triviales, como escribir el email en el campo de contraseña o repetir búsquedas, con una gran distancia respecto de los humanos. |
| [1:00:34](https://www.youtube.com/watch?v=I0tj4Y7xaOQ&t=3634s) | **Recap de la clase y preguntas finales** | Se resumen las técnicas de razonamiento, sus límites contrafactuales y el estado de los agentes, y se cierra con la invitación a explorar estos temas en los proyectos. |
