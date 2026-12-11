# Lecture 11: Model-Based RL

**CS224R — Deep Reinforcement Learning** · Clase 11 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=PvqyGnOirgA)

## Resumen

Clase de CS224R que primero hace un repaso de alto nivel de los algoritmos vistos (on-policy, off-policy, offline RL e imitation learning) y luego introduce el model-based RL: aprender un simulador de la dinámica y usarlo para planificar. Se cubren el planning con gradient descent y con métodos sampling-based (random shooting, cross-entropy method), el replanning con model predictive control, y cómo combinar modelos con value functions para horizontes largos. Cierra con un case study de manipulación diestra con una mano robótica de cinco dedos.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** model-based RL, dynamics model, reward model, planning, backpropagation a través de acciones, cross-entropy method, random shooting, model predictive control (MPC), replanning / closed loop, ensemble de modelos, value function para horizontes largos, distribution mismatch

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PvqyGnOirgA) | **Repaso de algoritmos de RL e imitation** | Se resume el mapa de algoritmos: on-policy, off-policy, actor-critic, Q-learning, offline RL e imitation learning, y qué requiere cada uno en datos online. |
| [04:47](https://www.youtube.com/watch?v=PvqyGnOirgA&t=287s) | **Idea central del model-based RL** | Se plantea aprender un simulador (física o video prediction) para predecir el futuro dado un estado y una acción, y se muestran ejemplos de dominios posibles. |
| [08:28](https://www.youtube.com/watch?v=PvqyGnOirgA&t=508s) | **Algoritmo base y qué puede fallar** | Se esboza el algoritmo (juntar datos, aprender el modelo, correr RL dentro) y se discuten problemas como la cobertura de datos y los errores del simulador. |
| [13:10](https://www.youtube.com/watch?v=PvqyGnOirgA&t=790s) | **Cómo aprender un modelo de dinámica** | Se ven opciones para el modelo: usar conocimiento previo, predecir en espacio de imagen o en una representación latente más barata, y aprender también un reward model. |
| [20:09](https://www.youtube.com/watch?v=PvqyGnOirgA&t=1209s) | **Planning con gradient descent sobre acciones** | Se hace backpropagation de las rewards hacia las acciones a través del dynamics model para optimizar una secuencia de acciones en un horizonte H. |
| [31:56](https://www.youtube.com/watch?v=PvqyGnOirgA&t=1916s) | **Optimización sampling-based y cross-entropy method** | Se presenta la optimización de orden cero: random sampling y el cross-entropy method, que refina iterativamente la distribución de acciones. |
| [39:19](https://www.youtube.com/watch?v=PvqyGnOirgA&t=2359s) | **Preguntas: qué es la policy y compute en test time** | Se aclara que el planner funciona como una policy no paramétrica que gasta mucho cómputo en tiempo real y se discuten acciones out of distribution y latencia. |
| [43:27](https://www.youtube.com/watch?v=PvqyGnOirgA&t=2607s) | **Gradientes vs sampling para planificar** | Se comparan pros y contras de ambos enfoques y se detalla el planning con random shooting y cross-entropy method con parallelización. |
| [48:43](https://www.youtube.com/watch?v=PvqyGnOirgA&t=2923s) | **Ejemplo de la colina y distribution shift** | Con un ejemplo de subir una pendiente se muestra cómo el desajuste de datos lleva a caerse del precipicio y cómo reentrenar con datos nuevos lo corrige. |
| [51:24](https://www.youtube.com/watch?v=PvqyGnOirgA&t=3084s) | **Open loop vs closed loop y MPC** | Se contrasta ejecutar toda la secuencia contra replanificar en cada paso (model predictive control), que es más robusto a errores del modelo y a entornos cambiantes. |
| [57:11](https://www.youtube.com/watch?v=PvqyGnOirgA&t=3431s) | **Warm starting y costo del replanning** | Se discute cómo inicializar el plan con el anterior para ahorrar cómputo y cuándo conviene replanificar menos seguido; se resumen ventajas y límites del planning. |
| [1:02:57](https://www.youtube.com/watch?v=PvqyGnOirgA&t=3777s) | **Horizontes largos: distillation y value function** | Se plantea destilar el planner en una policy y usar una value function al final del horizonte para aproximar horizontes largos. |
| [1:06:34](https://www.youtube.com/watch?v=PvqyGnOirgA&t=3994s) | **Case study: manipulación diestra con mano robótica** | Se describe un método con ensemble de redes y cross-entropy modificado que aprende a rotar objetos y escribir con una mano de 24 joints, con mucha mejor eficiencia de datos que los métodos model-free y resultados en hardware real. |
