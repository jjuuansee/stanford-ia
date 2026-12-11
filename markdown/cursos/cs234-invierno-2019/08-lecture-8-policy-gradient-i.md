# Lecture 8 - Policy Gradient I

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 8 de 15 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=8LEuyYXGQjU)

## Resumen

Clase de Stanford CS234 sobre métodos de policy gradient en aprendizaje por refuerzo. Explica por qué parametrizar la política directamente puede ser preferible a aprender funciones de valor, cómo estimar el gradiente con el likelihood ratio sin conocer la dinámica del entorno y cómo reducir la varianza con estructura temporal hasta llegar al algoritmo REINFORCE.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Policy gradient, Políticas parametrizadas, Políticas estocásticas, Likelihood ratio, Score function, Diferencias finitas, CMA-ES, Óptimo local frente a global, Varianza y estimador insesgado, Estructura temporal (reward-to-go), REINFORCE, Softmax y políticas Gaussianas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8LEuyYXGQjU) | **Logística inicial y anuncio del tema** | Se mencionan la homework 2, las propuestas de proyecto y el anuncio de que hoy se empieza con métodos de policy gradient. |
| [00:36](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=36s) | **Motivación: estructura de dominio y búsqueda de políticas** | Se conecta con la imitation learning y el function approximation como formas de incorporar conocimiento previo, y se presenta la búsqueda directa de políticas como alternativa. |
| [03:19](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=199s) | **Políticas parametrizadas frente a métodos basados en valor** | Se explica que en lugar de una tabla de políticas o una función Q se parametriza la política directamente con pesos Theta, y se mencionan los actor-critic como combinación de ambos enfoques. |
| [05:27](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=327s) | **Ventajas y limitaciones de los métodos policy-based** | Se listan ventajas como la facilidad de especificar políticas, el buen desempeño en espacios continuos y la posibilidad de políticas estocásticas, y limitaciones como la convergencia a óptimos locales y la baja eficiencia muestral. |
| [07:36](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=456s) | **Por qué usar políticas estocásticas** | Se muestra que en MDP tabulares alcanza una política determinista óptima, pero en juegos como piedra-papel-tijera y en gridworlds con aliasing la aleatoriedad mejora el valor. |
| [13:23](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=803s) | **Objetivos episódicos y continuos de optimización** | Se define el valor de una política en escenarios episódicos y continuos, usando la distribución estacionaria o la recompensa promedio por paso. |
| [16:39](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=999s) | **Optimización sin gradiente: CMA-ES y exoesqueletos** | Se presentan métodos de optimización libres de gradiente y el caso del trabajo de Steve Collins sobre exoesqueletos que minimizan el costo metabólico usando CMA-ES. |
| [21:21](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=1281s) | **Métodos basados en gradiente y estructura secuencial del MDP** | Se justifica enfocarse en gradient descent y en métodos que aprovechan la estructura de decisión secuencial del MDP, a diferencia de CMA-ES. |
| [21:55](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=1315s) | **Diferencias finitas y robots AIBO en RoboCup** | Se explica el gradiente por diferencias finitas y el caso de Peter Stone optimizando la marcha de robots cuadrúpedos con 12 parámetros y pocos datos reales. |
| [30:46](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=1846s) | **Gradiente de política analítico y likelihood ratio** | Se asume una política diferenciable y se introduce el truco del likelihood ratio, que convierte el gradiente de la probabilidad de trayectorias en una expectativa con el gradiente del log. |
| [40:45](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=2445s) | **Descomposición de trayectorias y cancelación de la dinámica** | Se descompone el log de la probabilidad de una trayectoria en sumas y se muestra que los términos de la dinámica desaparecen, por lo que no hace falta conocer el modelo de transición. |
| [47:23](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=2843s) | **Score function y generalización del teorema del gradiente** | Se define la score function como el gradiente del log de la política y se extiende el resultado a objetivos episódicos, de recompensa promedio y de valor promedio. |
| [51:09](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=3069s) | **Varianza del estimador y estructura temporal** | Se señala que el estimador es insesgado pero ruidoso, se discuten ideas como bootstrapping y se introduce la explotación de la estructura temporal para reducir varianza. |
| [59:44](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=3584s) | **Reducción de varianza con retorno desde cada paso** | Se reorganiza la suma de gradientes para que cada recompensa sólo multiplique los términos de score anteriores, lo que lleva a usar el retorno Gt desde cada estado-acción. |
| [1:02:22](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=3742s) | **Algoritmo REINFORCE y preguntas sobre actualizaciones** | Se describe REINFORCE paso a paso: inicialización aleatoria, muestreo de episodios y actualización de Theta en cada paso, junto con preguntas sobre el sesgo de las actualizaciones. |
| [1:04:34](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=3874s) | **Políticas diferenciables: softmax, Gaussianas y redes** | Se presentan las clases de políticas con forma analítica del gradiente: softmax para acciones discretas, Gaussiana para acciones continuas y redes neuronales. |
| [1:09:51](https://www.youtube.com/watch?v=8LEuyYXGQjU&t=4191s) | **Encuesta de feedback y próximos temas del curso** | Se pide completar una encuesta anónima de feedback en Piazza y se adelanta que la próxima clase verá baselines y el tercer assignment sobre policy gradients. |
