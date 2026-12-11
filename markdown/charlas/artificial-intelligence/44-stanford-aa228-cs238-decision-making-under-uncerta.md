# Stanford AA228/CS238 Decision Making Under Uncertainty I Policy Gradient Estimation & Optimization

**Artificial Intelligence** · Clase 44 de 58 · 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=PgPNfPhG4Wc)

## Resumen

La clase explica cómo estimar el gradiente de la utilidad de una política parametrizada, usando un ejemplo de control de temperatura en un edificio. Se presentan tres métodos: diferencias finitas, gradiente por regresión lineal y el método de razón de verosimilitud (likelihood ratio), con su derivación paso a paso. Al final se anticipa que Kiana continuará con qué hacer con esos estimadores.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Política parametrizada π_θ, Utilidad U(θ), Gradiente de la utilidad, Diferencias finitas, Regresión lineal para estimar el gradiente, Perturbaciones muestreadas de una normal, Pseudo-inversa, Rollouts de Monte Carlo, Método de razón de verosimilitud (likelihood ratio), Log-derivative trick, Políticas estocásticas vs. determinísticas, Probabilidad de trayectoria

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PgPNfPhG4Wc) | **Recordatorios sobre la propuesta del proyecto** | Se repasan los requisitos de la propuesta, que el proyecto debe ser un problema de decisión secuencial, y se invita a consultar en office hours o en Ed. |
| [01:08](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=68s) | **Política parametrizada para controlar temperatura** | Se introduce la política que decide entre calefacción y AC según la temperatura, y por qué conviene parametrizarla con umbrales θ en vez de una tabla. |
| [03:47](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=227s) | **Gradiente de la utilidad y diferencias finitas** | Se define el gradiente de U(θ) como vector de derivadas parciales y se aproxima con diferencias finitas usando vectores base y un paso Delta. |
| [09:00](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=540s) | **Estimación del gradiente con regresión lineal** | Se generan perturbaciones aleatorias alrededor de θ, normalizadas y muestreadas de una normal, y se ajusta una recta que aproxima el gradiente. |
| [15:21](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=921s) | **Cálculo de ΔU y uso de la pseudo-inversa** | Se calculan las diferencias de utilidad con rollouts de Monte Carlo y se resuelve el ajuste con la pseudo-inversa, dado que la matriz no es cuadrada. |
| [19:03](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=1143s) | **Método de razón de verosimilitud: planteo de la utilidad** | Se escribe U(θ) como integral sobre trayectorias ponderada por P_θ(τ) y R(τ), y se explica qué representa la probabilidad de una trayectoria según la política. |
| [24:24](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=1464s) | **Log-derivative trick y forma de esperanza** | Se multiplica por uno para convertir la integral en una esperanza y se aplica el log-derivative trick para obtener el gradiente como esperanza. |
| [28:28](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=1708s) | **Políticas estocásticas frente a determinísticas** | Se comparan políticas deterministas, que devuelven siempre la misma acción, con estocásticas, que dan una distribución sobre acciones, y se justifica trabajar con el caso estocástico. |
| [31:46](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=1906s) | **Gradiente del log de la probabilidad de trayectoria** | Se descompone la probabilidad de la trayectoria en distribución inicial, transiciones y acciones de la política, se pasa a suma con el log y se eliminan los términos que no dependen de θ. |
| [39:23](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=2363s) | **Dudas sobre los límites de la sumatoria** | Se discute si la sumatoria va hasta D o D-1 por la dependencia de la transición del estado siguiente, y cómo se muestrean trayectorias en la práctica. |
| [43:11](https://www.youtube.com/watch?v=PgPNfPhG4Wc&t=2591s) | **Cierre del método y transición a Kiana** | Se resume que los tres métodos son formas de estimar el gradiente para optimizar θ, y se pasa la palabra a Kiana para lo que sigue con esos estimadores. |
