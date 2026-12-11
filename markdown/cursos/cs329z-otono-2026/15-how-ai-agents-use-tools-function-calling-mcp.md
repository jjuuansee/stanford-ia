# How AI Agents Use Tools: Function Calling & MCP

**CS329Z — Engineering AI Agents (Otoño 2026)** · Clase 15 de 18 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=s0S38lz6O7M)

## Resumen

Clase sobre cómo los agentes usan herramientas (tool use). Cierra el tema de RAG con sus fallas (lost in the middle, citas alucinadas), explica por qué los LLMs necesitan tools y cómo se les enseña (Toolformer, ToolkenGPT, ToolLLM, Gorilla), y presenta las tres generaciones de interfaces estándar (REST, function calling, MCP) junto con benchmarks de evaluación.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Tool use, Lost in the middle, Needle in a Haystack, Citation hallucination, Toolformer, ToolkenGPT, ToolLLM / ToolBench, Gorilla y AST matching, Function calling, Model Context Protocol (MCP), Berkeley Function-Calling Leaderboard, Tau-bench y pass^k

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=s0S38lz6O7M) | **Agenda de la clase** | Se presenta el plan: cierre de RAG, por qué y cómo usar tools, interfaces estándar (REST, function calling, MCP) y datasets de evaluación. |
| [01:09](https://www.youtube.com/watch?v=s0S38lz6O7M&t=69s) | **Fallas de RAG: permisos, distracción, conflicto** | Se repasan los problemas de RAG en retrieval, lectura y loop, como permission leak, distracción, evidencia conflictiva, errores compuestos y prompt injection. |
| [03:15](https://www.youtube.com/watch?v=s0S38lz6O7M&t=195s) | **Lost in the middle y position bias** | Se muestra que los modelos usan mejor los documentos al inicio o al final del contexto y que más documentos recuperados no implican mejor resultado. |
| [07:36](https://www.youtube.com/watch?v=s0S38lz6O7M&t=456s) | **Citas alucinadas en sistemas con RAG** | Las citas generadas por LLMs también pueden ser falsas, con precisión y recall bajos en buscadores y casos reales en papers de conferencias. |
| [11:15](https://www.youtube.com/watch?v=s0S38lz6O7M&t=675s) | **Needle in a Haystack y preguntas sobre RAG** | Los tests con Claude 2.1 y GPT-4 muestran que el contexto largo no se usa de forma confiable, y se discuten las causas y alternativas. |
| [17:33](https://www.youtube.com/watch?v=s0S38lz6O7M&t=1053s) | **Por qué los LLMs necesitan tools** | Los modelos fallan en multiplicación larga, razonamiento de muchos pasos y datos posteriores al entrenamiento, lo que motiva delegar a calculadoras, código, búsqueda y APIs. |
| [23:27](https://www.youtube.com/watch?v=s0S38lz6O7M&t=1407s) | **Qué es una tool: interfaz de función** | Una tool es una interfaz de función externa al LLM, que genera el nombre y los argumentos de la llamada, con ejemplos de calculadora y clima. |
| [28:42](https://www.youtube.com/watch?v=s0S38lz6O7M&t=1722s) | **Preguntas sobre type checking y tools generadas** | Se discute que las llamadas son strings que pueden alucinarse y que el modelo puede crear tools nuevas sobre la marcha. |
| [30:49](https://www.youtube.com/watch?v=s0S38lz6O7M&t=1849s) | **Toolformer: aprender a usar tools** | Se explica cómo Toolformer elige dónde insertar llamadas a API, las ejecuta y las filtra comparando la pérdida con y sin la respuesta. |
| [43:09](https://www.youtube.com/watch?v=s0S38lz6O7M&t=2589s) | **Resultados de Toolformer y preguntas** | Toolformer, mucho más chico que GPT-3, rinde mejor en varias tareas, y se aclara cómo evolucionó el tool use hacia decisiones por turno. |
| [45:16](https://www.youtube.com/watch?v=s0S38lz6O7M&t=2716s) | **ToolkenGPT y el problema multi-hop** | Cada tool se trata como un token con embedding propio, pero el rendimiento cae mucho cuando hay que encadenar varias tools. |
| [50:29](https://www.youtube.com/watch?v=s0S38lz6O7M&t=3029s) | **ToolLLM: escalar a 16.000 APIs** | Se genera el dataset ToolBench con ChatGPT de forma sintética y se hace SFT de Llama para obtener ToolLlama, con una discusión sobre distillation. |
| [56:20](https://www.youtube.com/watch?v=s0S38lz6O7M&t=3380s) | **Gorilla: alucinación en llamadas a API** | Gorilla usa retrieval aware training y evalúa con árboles de sintaxis (AST) para cuantificar alucinaciones y precisión en llamadas a APIs. |
| [1:02:03](https://www.youtube.com/watch?v=s0S38lz6O7M&t=3723s) | **De entrenar al modelo a una interfaz estándar** | En lugar de reentrenar por cada API nueva, se propone describir las tools en un formato universal que cualquier modelo pueda usar en runtime. |
| [1:04:40](https://www.youtube.com/watch?v=s0S38lz6O7M&t=3880s) | **REST API y function calling** | Se comparan tres generaciones de interfaz; REST es para humanos y function calling usa JSON schema para que el modelo emita nombre y argumentos. |
| [1:09:23](https://www.youtube.com/watch?v=s0S38lz6O7M&t=4163s) | **MCP: protocolo para el ecosistema** | Model Context Protocol conecta cualquier aplicación de IA con cualquier tool mediante host, server y client, con tools/list y tools/call. |
| [1:13:02](https://www.youtube.com/watch?v=s0S38lz6O7M&t=4382s) | **Ejemplo de MCP y control de acceso** | Con un ejemplo de LMS y FastMCP se muestra cómo el server expone tools y controla quién accede a qué, sin exponer tokens al agente. |
| [1:15:08](https://www.youtube.com/watch?v=s0S38lz6O7M&t=4508s) | **Benchmarks de tool use y pass^k** | Se presentan el Berkeley Function-Calling Leaderboard, ToolBench y Tau-bench, y la métrica pass^k que mide consistencia en interacciones multi-turno. |
