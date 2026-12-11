# Lecture 8: Reward Learning

**CS224R — Deep Reinforcement Learning** · Clase 8 de 19 · 1 h 05 min · [Ver en YouTube](https://www.youtube.com/watch?v=PDIxDhA9Z6Y)

## Resumen

Clase de Stanford CS224R que cierra offline RL (IQL y Conservative Q-learning) y arranca con reward learning. Se explica por qué especificar recompensas es difícil y se ven dos enfoques: clasificadores de ejemplos de objetivo (con entrenamiento adversarial, tipo GAN) y aprendizaje desde preferencias humanas o de IA, base del RLHF para language models.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** offline RL, distribution shift, IQL, asymmetric loss, Conservative Q-learning (CQL), log-sum-exp, goal classifier, GAN, preferencias por pares, Bradley-Terry / sigmoid, reward model, RLAIF

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PDIxDhA9Z6Y) | **Repaso de offline RL y distribution shift** | Se retoma el problema de aprender una política desde datos fijos y la sobreestimación de Q en acciones fuera del soporte de los datos. |
| [02:12](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=132s) | **IQL: pérdida asimétrica para V y Q** | Se explica por qué IQL usa una pérdida asimétrica para la value function (apuntar a mejores acciones) y L2 para Q (no optimizar por suerte del entorno). |
| [07:34](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=454s) | **Conservative Q-learning: penalizar Q fuera de distribución** | Se agrega al critic un término que baja los Q values de acciones de una distribución mu y sube los de acciones del dataset, obteniendo un lower bound. |
| [13:31](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=811s) | **Preguntas sobre alpha, mu y comparación con BC** | Se discuten el rol del hiperparámetro alpha, qué representa mu y por qué CQL puede superar a behavior cloning. |
| [18:16](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=1096s) | **CQL con log-sum-exp y aplicación en LinkedIn** | Con regularización por entropía, mu queda en forma cerrada y el término se vuelve un log-sum-exp; se muestra el caso de notificaciones en LinkedIn. |
| [23:37](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=1417s) | **Por qué ser conservador y resumen de offline RL** | Se justifica la pesimismo fuera del soporte de datos y se resumen los enfoques que mejoran sobre imitation learning. |
| [24:39](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=1479s) | **Reward learning: por qué las recompensas son difíciles** | Se motivan los casos (pouring, chatbots, manejo autónomo) donde no hay reward directo y los proxies o la imitación tienen límites. |
| [28:18](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=1698s) | **Clasificadores de éxito y su explotación** | Se propone entrenar un clasificador de estados exitosos como reward y se analiza cómo la política puede explotar sus debilidades. |
| [31:27](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=1887s) | **Agregar negativos de la política al clasificador** | Se presenta el algoritmo iterativo que etiqueta los estados visitados como negativos, con balanceo de datos y regularización. |
| [40:00](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=2400s) | **Conexión con GANs y resultados en robótica** | Se muestra que el esquema es un GAN (clasificador como discriminador, política como generador) y un ejemplo robótico que sube el éxito del 26% al 62%. |
| [45:18](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=2718s) | **Aprender rewards desde preferencias por pares** | Se plantea que comparar trayectorias es más fácil que puntuarlas y se define la probabilidad de preferencia con una sigmoid sobre la diferencia de rewards. |
| [53:58](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=3238s) | **Algoritmo de ranking y ejemplos de aplicación** | Se describe el muestreo de k trayectorias rankeadas, el entrenamiento por gradiente y ejemplos como el backflip simulado y manejo autónomo. |
| [57:40](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=3460s) | **Pipeline de LLMs: SFT, reward model y PPO** | Se explica el pipeline de pretraining, supervised fine-tuning y RL con un reward model entrenado con preferencias humanas. |
| [1:02:21](https://www.youtube.com/watch?v=PDIxDhA9Z6Y&t=3741s) | **RL con feedback de IA y cierre** | Se introduce RLAIF, se resumen los enfoques de reward learning y se mencionan otras formas de supervisión y unsupervised RL con goal setting. |
