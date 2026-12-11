# Lecture 19 - Reward Model & Linear Dynamical System

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 20 de 21 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=0rt2CsEQv6U)

## Resumen

Andrew Ng presenta dos generalizaciones del MDP: recompensas que dependen de estado y acción, y horizonte finito con políticas no estacionarias. Después explica Linear Quadratic Regulation (LQR), un caso especial de sistema lineal dinámico con costo cuadrático en el que la función de valor y la política óptima se calculan exactamente, sin aproximación.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** MDP (proceso de decisión de Markov), Recompensa por estado y acción, Horizonte finito vs. descuento, Política estacionaria vs. no estacionaria, Programación dinámica hacia atrás, Ecuación de Bellman, Sistema lineal dinámico, Función de costo cuadrática, LQR (Linear Quadratic Regulation), Linealización de un modelo no lineal, Función de valor cuadrática exacta, Ruido gaussiano en la dinámica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4s) | **Introducción y plan de la clase** | Se presenta el plan de la clase: generalizaciones del MDP y luego sistemas lineales dinámicos, junto con el repaso de fitted value iteration de la clase anterior. |
| [02:10](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=130s) | **Logística del curso y anécdota del helicóptero** | Se aclaran criterios de evaluación (pass-fail, C- como mínimo) y la carga de trabajo, y se afirma que los algoritmos vistos sirven para volar helicópteros a baja velocidad. |
| [04:23](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=263s) | **Recompensas que dependen de estado y acción** | La función de recompensa pasa a ser R(s, a), lo que permite modelar costos distintos por acción, y se reescribe la ecuación de Bellman con el max por fuera. |
| [11:00](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=660s) | **Definición del MDP de horizonte finito** | En lugar del factor de descuento aparece un horizonte T fijo, con una suma finita de recompensas y un final definido, con ejemplos como el combustible limitado de un helicóptero. |
| [15:13](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=913s) | **Políticas no estacionarias y transiciones dependientes del tiempo** | La acción óptima puede depender del tiempo que queda en el reloj, y se dan ejemplos como tráfico, clima o peso de un avión que cambian las transiciones con el tiempo. |
| [21:11](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=1271s) | **Programación dinámica para horizonte finito** | Se define el valor óptimo V*_t(s) y se deriva la recursión hacia atrás desde el último paso, con la expectativa sobre el siguiente estado en el caso continuo. |
| [28:24](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=1704s) | **Preguntas: horizonte infinito y valores acotados** | Se responde si con T tendiendo a infinito se obtiene value iteration usual, señalando que el valor no está acotado y que por eso se usa el factor de descuento. |
| [32:26](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=1946s) | **LQR: modelo lineal y función de costo cuadrática** | Se presentan los supuestos de LQR: dinámica S_{t+1} = A S_t + B a_t + w_t con ruido gaussiano, y recompensa -s'Us - a'Va con U y V semidefinidas positivas. |
| [40:22](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=2422s) | **Obtener A y B: aprendizaje a partir de datos** | Se explica cómo estimar las matrices A y B minimizando la diferencia cuadrática entre el estado siguiente real y el predicho a partir de trayectorias del helicóptero. |
| [43:12](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=2592s) | **Linealización de un modelo no lineal** | Con el ejemplo del péndulo invertido se aproxima la dinámica no lineal f por su tangente alrededor de un estado y acción típicos, y se llega a la forma lineal con A y B. |
| [56:14](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=3374s) | **LQR: caso base y paso inductivo de la recursión** | Se parte de que la acción óptima en el último paso es cero y se supone V*_{t+1} cuadrática, para mostrar que V*_t también resulta cuadrática con matrices Phi y Psi. |
| [1:08:14](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4094s) | **La política óptima de LQR es lineal, sin aproximación** | Al maximizar la expresión cuadrática sobre la acción se obtiene pi*(s) = L_t s, y se aclara que esto es exacto y no un ajuste por regresión lineal. |
| [1:11:23](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4283s) | **Resumen del algoritmo LQR completo** | Se resume la inicialización Phi_T = -U, Psi_T = 0, la recursión hacia atrás para Phi_t y Psi_t, el cálculo de L_t y la política final, subrayando que todo es exacto una vez fijado el modelo. |
| [1:15:48](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4548s) | **La política no depende de Psi ni del ruido** | Se muestra que L_t depende solo de Phi, por lo que la política óptima no depende de Sigma_w, aunque el valor sí, y se advierte que esto es específico de LQR. |
| [1:19:05](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4745s) | **Consejos prácticos sobre el ruido en robots** | Se recomienda agregar ruido para que el algoritmo sea robusto, pero importa más estimar bien A y B que afinar la forma exacta del ruido. |
| [1:20:40](https://www.youtube.com/watch?v=0rt2CsEQv6U&t=4840s) | **Cierre y última pregunta de la clase** | Se corrige una notación en la pizarra, se responde una última pregunta y se anuncia que la próxima clase es la última del curso. |
