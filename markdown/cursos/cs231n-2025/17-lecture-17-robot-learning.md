# Lecture 17: Robot Learning

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 17 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=XSfmOH_xVSU)

## Resumen

Yunzhu Li (Columbia) da un panorama de robot learning: cómo se formula el problema (objetivo, estados, acciones, recompensas), en qué se diferencia la percepción robótica de la visión por computadora clásica, y los grandes enfoques para que un robot actúe: reinforcement learning, aprendizaje de modelos con planificación, imitation learning y robotic foundation models. Cierra con los desafíos abiertos, sobre todo la evaluación y los world models.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Robot learning, Sequential decision making, Reward y credit assignment, Percepción activa y embodied, Q-learning, Sim-to-real y domain randomization, Model-based planning, Neural dynamics model, Behavior cloning y cascading error, Diffusion policy, Vision-Language-Action models, Evaluación en el mundo real

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XSfmOH_xVSU) | **Introducción y contexto de robot learning** | Presentación del orador y comparación entre supervised/self-supervised learning y el aprendizaje de robots que interactúan con el mundo, junto con el auge de startups y empresas del área. |
| [04:50](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=290s) | **Formulación del problema: goal, states, actions, rewards** | Se define el marco agente-entorno con ejemplos (cart-pole, locomoción, Atari, Go, LLMs, doblar ropa) y se explica que robótica es un problema de optimización con restricciones físicas. |
| [12:41](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=761s) | **Percepción robótica vs. computer vision** | Los robots usan múltiples sensores, lidian con oclusiones y dinámica, y su visión es embodied, active y situated, acoplada a la acción. |
| [18:31](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=1111s) | **Reinforcement learning vs. supervised learning** | Se comparan ambos paradigmas: estocasticidad, credit assignment, no diferenciabilidad del entorno y nonstationarity. |
| [23:43](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=1423s) | **Q-learning, Atari y la saga AlphaGo** | Se explica la Q function con CNNs sobre píxeles, el ejemplo de Breakout y la evolución de AlphaGo a MuZero, StarCraft y Dota, con la bitter lesson. |
| [31:39](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=1899s) | **RL en el mundo físico: locomoción y manipulación** | Locomoción casi resuelta con sim-to-real y domain randomization, mientras la manipulación diestra sigue limitada, con problemas de sample efficiency y seguridad. |
| [36:24](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=2184s) | **Preguntas sobre sim-to-real y comandos de alto nivel** | Respuestas sobre cómo se randomiza la simulación, qué comandos da el humano y qué tan precisa debe ser la simulación en manipulación. |
| [41:38](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=2498s) | **Aprender modelos y planificación model-based** | Se aprende un forward model del entorno y se optimizan acciones por gradiente o sampling en GPU, con distintas representaciones de estado: píxeles, keypoints y partículas. |
| [47:58](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=2878s) | **Robot que hace dumplings con neural dynamics** | Un sistema con 15 herramientas y un modelo dinámico basado en partículas planifica a dos niveles y es robusto a perturbaciones humanas, superando a un simulador MPM. |
| [54:46](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=3286s) | **Imitation learning y behavior cloning** | Aprendizaje de políticas por supervisión desde demostraciones, el problema del cascading error, la recolección iterativa de datos e inverse reinforcement learning. |
| [59:30](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=3570s) | **Políticas implícitas y diffusion policy** | Se pasa de energy-based models a diffusion policy como clase de función para políticas, con resultados en tareas de manipulación fina. |
| [1:03:08](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=3788s) | **Robotic foundation models y Pi-Zero** | Se presentan los VLAs y su evolución (RT-1 a Pi-0.5), y el pipeline de Pi-Zero: pre-training con un VLM, post-training y evaluación sobre tareas dentro y fuera de distribución. |
| [1:11:01](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=4261s) | **Preguntas sobre velocidad y generalización de VLAs** | Se discute por qué las políticas son más lentas que los humanos, la necesidad de abstracciones de alto nivel en tareas largas y el origen de la generalización semántica. |
| [1:13:38](https://www.youtube.com/watch?v=XSfmOH_xVSU&t=4418s) | **Desafíos: evaluación y world models** | La evaluación real es costosa y ruidosa, el training loss correlaciona poco con el éxito, la simulación tiene sus límites y se plantea construir foundation world models. |
