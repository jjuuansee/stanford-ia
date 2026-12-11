# Policy Search 2 · Lecture 6

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 6 de 16 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=8PwvNQ5WS-o)

## Resumen

Segunda clase sobre métodos de policy search de CS234: se repasa el policy gradient y se muestra cómo reducirle la varianza con baselines y actor-critic, junto con el trade-off sesgo-varianza de los estimadores n-step. Después se analizan los límites de estos métodos (sample efficiency, tamaño de paso, suavidad de la parametrización) y se llega al performance difference lemma, la cota con divergencia KL y el algoritmo PPO con clipping, la base de la tarea 2.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** policy gradient, baseline, advantage function, actor-critic, n-step estimators, trade-off sesgo-varianza, on-policy vs off-policy, importance sampling, performance difference lemma, divergencia KL, trust region, PPO clipped objective

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8PwvNQ5WS-o) | **Repaso de preguntas sobre policy gradient** | Se revisan las afirmaciones del Refresh Your Understanding: convergencia solo a óptimos locales, el peso del gradiente por el retorno o la Q-function. |
| [02:37](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=157s) | **Agenda: baselines, targets alternativos y PPO** | Se presenta el plan de la clase: baselines, por qué no introducen sesgo, targets alternativos y el objetivo de cubrir PPO para la tarea 2. |
| [04:13](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=253s) | **Baseline y prueba de que no introduce sesgo** | Se usa el reducir la varianza con el temporal structure y se demuestra paso a paso que restar un baseline que depende solo del estado deja el gradiente insesgado. |
| [12:28](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=748s) | **Algoritmo vanilla policy gradient y ventaja** | Se describe el algoritmo con rollouts, retornos, advantage estimado (retorno menos baseline) y actualización de la política, y se discute el uso de descuento. |
| [16:10](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=970s) | **Actor-critic: actor y crítico** | Se explica cómo el crítico (V o Q) aproxima el valor para reducir la varianza, mientras el actor es la política parametrizada, y se menciona A3C como ejemplo. |
| [19:55](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=1195s) | **n-step y trade-off sesgo-varianza** | Se comparan los estimadores de TD(0), n pasos y Monte Carlo, y se discute con un ejercicio de preguntas que el de un paso tiene bajo varianza y alto sesgo, y el de Monte Carlo lo opuesto. |
| [31:08](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=1868s) | **Límites: sample efficiency, step size y suavidad** | Se señalan tres problemas de los métodos on-policy: gran cantidad de rollouts necesarios, sensibilidad al tamaño de paso y cambios bruscos de la política al mover theta, ilustrados con una función logística. |
| [41:47](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=2507s) | **Performance difference lemma** | Se deriva el lema que relaciona el valor de dos políticas usando datos solo de la política vieja, pasando de trayectorias a distribuciones de estados y acciones y aplicando importance sampling. |
| [56:18](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=3378s) | **Cota con divergencia KL entre políticas** | Se explica que ignorar la diferencia entre las distribuciones de estados introduce un error acotado por la divergencia KL entre políticas, que es calculable a partir de los datos. |
| [1:02:04](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=3724s) | **PPO: penalización KL y múltiples pasos** | Se presenta la versión de PPO con optimización sin restricciones y penalización KL adaptativa, que permite reutilizar datos viejos para dar varios pasos de gradiente. |
| [1:06:47](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=4007s) | **PPO: clipped objective** | Se explica el clipping del ratio entre política nueva y vieja para evitar pesos de ventaja explosivos o nulos, y se resuelve un ejercicio sobre el comportamiento del objetivo según el signo de la ventaja. |
| [1:17:05](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=4625s) | **Resultados de PPO frente a TRPO** | Se muestran curvas en dominios MuJoCo donde PPO aprende con menos datos y con un algoritmo más simple que TRPO, aunque no se afirma un óptimo mejor. |
| [1:18:38](https://www.youtube.com/watch?v=8PwvNQ5WS-o&t=4718s) | **Detalles de implementación y cierre** | Se recomienda leer el trabajo que separa las mejoras algorítmicas de los detalles de implementación que influyen en la práctica, y se anticipa que la próxima clase cubre GAE y más teoría. |
