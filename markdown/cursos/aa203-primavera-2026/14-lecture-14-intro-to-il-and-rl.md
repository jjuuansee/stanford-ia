# Lecture 14: Intro to IL and RL

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 14 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=7YdOx-ih0II)

## Resumen

Cierre de la unidad de control adaptativo (MRAC vs MIAC) y arranque del bloque de aprendizaje basado en datos: se presentan imitation learning (behavior cloning e inverse RL) y reinforcement learning, con su notación, MDPs, value functions y una taxonomía de algoritmos. La idea central es que IL y RL no son alternativas sino etapas complementarias de los pipelines modernos de autonomía y LLMs.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** model reference adaptive control (MRAC), model identification adaptive control (MIAC), certainty equivalence, behavior cloning, inverse reinforcement learning, covariate shift, Markov decision process, value function y Q function, model-free vs model-based, policy optimization vs value-based, sample efficiency y estabilidad, pipeline pre-training, SFT y RL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7YdOx-ih0II) | **Recap: system ID y MRAC** | Se repasa la motivación del control basado en aprendizaje, system identification como regresión y MRAC con análisis de estabilidad de Lyapunov, incluyendo el tema de identifiabilidad y persistent excitation. |
| [05:22](https://www.youtube.com/watch?v=7YdOx-ih0II&t=322s) | **MIAC y comparación con MRAC** | Se presenta el control adaptativo por identificación de modelo, la distinción entre certainty equivalent y enfoque cautious, y los trade-offs de flexibilidad versus garantías de estabilidad frente a MRAC. |
| [09:03](https://www.youtube.com/watch?v=7YdOx-ih0II&t=543s) | **Por qué IL y RL importan hoy** | Se motiva el pasaje a métodos end-to-end en robótica, conducción autónoma (Alpamayo) y alineación de LLMs y VLMs, todos entrenados con imitation learning o RL. |
| [11:12](https://www.youtube.com/watch?v=7YdOx-ih0II&t=672s) | **Aprender de demostraciones vs prueba y error** | Se contrasta el enfoque clásico basado en modelos con el planteo de aprender el mapeo estado-acción, ya sea con un teacher (IL) o con una señal de reward (RL), y se discute la limitación de IL por la calidad del experto. |
| [18:06](https://www.youtube.com/watch?v=7YdOx-ih0II&t=1086s) | **Supervised learning y maximum likelihood** | Se fija la notación de aprendizaje supervisado, el ajuste por mínimos cuadrados y su equivalente como maximum likelihood y negative log likelihood. |
| [23:21](https://www.youtube.com/watch?v=7YdOx-ih0II&t=1401s) | **Imitation learning: BC e inverse RL** | Se define imitation learning como transferencia de habilidades de un experto, con dos familias: behavior cloning (aprender la policy) e inverse RL (aprender el reward), con ejemplos de navegación y manejo. |
| [29:11](https://www.youtube.com/watch?v=7YdOx-ih0II&t=1751s) | **Behavior cloning y sus problemas** | Se muestra el ejemplo histórico del vehículo de CMU y por qué BC difiere del supervised learning: errores que se acumulan, constraints físicos, covariate shift y costo de los datos. |
| [36:10](https://www.youtube.com/watch?v=7YdOx-ih0II&t=2170s) | **Inverse RL y generalización** | Con el ejemplo del robot de almacén se explica que recuperar el reward puede generalizar mejor que copiar trayectorias cuando cambia el entorno. |
| [38:16](https://www.youtube.com/watch?v=7YdOx-ih0II&t=2296s) | **El lazo de RL y su terminología** | Se introduce la interacción agente-entorno, las trayectorias, y los conceptos de policy, environment, reward, value function y modelo, junto con la distinción model-free vs model-based. |
| [45:48](https://www.youtube.com/watch?v=7YdOx-ih0II&t=2748s) | **Por qué usar RL y en qué difiere** | Se destaca que RL descubre soluciones nuevas (Atari, AlphaGo move 37) y domina la locomoción de robots, y se lo diferencia del supervised learning por falta de supervisión, rewards demorados, credit assignment y datos no IID. |
| [52:54](https://www.youtube.com/watch?v=7YdOx-ih0II&t=3174s) | **Formalismo MDP y objetivo de RL** | Se define el MDP (estados, acciones, dinámica, reward, discount factor), la distribución de trayectorias y el objetivo de maximizar el reward descontado esperado, con ejemplos de ajedrez y cuadrúpedo. |
| [59:16](https://www.youtube.com/watch?v=7YdOx-ih0II&t=3556s) | **Value functions, Q function y óptimos** | Se presentan la state value function y la Q function, por qué Q es práctica para elegir acciones mediante argmax, y el concepto de value functions óptimas. |
| [1:05:32](https://www.youtube.com/watch?v=7YdOx-ih0II&t=3932s) | **Taxonomía de algoritmos de RL y trade-offs** | Se clasifican los algoritmos en model-free (policy optimization, value-based) y model-based, y se discuten sample efficiency, estabilidad, on/off policy y qué es más fácil de representar. |
| [1:11:25](https://www.youtube.com/watch?v=7YdOx-ih0II&t=4285s) | **IL y RL como etapas complementarias** | Se concluye que los pipelines de frontera combinan pre-training, SFT (imitation) y RL, tomando como ejemplo Alpamayo R1 de NVIDIA. |
