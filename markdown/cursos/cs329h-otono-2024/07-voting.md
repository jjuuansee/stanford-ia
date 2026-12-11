# Voting

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 7 de 8 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=1QpNZXL35NM)

## Resumen

Colin Megill, de Polis, presenta esta plataforma open source de deliberación a gran escala, en la que los participantes votan statements y se agrupan con PCA y K-means para encontrar consensos. Cuenta casos de uso en gobiernos, el paper con Anthropic sobre LLMs, el vínculo con Community Notes de Twitter y proyectos de OpenAI y DeepMind. En el cierre, discute robustez frente a adversarios, vote prediction y si los clusters realmente son emergentes.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Polis, sparse matrix de votos, PCA y K-means, consenso entre grupos, robustez adversarial, synthetic voters, vote prediction con LLMs, summarization con grounding, Community Notes, matrix factorization, Habermas machine, verificación de identidad anónima

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1QpNZXL35NM) | **Presentación de Colin y del proyecto Polis** | Colin cuenta su background, el paso de startup a nonprofit en 2019 y los gobiernos que usan la plataforma. |
| [02:42](https://www.youtube.com/watch?v=1QpNZXL35NM&t=162s) | **Qué es Polis y cómo funciona** | Se explica el sistema de statements votados (agree/disagree/pass), la matriz sparse y el uso de PCA y K-means para agrupar personas y hallar consenso. |
| [09:00](https://www.youtube.com/watch?v=1QpNZXL35NM&t=540s) | **Robustez y ataques adversariales al voto** | Se discute el caso Uber en Taiwán, la dificultad de detectar bots y votantes sintéticos con LLMs y el rol de la verificación de identidad. |
| [17:27](https://www.youtube.com/watch?v=1QpNZXL35NM&t=1047s) | **Ejemplo adversarial: expertos sintéticos** | Un caso hipotético de UK muestra cómo un actor con intereses económicos podría inyectar clusters falsos y expertos sintéticos. |
| [21:06](https://www.youtube.com/watch?v=1QpNZXL35NM&t=1266s) | **Cómo emergen los statements: caso San Juan** | Con el ejemplo del land bank en San Juan Islands se muestra cómo se ven los statements, el consenso entre grupos y los temas controversiales. |
| [25:47](https://www.youtube.com/watch?v=1QpNZXL35NM&t=1547s) | **Paper con Anthropic: LLMs en Polis** | Se presentan tareas de moderación, summarization con grounding y vote prediction, junto con los riesgos de reemplazar personas por LLMs. |
| [30:36](https://www.youtube.com/watch?v=1QpNZXL35NM&t=1836s) | **Topic modeling con LLM y despliegues reales** | Claude hace topic modeling en contexto sobre las salidas estadísticas, y se mencionan despliegues de UNDP en Timor-Leste y de Sitra en Finlandia. |
| [35:57](https://www.youtube.com/watch?v=1QpNZXL35NM&t=2157s) | **DeepMind, Habermas machine y declaraciones colectivas** | Se comenta el paper de DeepMind sobre LLMs que redactan statements de consenso y cómo llevar eso a Polis con ratings. |
| [42:18](https://www.youtube.com/watch?v=1QpNZXL35NM&t=2538s) | **Grants de OpenAI y constitución de Anthropic** | Se cuentan los proyectos de alineación con valores humanos del programa de OpenAI y el experimento de Anthropic con una constitución votada. |
| [46:06](https://www.youtube.com/watch?v=1QpNZXL35NM&t=2766s) | **Community Notes de Twitter y consenso** | Se explica cómo Community Notes usa matrix factorization para mostrar notas aprobadas por gente que vota distinto, y que en el fondo es un sistema de respuesta colectiva. |
| [53:31](https://www.youtube.com/watch?v=1QpNZXL35NM&t=3211s) | **Conexión con ciencia política y oportunidades** | Colin plantea unir sistemas open source de mapeo de opiniones con unidades de policy innovation, y se abre el espacio de preguntas. |
| [56:44](https://www.youtube.com/watch?v=1QpNZXL35NM&t=3404s) | **Problemas abiertos: clustering y vote prediction** | Se discuten alternativas de clustering (UMAP, jerárquico, basado en grafos) y mejorar la vote prediction con matrix factorization y LLMs. |
| [1:02:34](https://www.youtube.com/watch?v=1QpNZXL35NM&t=3754s) | **¿Es realmente emergente? Debate sobre clusters** | Un estudiante cuestiona si el algoritmo fijo impone estructura y propone que los participantes definan los clusters a partir de meta-preguntas. |
| [1:10:59](https://www.youtube.com/watch?v=1QpNZXL35NM&t=4259s) | **Escala, datos abiertos y cierre** | Colin invita a abrir un issue en GitHub, habla de la escala de las conversaciones y del posible rol futuro de los LLMs, antes de cerrar la clase. |
