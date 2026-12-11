# Beyond LLMs: Agents, Emergent Abilities, Intermediate-Guided Reasoning, BabyLM

**CS25 — Transformers United** · Clase 24 de 50 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=ylEk1TE1uBo)

## Resumen

Clase de Stanford CS25 (Transformers United) con dos partes. Juan Lee/el primer expositor cubre las habilidades emergentes de los LLM, el razonamiento guiado por pasos intermedios (Chain-of-Thought y variantes) y el desafío BabyLM de entrenar modelos con datos de nivel infantil. Luego Div presenta los agentes de IA: por qué construirlos, sus componentes, memoria, personalización, comunicación multiagente, y los problemas de confiabilidad, seguridad y observabilidad.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** habilidades emergentes, phase transition, Chain-of-Thought, Tree of Thought, Program-of-Thought, BabyLM, pre-training con datos limitados, agentes de IA, niveles de autonomía, memoria de agentes y embeddings, personalización y user-agent alignment, sistemas multiagente, reflexión y verificación, permisos y sandboxing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ylEk1TE1uBo) | **Habilidades emergentes en modelos de lenguaje grandes** | Se explica qué es una emergent ability, la transición de fase según la escala, ejemplos de few-shot prompting y riesgos de escalar modelos. |
| [07:27](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=447s) | **Razonamiento con pasos intermedios y sus extensiones** | Se presenta Chain-of-Thought, sus límites en modelos chicos y en tareas no matemáticas, y variantes como Tree of Thought, Socratic Questioning y PoT. |
| [15:17](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=917s) | **Desafío BabyLM: entrenar con datos de niño** | Se describe la motivación de entrenar modelos chicos con unas 100 millones de palabras, el dataset mixto de habla transcripta y sus beneficios para eficiencia e interpretabilidad. |
| [19:27](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=1167s) | **Por qué construir agentes de IA** | Div plantea la tesis de que las personas se comunicarán con la IA en lenguaje natural, y compara al LLM con un CPU y al agente con una computadora completa. |
| [25:19](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=1519s) | **Demos de agentes: navegador, compras y examen de manejo** | Se muestran demos de un agente que reserva vuelos, pide comida desde el celular y aprueba el examen de manejo de California controlando el navegador. |
| [27:39](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=1659s) | **Agente como extensión digital y niveles de autonomía** | Se describe el agente como asistente personal sin barreras programáticas y una escala de autonomía de L0 a L5 tomada de los autos autónomos. |
| [29:46](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=1786s) | **Interacción con computadoras: APIs versus teclado y mouse** | Se comparan los dos caminos para que un agente opere computadoras: APIs, más seguras y controlables, y control directo de teclado y mouse, más libre pero riesgoso. |
| [33:06](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=1986s) | **Analogía del agente como computadora: LLM, memoria y SO** | Se traza el paralelo entre el LLM como CPU, la memoria como disco, la context window como RAM y la arquitectura de sistema operativo propuesta por Karpathy. |
| [35:50](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=2150s) | **Memoria a largo plazo y desafíos de embeddings** | Se discuten las limitaciones de la memoria basada en embeddings: escala, coherencia temporal, datos estructurados y adaptación en tiempo real. |
| [37:56](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=2276s) | **Personalización y alineación usuario-agente** | Se plantea cómo aprender preferencias del usuario de forma explícita e implícita, el aprendizaje online por fases día/noche y los riesgos de privacidad e inyección de prompts. |
| [42:12](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=2532s) | **Multiagente: paralelismo, especialización y comunicación** | Se compara un agente único con multi-threading, se explica la especialización por tareas, la jerarquía de managers y la necesidad de protocolos de comunicación entre agentes. |
| [50:35](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=3035s) | **Confiabilidad, loops y observabilidad de agentes** | Se discuten los problemas de confiabilidad, divergencia de la tarea, falta de feedback (caso AutoGPT), testing, deploy y observabilidad de agentes. |
| [55:16](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=3316s) | **Arquitectura de un asistente tipo Jarvis** | Se propone una arquitectura con capa de chat, motor de tareas, reglas de seguridad, routing a agentes especializados y reflexión para corregir errores. |
| [58:29](https://www.youtube.com/watch?v=ylEk1TE1uBo&t=3509s) | **Seguridad, permisos y sandboxing de agentes** | Se cierra con la necesidad de corrección de errores, permisos por capas, sandboxing y control de acciones irreversibles con riesgo financiero. |
