# Game Playing 2 - TD Learning, Game Theory

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 10 de 19 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=WoFwXj4p4Sc)

## Resumen

La clase continúa con juegos de dos jugadores de suma cero: muestra cómo aprender la función de evaluación con TD learning a partir de episodios generados por las propias políticas, y compara esto con Q-learning. Luego extiende el análisis a juegos simultáneos y no suma cero, con estrategias puras y mixtas, el teorema de von Neumann y el equilibrio de Nash.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** TD learning, Función de evaluación lineal, Features handcrafted, Minimax con profundidad limitada, Gradient descent sobre el error cuadrático, Diferencia TD: prediction vs. target, Q-learning vs. TD learning (on-policy / off-policy), Juegos simultáneos, Estrategias puras y mixtas, Matriz de pagos, Teorema de von Neumann, Equilibrio de Nash

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WoFwXj4p4Sc) | **Introducción y motivación con piedra, papel o tijera** | Se anuncian las fechas del proyecto y se plantea la pregunta de si revelar la estrategia perjudica en un juego simultáneo. |
| [02:44](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=164s) | **Repaso de minimax y evaluación con profundidad limitada** | Se recuerda la recurrencia de minimax y cómo una función de evaluación permite cortar la búsqueda a una profundidad fija. |
| [05:21](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=321s) | **Funciones de evaluación: diseño manual o aprendido** | Se compara diseñar a mano los pesos de los features en ajedrez con aprender esos pesos a partir de datos. |
| [07:59](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=479s) | **Modelo lineal de evaluación y features de backgammon** | Se define V(s) como predictor lineal de features y se arman features indicadoras para una versión simplificada de backgammon. |
| [12:14](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=734s) | **Generación de episodios y exploración con políticas** | Las políticas se derivan del V actual con argmax y se generan episodios, discutiendo si hace falta epsilon-greedy dado el azar de los dados. |
| [14:22](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=862s) | **Actualización TD: prediction, target y gradiente** | Se define el target como recompensa más V del sucesor y se deriva la actualización de gradient descent sobre el error cuadrático. |
| [20:22](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=1222s) | **Ejemplo numérico paso a paso de TD learning** | Se recorre un episodio con w inicial en cero, mostrando cómo las recompensas nulas no impiden actualizar los pesos al final del juego. |
| [28:52](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=1732s) | **Diferencias entre TD learning y Q-learning** | Se comparan la función V frente a Q, el carácter on-policy frente a off-policy y la necesidad de conocer las reglas del juego. |
| [30:25](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=1825s) | **Historia del aprendizaje en juegos y resumen** | Se repasan Samuel en damas, Tesauro en backgammon con TD(lambda) y redes neuronales, y AlphaGo y AlphaGo Zero. |
| [33:03](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=1983s) | **Juegos simultáneos y el Two-finger Morra** | Se presenta la diferencia entre juegos por turnos y simultáneos, y se juega el Two-finger Morra en clase. |
| [36:06](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=2166s) | **Matriz de pagos y estrategias puras vs. mixtas** | Se formaliza el juego como matriz de pagos desde la perspectiva del agente A y se definen estrategias puras y mixtas. |
| [40:20](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=2420s) | **Valor de un par de políticas mixtas** | Se calcula el valor esperado del juego cuando A usa una mezcla fija y B responde con otra, obteniendo -1/2. |
| [44:40](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=2680s) | **Estrategias puras con orden secuencial de jugadas** | Se compara el valor del juego según quién juega primero con estrategias puras, concluyendo que jugar segundo no es peor. |
| [49:27](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=2967s) | **Revelar una estrategia mixta: respuesta pura óptima** | Si A revela una estrategia mixta fija, la mejor respuesta de B es siempre una estrategia pura. |
| [54:15](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=3255s) | **Minimax sobre la probabilidad p de la mezcla** | Se modelan las dos rectas según la respuesta de B y se halla el p óptimo donde se cruzan, que da un valor de -1/12. |
| [1:04:24](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=3864s) | **Orden de jugadas y teorema de von Neumann** | Se muestra que el orden de juego no cambia el valor con estrategias mixtas, lo que enuncia el teorema minimax de von Neumann. |
| [1:11:11](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=4271s) | **Juegos no suma cero: el dilema del prisionero** | Se introducen los juegos no suma cero, con matrices de pagos separadas por jugador, usando el dilema del prisionero. |
| [1:14:14](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=4454s) | **Equilibrio de Nash y teorema de existencia** | Se define el equilibrio de Nash como el perfil donde ningún jugador gana cambiando unilateralmente, y se enuncia el teorema de existencia de Nash. |
| [1:17:26](https://www.youtube.com/watch?v=WoFwXj4p4Sc&t=4646s) | **Ejemplos de equilibrios y cierre del curso** | Se analizan los equilibrios del Morra colaborativo y del dilema del prisionero, y se mencionan security games como lectura para el proyecto. |
