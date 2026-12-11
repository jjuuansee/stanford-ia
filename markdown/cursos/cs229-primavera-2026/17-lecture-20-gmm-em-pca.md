# Lecture 20: GMM (EM), PCA

**CS229 — Machine Learning (Primavera 2026)** · Clase 17 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=J7CossjMvEg)

## Resumen

Cierre del curso: se terminan las derivaciones del policy gradient (reward-to-go y baseline), se introduce PPO con importance sampling y clipping, y se presenta la variante CISPO. Luego se aplica RL a LLMs para entrenar razonamiento largo (chain of thought) con recompensas verificables, formulando la generación como un MDP y usando baselines por promedio de varias muestras.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** policy gradient, reward-to-go, baseline, importance sampling, PPO, clipping, CISPO, chain of thought, recompensa verificable, MDP para LLMs, on-policy, advantage function

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=J7CossjMvEg) | **Agenda y repaso del policy gradient** | Se presenta el plan de la clase (PPO y RL para LLMs) y se repite el estimador del gradiente con el peso dado por el reward de la trayectoria. |
| [03:47](https://www.youtube.com/watch?v=J7CossjMvEg&t=227s) | **El score function tiene esperanza cero** | Se demuestra que la esperanza del gradiente del log de la probabilidad es 0, por lo que sumar una constante que no dependa de a_t no cambia el gradiente. |
| [07:37](https://www.youtube.com/watch?v=J7CossjMvEg&t=457s) | **Reward-to-go: ignorar el pasado** | Usando la ley de la esperanza total y la propiedad de Markov, se muestra que las recompensas pasadas no aportan y solo cuenta el reward-to-go. |
| [15:45](https://www.youtube.com/watch?v=J7CossjMvEg&t=945s) | **Baselines y reducción de varianza** | Se explica que restar un baseline que dependa solo del estado no sesga el gradiente pero reduce la varianza, con ejemplos y preguntas de estudiantes. |
| [23:48](https://www.youtube.com/watch?v=J7CossjMvEg&t=1428s) | **Motivación de PPO y problema on-policy** | Se resume el algoritmo de policy gradient y se explica que es on-policy y no permite reutilizar muestras, lo que PPO intenta resolver con importance sampling. |
| [30:20](https://www.youtube.com/watch?v=J7CossjMvEg&t=1820s) | **Importance sampling y función advantage** | Se corrige la distribución de acciones con el ratio entre política nueva y vieja, aproximando la distribución de estados, y se reemplaza el reward por el advantage. |
| [38:28](https://www.youtube.com/watch?v=J7CossjMvEg&t=2308s) | **Clipping de PPO caso por caso** | Se analizan los cuatro casos según el signo del advantage y el ratio, y se llega a la fórmula con min y clip que aparece en los papers. |
| [47:30](https://www.youtube.com/watch?v=J7CossjMvEg&t=2850s) | **Preguntas sobre el clipping y epsilon asimétrico** | Se discute por qué el clipping ralentiza el aprendizaje y por qué epsilon alto y bajo se fijan distinto (estabilidad y diversidad). |
| [51:13](https://www.youtube.com/watch?v=J7CossjMvEg&t=3073s) | **CISPO: una variante de PPO** | Se compara CISPO con PPO: recorta el ratio en lugar de anular el gradiente, para mantener el aprendizaje y evitar términos muy grandes. |
| [56:30](https://www.youtube.com/watch?v=J7CossjMvEg&t=3390s) | **Chain of thought: few-shot y zero-shot** | Se introduce el chain of thought con thinking tokens y cómo se descubrió con few-shot y con el prompt 'let's think step by step'. |
| [1:00:44](https://www.youtube.com/watch?v=J7CossjMvEg&t=3644s) | **Entrenar razonamiento con RL en vez de SFT** | Se explica por qué el supervised fine-tuning de pensamientos escala mal y por qué RL con recompensas basadas solo en la respuesta final es preferible. |
| [1:03:31](https://www.youtube.com/watch?v=J7CossjMvEg&t=3811s) | **Formular la generación del LLM como MDP** | Se definen estados, acciones, dinámica determinista y recompensa binaria al final, verificada por parsing de la respuesta contra la ground truth. |
| [1:09:29](https://www.youtube.com/watch?v=J7CossjMvEg&t=4169s) | **Ratio por token y baseline por promedio** | Se escribe el ratio a nivel token y se calcula el baseline promediando recompensas de varias trayectorias de la misma pregunta, con ejemplos numéricos. |
| [1:13:44](https://www.youtube.com/watch?v=J7CossjMvEg&t=4424s) | **Preguntas: recompensa cero, reward hacking y cómputo** | Se discute la necesidad de una inicialización con recompensa no nula, el uso de LLMs como reward y el costo de las fases de generación, evaluación y entrenamiento. |
