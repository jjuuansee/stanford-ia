# Part 4 · Learning from Feedback with Tools/Code

**CS329A — Self-Improving AI Agents** · Clase 4 de 9 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=Lxh9RF5S-K0)

## Resumen

Clase de Stanford CS329A sobre cómo los agentes de IA aprenden de feedback mediante tools y código. Se cubren tres papers: ReAct (combinar razonamiento y acciones con tool calls), RLEF (RL con execution feedback para generar código) y Constitutional AI (feedback generado por el propio modelo a partir de principios escritos por humanos). Incluye discusiones en clase sobre ruido en el entorno, límites del feedback binario y escalado a codebases grandes.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** ReAct, tool calling, grounding, hallucination, execution feedback, RLEF, PPO, public vs private tests, Constitutional AI, RLAIF, preference model, Pareto frontier helpfulness/harmlessness

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Lxh9RF5S-K0) | **Introducción y mapa de los tres papers** | Se presenta la clase: ReAct, RLEF y Constitutional AI como tres formas de autoaprendizaje que difieren en la fuente del feedback. |
| [01:41](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=101s) | **ReAct: motivación y combinación razonar-actuar** | El loop humano de pensar, actuar y observar se traslada a los LLMs, que sin grounding alucinan y no conocen el entorno. |
| [03:49](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=229s) | **Chain of thought vs acciones: cómo funciona ReAct** | ReAct combina razonamiento y tool calls mediante prompting, con trazas interpretables y acciones válidas restringidas como en una clasificación. |
| [09:05](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=545s) | **Ejemplo HotpotQA y thinking modes actuales** | Se recorre el ejemplo del Apple remote con pensamiento, búsqueda y observación intercalados, y se nota que los modelos modernos ya lo internalizan. |
| [12:15](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=735s) | **Preguntas: cuándo buscar y resultados contradictorios** | Se discute si el modelo sabe lo que sabe (calibración), el intercalado thought/act y cómo manejar búsquedas inconsistentes con majority voting. |
| [17:28](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=1048s) | **Resultados de ReAct en QA, fact-checking y WebShop** | ReAct reduce hallucinations y mejora en FEVER y WebShop frente a imitation learning, aunque queda lejos de expertos humanos y tiene limitaciones de costo y contexto. |
| [22:40](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=1360s) | **Discusión: feedback ruidoso y otros mecanismos cognitivos** | Los alumnos proponen reflexión, backtracking, confianza por repetición, descomposición de tareas, memoria, overthinking y delegar subtareas entre modelos. |
| [27:23](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=1643s) | **RLEF: execution feedback para coding agents** | Se presenta el framework de RL con PPO donde las acciones son código y la recompensa binaria viene de pasar o no los tests. |
| [30:31](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=1831s) | **Tests públicos y privados, token vs turn level** | Los tests públicos dan feedback durante la iteración y los privados definen el reward, con policy a nivel token y valor a nivel turno. |
| [35:12](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=2112s) | **Resultados de RLEF y preguntas** | RLEF mejora el solve rate en CodeContests y las ediciones se vuelven más dirigidas; se debate el reward binario, process vs outcome reward y SFT. |
| [43:41](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=2621s) | **Discusión: codebases que no entran en contexto** | Se plantean búsqueda iterativa, resúmenes y representaciones tipo grafo, como en Claude Code y SWE-bench. |
| [46:21](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=2781s) | **Constitutional AI: principios y etapa supervisada** | Se reemplaza el feedback humano por una Constitution de principios con ciclo de crítica y revisión usado para fine-tuning. |
| [51:38](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=3098s) | **Etapa de RL con AI feedback y preguntas** | Un preference model entrenado con la Constitution reemplaza el RLHF humano; se discute actualizar la constitución y continual learning. |
| [53:42](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=3222s) | **Resultados: frontera helpfulness vs harmlessness** | Constitutional RL con Chain of Thought logra la mejor Pareto frontier, y se mencionan trabajos posteriores como RLAIF, self-refine y self-correction. |
| [1:00:33](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=3633s) | **Recap de los tres enfoques** | Se resume cómo cada paper construye un feedback loop (entorno, tests, principios) para mejorar al modelo más allá de sus datos. |
| [1:03:16](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=3796s) | **Preguntas finales: agentes, workflows y harmlessness** | Se conversa sobre ciencia cognitiva y LLMs, si RL vuelve obsoletos los frameworks tipo ReAct, el formalismo de contexto/acción y restricciones de harmlessness. |
