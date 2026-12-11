# Part 7 · Self-Improvement and Deep Research Agents

**CS329A — Self-Improving AI Agents** · Clase 7 de 9 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=Uni9dqyuuDM)

## Resumen

Clase de Stanford CS329A sobre cómo mejorar modelos mediante búsqueda. Primero se ven AlphaCode y AlphaCode 2, que muestrean masivamente soluciones de código y las filtran, agrupan y puntúan para elegir cuáles enviar. Después se presenta Search-o1, un agente de deep research que genera búsquedas sobre la marcha y razona sobre los documentos recuperados para cubrir los knowledge gaps de los modelos de razonamiento.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Repeated sampling, pass@k y n@k, Clustering de soluciones, Scoring model (reward model), AlphaCode 2, Large reasoning models, Agentic RAG, Search-o1, Reason-in-documents, Knowledge gaps, Multi-hop QA, Calibración de confianza

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Uni9dqyuuDM) | **Introducción: mejorar modelos con búsqueda** | Se plantean dos tipos de búsqueda, el muestreo masivo en modelos de código y la búsqueda estilo deep research, relacionados con las homeworks 2 y 3. |
| [01:11](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=71s) | **AlphaCode: el problema de programación competitiva** | Se explica por qué resolver problemas de competitive programming de punta a punta es mucho más difícil que el autocompletado o HumanEval, y qué logró AlphaCode. |
| [03:44](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=224s) | **Pipeline de AlphaCode: pre-training, sampling y filtrado** | Se recorre el pipeline con pre-training sobre GitHub, fine-tuning con regularización GOLD, un millón de muestras por problema, filtrado con tests y clustering. |
| [08:28](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=508s) | **Evaluación en Codeforces y variabilidad** | Resultados en 10 concursos con ranking promedio 54.3% y discusión de por qué varía el desempeño entre contests, incluyendo el cuello de botella de la selección. |
| [13:41](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=821s) | **pass@k vs 10@k y escalado con muestras** | Se distingue pass@k de 10@k, se muestra la tendencia log-lineal con más muestras y tamaño de modelo, y el aporte del clustering. |
| [19:32](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=1172s) | **Limitaciones de AlphaCode y preguntas** | Se discute si escalar muestras tiene límites, la importancia de la diversidad y las debilidades: loss como proxy pobre, costo y problemas difíciles. |
| [24:48](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=1488s) | **AlphaCode 2: Gemini, scoring model y diversidad** | AlphaCode 2 reemplaza el pre-training por fine-tuning de Gemini Pro, usa una familia de modelos para diversidad y un scoring model aprendido para elegir candidatos. |
| [30:02](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=1802s) | **Resultados de AlphaCode 2 y costos del muestreo** | Con 100 muestras iguala a AlphaCode con un millón y llega a 43% de solve rate; se debate cómo reducir el desperdicio de muestras con refinamiento o RL. |
| [35:54](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2154s) | **Rol del scoring model y percentil humano** | Se aclara por qué el scoring model usa un dataset aparte y se compara AlphaCode 2 con humanos, cerca del percentil 85. |
| [39:34](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2374s) | **Discusión: complejidad de tareas y razonamiento embebido** | Ideas de los estudiantes para adaptar el muestreo a la dificultad, usar chain of thought, STaR, descomposición de tareas y tree search con backtracking. |
| [46:31](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2791s) | **Search-o1: motivación para deep research** | Se presentan los large reasoning models con knowledge cutoff y knowledge gaps, y por qué el RAG simple con una sola recuperación no alcanza en razonamiento multi-paso. |
| [50:12](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=3012s) | **Ejemplo de química: razonamiento vanilla, RAG y Search-o1** | Con un problema de química se comparan guess del modelo, documentos crudos que saturan el contexto y extracción de información relevante con Search-o1. |
| [54:59](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=3299s) | **Agentic RAG y módulo reason-in-documents** | Se explica cómo se disparan búsquedas con tokens especiales y cómo el módulo analiza y resume los documentos antes de volver a insertarlos en el razonamiento. |
| [59:13](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=3553s) | **Resultados: GPQA y multi-hop QA** | Search-o1 mejora al aumentar la cantidad de documentos y compite con expertos humanos en GPQA, además de lograr los mejores números en HotpotQA, 2Wiki, MuSiQue y Bamboogle. |
| [1:06:09](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=3969s) | **Conclusiones y Search-R1** | Se resume que reducir la incertidumbre y refinar documentos en múltiples turnos mejora el razonamiento, y se menciona Search-R1 que enseña a buscar con RL. |
| [1:09:23](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=4163s) | **Calibración y confianza de los modelos** | Se discute la relación entre probabilidad de las respuestas y correctitud, la sobreconfianza de los modelos y la investigación sobre hallucinations. |
