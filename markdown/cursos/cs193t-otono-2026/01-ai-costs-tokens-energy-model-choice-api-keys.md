# AI Costs: Tokens, Energy, Model Choice & API Keys

**CS193T — Thinking with AI (Otoño 2026)** · Clase 1 de 7 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=l07K2cdLofM)

## Resumen

Clase sobre los costos reales de usar LLMs: cómo leer el reporte de uso de tokens en Claude Code (input, output, cache, skills), el impacto en electricidad y agua, y cómo elegir el modelo adecuado para cada agente según latencia y costo. También explica cómo funcionan las API keys, el riesgo de filtrarlas en código público y cierra con el rechazo político a los data centers de IA en las elecciones recientes.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Tokens de input y output, Prompt cache, Wall clock time vs API duration, Costo de skills en el context window, Latencia, Multi-agent workflow con guardrail agents, Selección de modelo por agente, API key, Fuga de API key en el código, Consumo de agua y electricidad por prompt, Multiplicadores de costo (imagen, video, reasoning), Data centers y votaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=l07K2cdLofM) | **Panorama de la clase y herramientas** | Se presenta el plan: reporte de tokens, impacto en recursos, elección de modelos, API keys, y las herramientas de la semana (Claude Code, Codex, Hopscotch, OpenRouter). |
| [02:17](https://www.youtube.com/watch?v=l07K2cdLofM&t=137s) | **Reporte /usage: duración y tokens** | Se recorre el comando /usage de Claude Code: costo total, duración API versus wall clock, y tokens de input y output (incluyendo el razonamiento). |
| [06:34](https://www.youtube.com/watch?v=l07K2cdLofM&t=394s) | **Cache e input tokens más baratos** | El cache guarda el cálculo de attention ya hecho sobre el contexto repetido, lo que da descuentos de hasta 90% en input tokens. |
| [09:49](https://www.youtube.com/watch?v=l07K2cdLofM&t=589s) | **Costo de skills y consejos de Claude** | Los skills habilitados suman tokens al context window en cada prompt aunque no se usen, y el reporte sugiere /clear, curar el contexto y usar modelos más baratos en subagentes. |
| [13:37](https://www.youtube.com/watch?v=l07K2cdLofM&t=817s) | **Impacto ambiental: agua y electricidad** | Estimaciones de Google y de investigadores sobre agua y energía por prompt, con multiplicadores para imagen, video, modo reasoning y contexto largo. |
| [18:28](https://www.youtube.com/watch?v=l07K2cdLofM&t=1108s) | **Latencia y elección de modelo** | Un modelo más grande no siempre es mejor: la latencia crece con el tamaño y se multiplica en workflows con varios agentes. |
| [21:08](https://www.youtube.com/watch?v=l07K2cdLofM&t=1268s) | **Caso: tutor de IA con guardrails** | Arquitectura del tutor Wayfinder con input guardrail agent, response generation agent y output guardrail agent que puede iterar varias veces. |
| [24:21](https://www.youtube.com/watch?v=l07K2cdLofM&t=1461s) | **Ejercicio: qué modelo para cada agente** | Se plantea elegir entre modelos de distinto tamaño y generación para cada agente y se da un tiempo de discusión. |
| [26:33](https://www.youtube.com/watch?v=l07K2cdLofM&t=1593s) | **Caso: Q&A de políticas con RAG** | Un guardrail de salida que verifica citas y alucinaciones exige un modelo más capaz que el que solo chequea reglas objetivas. |
| [29:49](https://www.youtube.com/watch?v=l07K2cdLofM&t=1789s) | **Qué es una API key y quién paga** | La API key funciona como credencial para que un programa use el modelo y facture a tu cuenta; permite que el instructor pague todo o que cada estudiante use la suya. |
| [34:29](https://www.youtube.com/watch?v=l07K2cdLofM&t=2069s) | **Riesgo de filtrar la API key** | Al hacer vibe coding de una web con LLM, la key puede quedar visible en el código público y cualquiera podría usarla a tu cargo. |
| [36:10](https://www.youtube.com/watch?v=l07K2cdLofM&t=2170s) | **Demo: Pirate Translator y view source** | Demostración con un sitio de ejemplo donde, al ver el código fuente de la página, se ve la API key hardcodeada en el JavaScript. |
| [41:55](https://www.youtube.com/watch?v=l07K2cdLofM&t=2515s) | **Elecciones y rechazo a data centers** | Resultados de las votaciones recientes: 40 de 41 medidas fueron contra data centers de IA, con el caso de Utah y Texas y la reacción de Elon Musk. |
