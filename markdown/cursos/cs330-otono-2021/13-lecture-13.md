# Lecture 13

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 13 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=VGLqzbsOSJY)

## Resumen

La clase presenta offline reinforcement learning, que busca aprender políticas solo a partir de datasets recolectados previamente, sin interactuar con el entorno. Explica por qué el Q-learning offline falla (sobreestimación y distribution shift), revisa soluciones como CQL y extiende la idea a multitask y goal-conditioned RL.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** offline RL, replay buffer, on-policy vs off-policy, ecuación de Bellman, fitted Q-iteration, QT-Opt, distribution shift, CQL (conservative Q-learning), KL-divergence y restricción de soporte, advantage-weighted regression (AWR/AWAC), conservative data sharing, hindsight relabeling, goal chaining, actionable models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VGLqzbsOSJY) | **Receta del ML y límites del loop activo de RL** | Se recuerda que el ML moderno necesita datos masivos y modelos expresivos, y se explica por qué el loop de recolección activa limita el RL frente al aprendizaje supervisado. |
| [03:15](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=195s) | **Offline RL: off-policy, buffer y notación** | Se define offline RL como aprendizaje desde un dataset fijo, se compara on-policy con off-policy y el replay buffer, y se presenta la notación del objetivo. |
| [09:35](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=575s) | **Aplicaciones y capacidades de offline RL** | Se dan ejemplos donde recolectar datos es costoso o peligroso, y se describen tres capacidades: elegir los mejores comportamientos, generalizar y hacer stitching de trayectorias. |
| [13:31](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=811s) | **Fitted Q-iteration y QT-Opt en grasping** | Se repasa fitted Q-iteration con la ecuación de Bellman y cómo QT-Opt logra 96% de éxito en grasping con datos offline más una pequeña porción online. |
| [18:42](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=1122s) | **Por qué falla offline RL: sobreestimación del max** | Con Half Cheetah se muestra que el Q-learning offline no aprende porque el operador max sobreestima acciones nunca vistas, lo que produce distribution shift. |
| [25:44](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=1544s) | **Soluciones explícitas: restricciones de soporte y KL** | Se plantea restringir la política a la distribución del buffer mediante KL o soporte, y se llega a métodos implícitos como AWR y AWAC con pesos por advantage. |
| [33:52](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=2032s) | **Conservative Q-learning (CQL)** | Se explica CQL, que baja los Q-values de acciones fuera del soporte de los datos y los mantiene en las acciones vistas, superando a los baselines en tres benchmarks. |
| [41:46](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=2506s) | **Multitask offline: sharing de datos y distribution shift** | Se analiza por qué compartir datos entre tareas a veces ayuda y a veces perjudica, y se formaliza el relabeling como forma de controlar la distribución del dataset. |
| [51:15](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=3075s) | **Conservative data sharing (CDS)** | Se propone compartir un episodio con otra tarea solo si el Q conservador aumenta, lo que reduce la KL y supera a HIPI, a las heurísticas manuales y a compartir o no compartir datos. |
| [55:56](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=3356s) | **Offline goal-conditioned RL con hindsight relabeling** | Se plantea extender el hindsight relabeling a datasets sin rewards ni tareas, asignando una recompensa esparsa según el estado alcanzado. |
| [58:34](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=3514s) | **Actionable Models: negativos artificiales y relabeling** | Se presenta el trabajo de Chebotar que usa goals relabeleados y negativos generados con CQL para entrenar un modelo de mundo accionable sobre datos de MT-Opt. |
| [1:05:20](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=3920s) | **Goal chaining entre episodios con goals aleatorios** | Se explica cómo encadenar objetivos entre trayectorias distintas condicionando sobre goals aleatorios, para que el robot pueda pasar de una tarea a otra. |
| [1:10:44](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=4244s) | **Demos en robot: alcanzar imágenes objetivo** | Se muestran videos del robot alcanzando imágenes objetivo, con 92% de éxito en grasping, 74% en rearrangement y 66% en containment, incluso con objetos nunca vistos. |
| [1:15:55](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=4555s) | **Pre-entrenamiento no supervisado y fine-tuning** | Se muestra que pre-entrenar con actionable models, o usarlo como objetivo auxiliar, acelera el fine-tuning tanto en simulación como con datos reales. |
| [1:16:58](https://www.youtube.com/watch?v=VGLqzbsOSJY&t=4618s) | **Cierre y anticipo de la próxima clase** | Se resumen los temas vistos y se anticipa hierarchical RL con skill discovery para tareas de horizonte largo, recordando la entrega de homework 4. |
