# Lecture 13: A Graphical Model Perspective

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 11 de 14 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=foLeky2bxuw)

## Resumen

El profesor presenta un enfoque de modelos gráficos probabilísticos para el aprendizaje por refuerzo: primero explica variational inference y modelos de variables latentes (con ejemplos como el VAE y el Kalman filter), y después plantea el control como inferencia. A partir de ahí deriva un algoritmo de soft Q-learning y, por último, un método de meta-RL basado en inferencia variacional, conocido como PEARL.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Variational inference, Cota inferior variacional (ELBO), Modelos de variables latentes, Amortized variational inference, Control as inference, Variable de optimalidad, Soft Q-learning, Entropía de la política, Forward-backward algorithm, Meta-RL con variable latente de tarea, PEARL, Posterior sampling

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=foLeky2bxuw) | **Introducción y plan de la clase** | Se presenta el plan de la clase: variational inference, control como inferencia y, al final, un nuevo algoritmo de meta-RL, junto con una advertencia sobre la cantidad de matemática. |
| [02:13](https://www.youtube.com/watch?v=foLeky2bxuw&t=133s) | **Modelos de variables latentes: mezclas y VAE** | Se explica por qué conviene usar variables latentes discretas y continuas para modelar datos, con el ejemplo de una mezcla de Gaussianas y la integral sobre z que la vuelve intratable. |
| [09:42](https://www.youtube.com/watch?v=foLeky2bxuw&t=582s) | **Control como inferencia: comportamiento estocástico óptimo** | Se motiva el marco de control como inferencia con el ejemplo del perro que va hacia su dueño: el comportamiento óptimo pero estocástico de humanos y animales, y la idea de describirlo con un modelo probabilístico. |
| [12:20](https://www.youtube.com/watch?v=foLeky2bxuw&t=740s) | **Variational inference y la cota ELBO** | Se deriva la cota inferior variacional a partir de la log-likelihood usando Jensen, y se pasa a amortized variational inference con un único q(z\|x). |
| [17:08](https://www.youtube.com/watch?v=foLeky2bxuw&t=1028s) | **VAE: encoder, decoder y término KL** | Se interpreta la ELBO como encoder más decoder, con un término de reconstrucción y una penalización KL que evita que el encoder haga trampa; luego se responden preguntas sobre la elección de Gaussianas y del prior p(z). |
| [24:35](https://www.youtube.com/watch?v=foLeky2bxuw&t=1475s) | **Modelo gráfico de control con variable de optimalidad** | Se introduce la variable binaria de optimalidad O_t, cuya probabilidad crece exponencialmente con la recompensa, para describir un agente intencional que intenta ser óptimo. |
| [29:17](https://www.youtube.com/watch?v=foLeky2bxuw&t=1757s) | **Hidden Markov models y forward-backward** | Se hace un repaso de los HMM y del algoritmo forward-backward para inferir estados latentes a partir de observaciones, con una discusión sobre la dirección de las flechas en el modelo. |
| [33:58](https://www.youtube.com/watch?v=foLeky2bxuw&t=2038s) | **Mensajes backward, Bellman suave y política exponencial** | Se derivan los mensajes backward β y se muestra que dan una ecuación tipo Q-learning con log-sum-exp en lugar de max, y que la política es proporcional a la exponencial de la ventaja; también se aclara cómo se inicializa el pase hacia atrás en el horizonte T. |
| [46:04](https://www.youtube.com/watch?v=foLeky2bxuw&t=2764s) | **Variational inference sobre el modelo de control** | Se define una distribución variacional q(a\|s) sobre el modelo de control, se aplica la cota y se obtiene un objetivo con recompensa más entropía de la política, lo que lleva a soft Q-learning. |
| [53:28](https://www.youtube.com/watch?v=foLeky2bxuw&t=3208s) | **Soft Q-learning: exploración, robustez y preguntas** | Se comparan Q-learning y soft Q-learning con ejemplos de exploración con un robot tipo hormiga, diversidad de comportamientos y robustez en robots reales, y se responde una pregunta sobre el término softmax. |
| [1:02:31](https://www.youtube.com/watch?v=foLeky2bxuw&t=3751s) | **Meta-RL: tarea latente y PEARL como inferencia** | Se plantea el problema de meta-RL en el que el perro no conoce la tarea, se introduce una variable latente z para la tarea y se usa variational inference sobre el contexto de transiciones observadas para obtener el objetivo de PEARL. |
| [1:12:04](https://www.youtube.com/watch?v=foLeky2bxuw&t=4324s) | **PEARL: posterior sampling y eficiencia off-policy** | Se explica cómo PEARL adivina la tarea a partir del contexto, actúa como si fuera esa tarea y converge por posterior sampling, y se destaca que al ser off-policy es mucho más eficiente que RL-squared, MAML o ProMP. |
| [1:14:47](https://www.youtube.com/watch?v=foLeky2bxuw&t=4487s) | **Exploración en el círculo y estrategias alternativas** | Se discute la intuición del comportamiento de PEARL en una tarea con recompensa en un círculo y se reconoce que el posterior sampling no siempre es la mejor estrategia para explorar. |
| [1:14:47](https://www.youtube.com/watch?v=foLeky2bxuw&t=4487s) | **Cierre, próximas clases y recursos** | Se resume lo visto, se adelantan los temas de la próxima semana (generación de tareas propias, jerarquías y aprendizaje continuo) y se recomiendan tutoriales de Sergey Levine, el blog de PEARL y el curso de Berkeley. |
| [1:16:57](https://www.youtube.com/watch?v=foLeky2bxuw&t=4617s) | **Preguntas finales: epsilon-greedy vs. entropía** | Se compara la heurística de epsilon-greedy con el objetivo de entropía de la política y se aclara que ambos pueden combinarse, y que los algoritmos de RL profundo más fuertes usan objetivos blandos como soft actor-critic. |
