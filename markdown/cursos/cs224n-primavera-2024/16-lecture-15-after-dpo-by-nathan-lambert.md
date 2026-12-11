# Lecture 15 - After DPO by Nathan Lambert

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 16 de 23 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=dnF463_Ar9I)

## Resumen

Nathan Lambert, investigador de Ai2, da una charla sobre qué viene después de DPO en el alineamiento de LLMs. Repasa la historia de RLHF y DPO, presenta RewardBench para evaluar reward models y compara DPO con PPO en experimentos empíricos, con una sesión de preguntas al final.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** DPO (Direct Preference Optimization), RLHF, PPO, Reward model, Modelo Bradley-Terry, Instruction tuning, Restricción KL y over-optimization, Modelo de referencia, RewardBench, Datos online vs offline, UltraFeedback, Reward hacking

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dnF463_Ar9I) | **Presentación del orador y del tema** | Se presenta a Nathan Lambert, su trayectoria y el enfoque de la charla sobre el estado del alineamiento después de DPO. |
| [03:14](https://www.youtube.com/watch?v=dnF463_Ar9I&t=194s) | **Historia de los LLMs hasta ChatGPT y RLHF** | Recorrido desde Shannon y el transformer hasta GPT-2, scaling laws, Stochastic Parrots y el rol de RLHF en ChatGPT. |
| [06:56](https://www.youtube.com/watch?v=dnF463_Ar9I&t=416s) | **Definiciones: instruction tuning, SFT y alignment** | Se distinguen instruction tuning, supervised fine-tuning, alignment y RLHF, y cómo se relacionan entre sí. |
| [10:04](https://www.youtube.com/watch?v=dnF463_Ar9I&t=604s) | **Objetivo de RLHF y modelo de preferencias** | Se explica el objetivo de RL con penalización KL y el modelo Bradley-Terry usado para convertir preferencias pareadas en un reward escalar. |
| [12:08](https://www.youtube.com/watch?v=dnF463_Ar9I&t=728s) | **DPO: idea central y comparación con PPO** | DPO reemplaza el reward model y el RL por una loss simple de optimizar con gradiente, y se discute si es mejor o peor que PPO. |
| [15:18](https://www.youtube.com/watch?v=dnF463_Ar9I&t=918s) | **Datos abiertos, Llama 2 y modelos sin censura** | Se repasan datasets como ShareGPT y Open Assistant, la reacción a Llama 2 y el auge de modelos sin filtros de rechazo. |
| [21:01](https://www.youtube.com/watch?v=dnF463_Ar9I&t=1261s) | **Zephyr, adopción de DPO y motivación de la charla** | Zephyr con UltraFeedback y un learning rate muy bajo marca el éxito de DPO, que luego escala a 70B y motiva investigar qué sigue. |
| [25:12](https://www.youtube.com/watch?v=dnF463_Ar9I&t=1512s) | **RewardBench: evaluación de reward models** | Se presenta el benchmark para reward models, su leaderboard, los modelos evaluados y la categoría Chat Hard, que no está saturada. |
| [33:37](https://www.youtube.com/watch?v=dnF463_Ar9I&t=2017s) | **Casos de dificultad y seguridad en reward models** | Ejemplos de metáforas difíciles y de seguridad en XSTest muestran cómo se comportan los reward models frente a rechazos y respuestas límite. |
| [36:42](https://www.youtube.com/watch?v=dnF463_Ar9I&t=2202s) | **Reward implícito de DPO y el modelo de referencia** | El reward de DPO depende de un modelo de referencia que muchas veces no se publica, y sin él los scores del benchmark caen. |
| [39:50](https://www.youtube.com/watch?v=dnF463_Ar9I&t=2390s) | **Experimentos DPO vs PPO con Llama 2 13B** | Se comparan DPO y PPO con Llama 2 13B cambiando datos, reward model y prompts, y se muestra que PPO mejora poco pero con mucho esfuerzo. |
| [46:41](https://www.youtube.com/watch?v=dnF463_Ar9I&t=2801s) | **Datos online vs offline y qué tiene PPO** | Se distingue entre datos frescos generados por la policy y etiquetas actualizadas, y por qué esto explica la ventaja de PPO según trabajos recientes. |
| [49:49](https://www.youtube.com/watch?v=dnF463_Ar9I&t=2989s) | **Variantes online de DPO y D2PO** | Se presentan métodos como self-rewarding y D2PO, que relabelan datos con reward models durante el entrenamiento, y se muestran experimentos con conteo de sustantivos. |
| [53:31](https://www.youtube.com/watch?v=dnF463_Ar9I&t=3211s) | **Datos humanos iterativos y post-training de Llama** | Se analiza cómo Llama 2 y Llama 3 combinan SFT, rejection sampling, PPO y DPO en iteraciones con nuevos datos humanos. |
| [56:12](https://www.youtube.com/watch?v=dnF463_Ar9I&t=3372s) | **Direcciones futuras y cierre de la charla** | Se mencionan la escasez de datos, la necesidad de modelos chicos, mejores evaluaciones y personalización como líneas abiertas. |
| [58:21](https://www.youtube.com/watch?v=dnF463_Ar9I&t=3501s) | **Q&A: online DPO y prompt matching** | Se responde por qué no alcanza con un buen reward model para hacer online DPO, citando el problema de distribución de prompts. |
| [1:03:08](https://www.youtube.com/watch?v=dnF463_Ar9I&t=3788s) | **Q&A: superar desempeño humano y crear datasets** | Se discute search como fuente de datos sintéticos y cómo construir datasets de forma sostenible con comunidades, competencias y workshops. |
| [1:05:55](https://www.youtube.com/watch?v=dnF463_Ar9I&t=3955s) | **Q&A: diferencias culturales entre empresas y academia** | Lambert compara los objetivos de Hugging Face y Ai2 y cómo cada organización define su aporte a la investigación en alineamiento. |
| [1:06:57](https://www.youtube.com/watch?v=dnF463_Ar9I&t=4017s) | **Q&A: reward hacking y cierre** | Se explica por qué el reward hacking es un problema fundamental de RL y se cierra la sesión con agradecimientos. |
