# Lecture 14

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 14 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=8l4nI2q67p0)

## Resumen

La clase introduce el skill discovery y el hierarchical RL: agentes que descubren habilidades útiles sin recompensa específica, usando teoría de la información (entropía, KL divergence, mutual information). Después muestra cómo usar esas skills, con DIAYN, DADS y planificación model-based, y cierra con los diseños posibles de hierarchical RL.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** skill discovery, hierarchical reinforcement learning, entropía, KL divergence, mutual information, empowerment, soft Q-learning / MaxEnt RL, DIAYN (Diversity is All You Need), DADS (predictabilidad de skills), planificación model-based en el espacio de skills, options (option-critic), unsupervised reinforcement learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8l4nI2q67p0) | **Anuncios y repaso de RL previo** | Se dan anuncios del curso (homework 4, project milestone y charlas invitadas) y se repasan los tipos de RL vistos: online, off-policy y offline, junto con tareas definidas por recompensa. |
| [03:48](https://www.youtube.com/watch?v=8l4nI2q67p0&t=228s) | **Motivación biológica para descubrir habilidades** | Se plantea que agentes deberían descubrir comportamientos interesantes solos, con ejemplos de bebés explorando, habilidades núcleo en ranas y análisis de PCA sobre agarres humanos. |
| [06:26](https://www.youtube.com/watch?v=8l4nI2q67p0&t=386s) | **Diseñar tareas a mano es costoso** | Se hace un ejercicio de tareas posibles para un brazo robótico y se muestra que armar un benchmark como Meta-World requiere cuidar dificultad, horizonte y solubilidad de cada tarea. |
| [10:00](https://www.youtube.com/watch?v=8l4nI2q67p0&t=600s) | **Por qué usar jerarquías y abstracciones** | Se explica que las jerarquías de abstracción ayudan a planificar tareas largas y a explorar de forma más dirigida, como en el ejemplo del bebé que apila bloques. |
| [12:35](https://www.youtube.com/watch?v=8l4nI2q67p0&t=755s) | **Entropía y qué mide la distribución** | Se define entropía como esperanza del log de la probabilidad, se interpreta como amplitud de la distribución y se ilustra con una moneda sesgada. |
| [19:01](https://www.youtube.com/watch?v=8l4nI2q67p0&t=1141s) | **KL divergence: mode seeking vs mode covering** | Se define KL divergence como distancia asimétrica entre distribuciones y se muestra que KL(q\|\|p) busca modos mientras KL(p\|\|q) cubre todo el soporte. |
| [26:53](https://www.youtube.com/watch?v=8l4nI2q67p0&t=1613s) | **Mutual information y empowerment** | Se define mutual information como medida simétrica de dependencia, con ejemplos de lluvia y calles mojadas, y se presenta empowerment como MI entre acción y próximo estado. |
| [32:15](https://www.youtube.com/watch?v=8l4nI2q67p0&t=1935s) | **Soft Q-learning y exploración con entropía** | Se motiva reemplazar el argmax de Q por una política con entropía, usando la analogía del perro, y se muestra con ejemplos del ant que no se compromete pronto con un solo camino y es más robusto. |
| [41:09](https://www.youtube.com/watch?v=8l4nI2q67p0&t=2469s) | **Skills controlables condicionadas por z** | Se condiciona la política en una variable z para controlar la skill, y se distingue entropía de acciones de entropía de estados, mostrando que MaxEnt no alcanza para diversidad controlable. |
| [45:20](https://www.youtube.com/watch?v=8l4nI2q67p0&t=2720s) | **DIAYN: clasificador de skills como recompensa** | Se explica cómo entrenar un clasificador p(z\|s) y usar log p(z\|s) como recompensa, de modo que la política y el clasificador juegan del mismo lado para volver distinguibles las skills. |
| [50:31](https://www.youtube.com/watch?v=8l4nI2q67p0&t=3031s) | **Resultados de DIAYN y su relación con MI** | Se muestran skills aprendidas sin supervisión en half cheetah, ant y mountain car, y se conecta la recompensa con la descomposición de mutual information. |
| [54:14](https://www.youtube.com/watch?v=8l4nI2q67p0&t=3254s) | **Usar skills para resolver tareas nuevas** | Se discute aprender una política de alto nivel sobre z, y se señalan dos problemas: skills poco útiles y el costo de aprender otra política por encima. |
| [57:20](https://www.youtube.com/watch?v=8l4nI2q67p0&t=3440s) | **DADS: skills predecibles como proxy de utilidad** | Se propone maximizar mutual information condicional para que las skills sean novedosas y predecibles, entrenando un modelo de dinámica condicionado a la skill. |
| [1:03:06](https://www.youtube.com/watch?v=8l4nI2q67p0&t=3786s) | **Planificación model-based sobre skills** | Con el modelo de dinámica de skills se planifica qué z usar frente a una tarea, sin nuevos rollouts, y se muestra navegación zero-shot del ant y el humanoide. |
| [1:07:23](https://www.youtube.com/watch?v=8l4nI2q67p0&t=4043s) | **Resumen de skill discovery y preguntas** | Se resumen DIAYN y DADS y su uso de mutual information, y se abren avenidas como unsupervised meta-RL, seguido de preguntas de la clase. |
| [1:08:25](https://www.youtube.com/watch?v=8l4nI2q67p0&t=4105s) | **Diseño de algoritmos de hierarchical RL** | Se describe la arquitectura de políticas de alto y bajo nivel y cuatro ejes de diseño: goal-conditioned o no, pre-entrenada o end to end, self-terminating o fixed rate, y on-policy u off-policy. |
| [1:12:04](https://www.youtube.com/watch?v=8l4nI2q67p0&t=4324s) | **Ejemplos: locomoción, options y relay policy** | Se analizan trabajos de Heess, option-critic y relay policy learning mediante un ejercicio de votación sobre sus elecciones de diseño, y se muestra el resultado en la kitchen. |
| [1:19:54](https://www.youtube.com/watch?v=8l4nI2q67p0&t=4794s) | **Cierre, resumen de hierarchical RL y anuncios** | Se resumen beneficios y dificultades del hierarchical RL, como exploración y tareas largas frente a la inestabilidad, y se cierra con recordatorios de entregas y charlas. |
