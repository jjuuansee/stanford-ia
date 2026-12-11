# Stanford CS229M - Lecture 17: Implicit regularization effect of the noise

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 16 de 20 · 1 h 32 min · [Ver en YouTube](https://www.youtube.com/watch?v=60GqpISCtCU)

## Resumen

Clase de Stanford CS229M (Lecture 17, otoño 2021) sobre el efecto de regularización implícita del ruido en SGD. Se parte de un modelo heurístico con un proceso Ornstein-Uhlenbeck para funciones cuadráticas, luego se incorporan términos de tercer orden para funciones no cuadráticas, lo que produce un sesgo hacia regiones planas del loss. La conclusión es que SGD con ruido converge aproximadamente a un punto estacionario de un loss regularizado por la traza del Hessiano.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Stochastic gradient descent (SGD), Regularización implícita, Proceso Ornstein-Uhlenbeck, Contracción y ruido gaussiano, Varianza estacionaria del iterado, Término de tercer orden (Taylor), Hessiano y curvatura, Sesgo hacia regiones planas, Traza del Hessiano como regularizador, Subespacio K y K perp, Step size constante vs decreciente, Overparameterización

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=60GqpISCtCU) | **Plan de la clase y modelo de SGD con ruido** | Se presenta el enfoque heurístico de la clase y el modelo general de gradiente con ruido de media cero, cuya distribución puede depender del punto. |
| [04:21](https://www.youtube.com/watch?v=60GqpISCtCU&t=261s) | **Caso cuadrático 1D y proceso Ornstein-Uhlenbeck** | Se analiza la recurrencia con contracción y ruido gaussiano, mostrando que el iterado converge a una distribución con varianza del orden de eta·sigma². |
| [18:21](https://www.youtube.com/watch?v=60GqpISCtCU&t=1101s) | **Trade-off de ruido y decaimiento del step size** | Se discute por qué el ruido solo perjudica la convergencia en el caso convexo clásico y por qué conviene decrecer el step size al acercarse al mínimo. |
| [22:43](https://www.youtube.com/watch?v=60GqpISCtCU&t=1363s) | **Cuadrático multidimensional y descomposición en autovectores** | Se extiende el análisis a matrices A y covarianzas Σ diagonalizables simultáneamente, descomponiendo el problema en procesos OU independientes por autodirección. |
| [33:41](https://www.youtube.com/watch?v=60GqpISCtCU&t=2021s) | **Preguntas sobre escala del ruido y dependencia en eta** | Se aclara que la norma de la fluctuación del iterado crece como raíz de eta y se responde cómo mapear el ruido al covariance del minibatch en el mínimo. |
| [40:41](https://www.youtube.com/watch?v=60GqpISCtCU&t=2441s) | **Expansión de Taylor en funciones no cuadráticas** | Se aproxima el gradiente alrededor de 0 incluyendo el término de tercer orden, y se usa notación tensorial para escribir la dinámica. |
| [49:25](https://www.youtube.com/watch?v=60GqpISCtCU&t=2965s) | **Sesgo pequeño inducido por el término de tercer orden** | Se argumenta que el término cúbico es despreciable cuando el Hessiano es definido positivo, pero produce un sesgo de orden pequeño en casos 1D con curvaturas asimétricas. |
| [59:50](https://www.youtube.com/watch?v=60GqpISCtCU&t=3590s) | **Constant step size y trabajo previo (Bach 17)** | Se explica por qué el sesgo solo importa con step size constante, citando un paper previo y un resultado propio con estudiantes. |
| [1:02:24](https://www.youtube.com/watch?v=60GqpISCtCU&t=3744s) | **Regularización implícita con Hessiano y ruido degenerados** | Se analiza el caso de overparameterización donde H y Σ no son de rango completo: en el subespacio K perp el ruido y la contracción desaparecen y solo el término cúbico mueve al iterado. |
| [1:07:50](https://www.youtube.com/watch?v=60GqpISCtCU&t=4070s) | **Dinámica en el valle y dificultades prácticas** | Se describe cómo SGD rebota en el subespacio K mientras el término cúbico desplaza lentamente el movimiento hacia regiones más planas, junto con los costos y limitaciones de forzarlo. |
| [1:14:51](https://www.youtube.com/watch?v=60GqpISCtCU&t=4491s) | **Análisis del desvío respecto del proceso cuadrático** | Se define la diferencia r_t entre el iterado real y el cuadrático, y se promedia el término cúbico con la covarianza estacionaria para obtener la dirección de sesgo. |
| [1:23:06](https://www.youtube.com/watch?v=60GqpISCtCU&t=4986s) | **Dirección de sesgo y traza del Hessiano como regularizador** | Se interpreta la dirección de sesgo como gradiente de un regularizador y se muestra que SGD converge a un punto estacionario del loss regularizado por la traza del Hessiano. |
| [1:28:35](https://www.youtube.com/watch?v=60GqpISCtCU&t=5315s) | **Preguntas sobre cuarto orden, regularizador y planitud** | Se responde sobre el rol de derivadas de orden superior, por qué el regularizador va un orden arriba del término de movimiento y por qué los puntos planos serían mejores, adelantando el tema de Lipschitzness. |
