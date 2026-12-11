# Tabular MDP Planning · Lecture 2

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 2 de 16 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=gHdsUUGcBC0)

## Resumen

Segunda clase de Reinforcement Learning de CS234 (Stanford, primavera 2024) sobre procesos de decisión de Markov tabulares. Se repasan la evaluación de políticas con ecuaciones de Bellman y los algoritmos policy iteration y value iteration, con demostraciones de mejora monotónica y de convergencia por contracción.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Markov decision process (MDP), Markov reward process (MRP), Factor de descuento (gamma), Función de valor, Ecuación de Bellman y Bellman backup, Policy evaluation, Policy iteration, Value iteration, Función Q (state-action value), Mejora monotónica de la política, Operador contractivo y norma L-infinito, Horizonte finito, Rollouts y estimación por simulación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gHdsUUGcBC0) | **Bienvenida, Ed y preguntas de repaso iniciales** | Se explica cómo responder los polls de repaso en Ed y se plantean las dos preguntas: el efecto de un gamma grande y si existen algoritmos con mejora monotónica. |
| [03:07](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=187s) | **Factor de descuento y aclaración sobre optimización** | Se corrige la primera pregunta (con gamma grande los rewards largos pesan más, no los cortos) y se aclara que la idea de optimización no sirve como distinción entre RL y ML supervisado, además del solapamiento con CS238. |
| [05:42](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=342s) | **Por qué estudiar MDP tabulares primero** | Se justifica empezar con el rover de siete estados porque permite ver con claridad ideas que luego sostienen AlphaGo, RLHF y policy gradients, y se fija el objetivo de tomar buenas decisiones dado un MDP. |
| [06:44](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=404s) | **Markov reward processes y función de valor** | Se recuerda el retorno con descuento y cómo la propiedad de Markov permite escribir el valor de un estado como recompensa inmediata más la suma ponderada por probabilidad de los valores de los estados siguientes. |
| [10:23](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=623s) | **MRP: solución analítica versus iterativa** | Se escribe V como (I - gamma P)^-1 R, se discuten el costo de la inversa matricial y la invertibilidad, y se introduce la iteración de programación dinámica como alternativa de costo cuadrático por iteración. |
| [14:00](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=840s) | **Definición de MDP y políticas** | Se define el MDP como la tupla (S, A, P, R, gamma), con dinámica que depende de la acción, y se introducen las políticas deterministas y estocásticas; fijada una política, el MDP se reduce a un MRP. |
| [17:42](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=1062s) | **Evaluación de políticas, conteo de políticas y unicidad** | Se escribe el Bellman backup para una política concreta, se calcula cuántas políticas hay (A^S) y se discute si el óptimo es único, con una pregunta sobre acciones inválidas. |
| [21:24](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=1284s) | **Política óptima: estacionariedad y búsqueda de políticas** | Se establece que en horizonte infinito la política óptima es determinista y estacionaria, que se define punto por punto en cada estado, y se motiva la búsqueda de políticas con mejora monotónica. |
| [24:00](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=1440s) | **Policy iteration y función Q** | Se describe el algoritmo: inicializar una política, evaluarla, calcular la función Q de esa política y mejorarla tomando el arg max de Q en cada estado hasta que la política deje de cambiar. |
| [27:10](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=1630s) | **Prueba de la mejora monotónica en policy iteration** | Se demuestra que la política obtenida por arg max de Q nunca empeora el valor, desarrollando la desigualdad recursivamente, y se aclara que una acción nueva seguida de la política vieja no alcanza por sí sola para probar la mejora global. |
| [36:33](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=2193s) | **Cuándo se detiene policy iteration y cota de iteraciones** | Se responde el Check Your Understanding: con óptimo único, si la política no cambia nunca vuelve a cambiar, y como hay A^S políticas deterministas el algoritmo termina en a lo sumo A^S iteraciones; también se discuten los empates. |
| [47:08](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=2828s) | **Value iteration y operador de Bellman** | Se compara policy iteration, que siempre mantiene una política aunque sea mala, con value iteration, que mantiene el valor óptimo para horizontes crecientes; se define el operador de Bellman con max y el criterio de parada con la norma L-infinito. |
| [57:03](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=3423s) | **Contracción del operador de Bellman y convergencia** | Se define operador contractivo y se prueba con la norma infinito que el backup de Bellman es contractivo para gamma menor que 1, lo que garantiza un único punto fijo; siguen preguntas sobre la prueba y sobre si la política extraída de value iteration mejora monotónicamente. |
| [1:08:24](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=4104s) | **Horizonte finito y evaluación por simulación** | Se muestra cómo cambia value iteration con horizonte finito, dando políticas distintas por paso, y se propone estimar el valor de una política con rollouts y cotas de concentración como Hoeffding, útil cuando el modelo es difícil de escribir. |
| [1:11:30](https://www.youtube.com/watch?v=gHdsUUGcBC0&t=4290s) | **Ejercicios del rover, terminología y cierre** | Se propone practicar con el rover, se repasa la terminología (modelo, política, función de valor, Q, contracción) y se adelanta que la próxima clase verá function approximation y el aprendizaje sin modelo. |
