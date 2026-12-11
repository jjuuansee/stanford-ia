# Lecture 14: Hierarchical RL and Skill Discovery

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 12 de 14 · 1 h 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=4AnRLWmAdNM)

## Resumen

La clase de Stanford CS330 introduce el aprendizaje de skills sin supervisión y el aprendizaje por refuerzo jerárquico (HRL). Repasa conceptos de teoría de la información como entropía, KL-divergence y mutual information, y luego presenta algoritmos como DIAYN, DADS, Option-Critic, Relay Policy Learning y HIRO.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** skill discovery sin supervisión, aprendizaje por refuerzo jerárquico (HRL), entropía, KL-divergence, mutual information, empowerment, políticas condicionadas por skill (z), DIAYN, DADS y skill dynamics model, planificación basada en modelo en el espacio de skills, Option-Critic y opciones, hindsight relabeling y off-policy correction

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4AnRLWmAdNM) | **Introducción y plan de la clase** | Se presenta el temario: motivación de skill discovery, teoría de la información, algoritmos de skills y de HRL. |
| [01:09](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=69s) | **Motivación: skills sin supervisión y biología** | Se compara el aprendizaje autónomo de un bebé con estudios en ranas y con el análisis PCA de agarres humanos, que sugieren pocas habilidades núcleo. |
| [04:18](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=258s) | **Dificultad de diseñar un conjunto grande de tareas** | Se hace un ejercicio con ideas de tareas de manipulación y se discute que las tareas deben tener dificultad similar y compartir estructura. |
| [08:30](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=510s) | **Por qué usar niveles de abstracción jerárquicos** | Se explica que planificar a distintos niveles, como cocinar un cheesecake, mejora la planificación y la exploración en tareas de largo plazo. |
| [10:40](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=640s) | **Preguntas sobre jerarquías impuestas por humanos** | Se responde si una jerarquía definida por humanos puede ser subóptima y se anticipa que luego se aprenderán jerarquías junto con las skills. |
| [11:43](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=703s) | **Entropía y distribuciones** | Se define la entropía como medida de qué tan amplia o aleatoria es una distribución, ilustrada con una Bernoulli. |
| [15:56](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=956s) | **KL-divergence y su comportamiento mode-seeking** | Se define la KL-divergence como distancia entre distribuciones y se muestra que minimizarla respecto de q genera una distribución que busca modas. |
| [20:06](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=1206s) | **Mutual information y ejemplos de dependencia** | Se define la mutual information como medida de dependencia entre variables y se ilustra con ejemplos de lluvia, calles mojadas y vida en Marte. |
| [25:21](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=1521s) | **Empowerment como mutual information de acciones** | Se presenta el empowerment como la información mutua entre la acción actual y el próximo estado, que mide cuánto controla el agente su entorno. |
| [26:27](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=1587s) | **De soft Q-learning a políticas con skills** | Se parte de soft Q-learning con entropía y se plantea una política condicionada por un índice z que produzca comportamientos distintos según z. |
| [31:18](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=1878s) | **Recompensa por diversidad y juego de dos jugadores** | Se propone recompensar estados poco probables para otros z, con un clasificador entrenado con supervisión que compite con la política. |
| [37:36](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=2256s) | **Conexión con mutual information y número de skills** | Se muestra que el objetivo de diversidad equivale a maximizar la mutual information entre z y el estado, y se discute cuántos z usar. |
| [41:17](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=2477s) | **Reutilizar skills con una política de alto nivel** | Se propone aprender una política sobre los z para resolver tareas nuevas, como en DIAYN, y se señalan sus límites de utilidad y costo de muestras. |
| [44:23](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=2663s) | **Qué hace útil a una skill: predictibilidad y DADS** | Se propone que una skill es útil si sus consecuencias son predecibles, lo que lleva al algoritmo DADS con un modelo de dinámica de skills. |
| [55:02](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=3302s) | **Planificación en el espacio de skills y zero-shot** | Se usa el modelo de dinámica de skills para planificar con rollouts imaginarios y resolver tareas nuevas sin datos adicionales. |
| [57:37](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=3457s) | **Preguntas sobre DADS, empowerment y manipulación** | Se responde cómo entrenar el modelo de skills, su relación con el empowerment, por qué la manipulación es más difícil y cómo variar la diversidad. |
| [1:01:22](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=3682s) | **Marco de diseño del aprendizaje por refuerzo jerárquico** | Se introduce una arquitectura de dos niveles y cuatro ejes de diseño: goal-conditioning, entrenamiento previo o end-to-end, terminación y tipo on/off-policy. |
| [1:07:43](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=4063s) | **Ejemplos: Locomotor Controllers y Option-Critic** | Se analizan los diseños de Learning Locomotor Controllers y Option-Critic, con controladores de alto y bajo nivel y opciones que terminan solas. |
| [1:15:23](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=4523s) | **Relay Policy Learning y HIRO** | Se explican Relay Policy Learning, con demostraciones y relabeling de metas, y HIRO, con off-policy correction para entrenar jerarquías fuera de política. |
| [1:20:36](https://www.youtube.com/watch?v=4AnRLWmAdNM&t=4836s) | **Cierre y problema del huevo y la gallina** | Se resume la clase, se discute por qué no se usan muchos niveles jerárquicos y cómo mitigar la inestabilidad entre niveles. |
