# Lecture 8

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 8 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=dsoTn2VEXBk)

## Resumen

Clase introductoria de aprendizaje por refuerzo (RL) donde se plantea el problema de decisión secuencial, con el Markov decision process como marco formal. Se deriva el gradiente de política y el algoritmo REINFORCE, se discuten sus limitaciones de varianza y on-policy, y se introducen las funciones Q, V y advantage junto con el aprendizaje de valor y actor-critic.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Sequential decision making, Markov decision process (MDP), Propiedad de Markov, Política (policy) parametrizada, Imitation learning / behavior cloning, Gradiente de política, Log trick, REINFORCE, Reward-to-go, On-policy vs. off-policy, Funciones Q, V y advantage, Bootstrapping y actor-critic

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dsoTn2VEXBk) | **Logística y plan de la clase** | Recordatorios de la entrega del proyecto y de los homeworks 2 y 3, y el plan general de la clase sobre RL, políticas y Q-learning. |
| [00:39](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=39s) | **Por qué estudiar RL: consecuencias a largo plazo** | Se define RL como predicción de consecuencias a largo plazo de las acciones, se ilustra con el péndulo doble y el efecto mariposa, y se muestra que supervised learning ignora esas consecuencias. |
| [06:25](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=385s) | **Decisión secuencial frente a supervised learning** | Los datos dejan de ser iid porque cada acción cambia la distribución de lo que se observa después, y además no hay datasets curados ni una noción clara de éxito o de qué son las etiquetas. |
| [08:34](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=514s) | **Terminología: observación, estado y política** | Se distinguen observación y estado usando la alegoría de la cueva de Platón, y se fijan la notación de la política pi-theta y el mapeo de observaciones a acciones. |
| [13:20](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=800s) | **Imitation learning en conducción y sus problemas** | Se analiza el caso de NVIDIA 2016 que entrena una política con supervised learning sobre datos de conductores humanos, y se discuten sus fallas: falta de datos de errores, sin memoria temporal y sin garantía de mejora. |
| [16:28](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=988s) | **Recompensas, MDP y propiedad de Markov** | Se define la función de recompensa, las dinámicas de transición y el MDP completo, junto con la propiedad de Markov y la simplificación a un mundo totalmente observable. |
| [22:44](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=1364s) | **La tarea en RL como MDP completo** | En RL una tarea es el MDP entero (espacio de estados y acciones, distribución inicial, dinámicas y recompensa), con ejemplos de animación de personajes y de multi-robot. |
| [25:21](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=1521s) | **Anatomía de RL y estimación Monte Carlo del objetivo** | Se presentan las tres etapas de un algoritmo de RL (generar muestras, ajustar el estimador de retorno y mejorar la política) y se estima el objetivo promediando retornos de trayectorias. |
| [30:38](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=1838s) | **Derivación del gradiente de política y log trick** | Se pasa el gradiente de la integral a una expectativa usando la identidad del logaritmo, y se descompone la log-probabilidad de la trayectoria para que solo queden los términos que dependen de la política. |
| [38:38](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=2318s) | **Gradiente final, REINFORCE y comparación con imitation learning** | Se obtiene la forma final del gradiente, se describe el algoritmo REINFORCE y se muestra que con una recompensa constante sobre las acciones humanas equivale a maximum likelihood. |
| [45:33](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=2733s) | **Limitaciones: varianza y on-policy frente a off-policy** | Se explica que el estimador de gradiente tiene alta varianza y requiere datos on-policy, lo que vuelve ineficiente reutilizar experiencia pasada, y se discuten importance weights y trucos como los baselines. |
| [51:48](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=3108s) | **Reward-to-go para reducir la varianza** | Se corrige el gradiente para que cada acción solo use las recompensas posteriores a ella, ya que las acciones no pueden afectar el pasado, lo que baja la varianza sin cambiar el valor esperado. |
| [54:59](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=3299s) | **Q-learning: funciones Q, V y advantage con ejemplo de Tim** | Se introduce la idea de estimar retornos sin esperar al final de la trayectoria, y se definen las funciones Q, V y advantage usando la analogía del personaje Tim de la película About Time. |
| [1:05:00](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=3900s) | **Ejercicio del baterista: Q, V y advantage** | Se resuelve un ejercicio con una política que siempre elige no hacer nada, para calcular V, Q y advantage en un escenario determinístico donde solo se recompensa tocar la batería. |
| [1:11:56](https://www.youtube.com/watch?v=dsoTn2VEXBk&t=4316s) | **Bootstrapping y actor-critic online** | Se motiva actualizar predicciones sin esperar al final del juego usando el ejemplo del ajedrez, se aprende la función de valor por regresión con targets bootstrapped (como en backgammon y AlphaGo) y se arma un actor-critic online que usa el advantage para el gradiente. |
