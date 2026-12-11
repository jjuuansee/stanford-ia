# Stanford CS229M - Lecture 3: Finite hypothesis class, discretizing infinite hypothesis space

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 3 de 20 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=io-YFfXbIXk)

## Resumen

La clase introduce la convergencia uniforme para clases de hipótesis y demuestra una cota de generalización para clases finitas usando Hoeffding y la union bound. Después extiende el resultado a clases infinitas parametrizadas mediante un epsilon-cover por grilla y la continuidad Lipschitz de la pérdida, y cierra con una discusión sobre qué medida de complejidad conviene usar.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** convergencia uniforme, clase de hipótesis finita, cota de Hoeffding, union bound, riesgo en exceso (excess risk) y ERM, epsilon-cover, discretización por grilla, pérdida K-Lipschitz, log|H| como medida de complejidad, número de parámetros P, trade-off en la elección de epsilon, cotas no asintóticas vs asintóticas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=io-YFfXbIXk) | **Repaso y objetivo: convergencia uniforme** | Se retoma el objetivo de acotar el supremo de la diferencia entre riesgo empírico y poblacional, y se explica por qué no es lo mismo que fijar una sola h. |
| [03:13](https://www.youtube.com/watch?v=io-YFfXbIXk&t=193s) | **Teorema para clases de hipótesis finitas** | Se enuncia la cota uniforme con término ln\|H\| + ln(2/δ) sobre 2n, bajo pérdidas acotadas entre 0 y 1, y su corolario para el exceso de riesgo del ERM. |
| [06:03](https://www.youtube.com/watch?v=io-YFfXbIXk&t=363s) | **Qué dice la cota sobre tamaño de H y muestras** | Se interpreta que una clase más grande empeora la cota y que se necesita n mayor que log\|H\| para que la cota sea significativa. |
| [07:36](https://www.youtube.com/watch?v=io-YFfXbIXk&t=456s) | **Prueba del caso finito: Hoeffding y union bound** | Se aplica Hoeffding a cada h fija y luego la union bound sobre las \|H\| hipótesis para obtener la cota uniforme. |
| [14:32](https://www.youtube.com/watch?v=io-YFfXbIXk&t=872s) | **Elección de epsilon y cierre de la prueba finita** | Se despeja epsilon igualando la probabilidad de falla a δ, obteniendo la expresión final con ln\|H\| y ln(2/δ). |
| [16:23](https://www.youtube.com/watch?v=io-YFfXbIXk&t=983s) | **Comparación con cotas asintóticas: pros y contras** | Se contrasta la tasa 1/√n de la cota finita con la 1/n asintótica, y se destaca que la nueva cota no esconde dependencias de dimensión. |
| [21:40](https://www.youtube.com/watch?v=io-YFfXbIXk&t=1300s) | **Preguntas: diferenciabilidad y precisión finita** | Se responden preguntas sobre la diferenciabilidad de la pérdida, y sobre usar la cota con números de punto flotante contando modelos posibles por bits. |
| [26:53](https://www.youtube.com/watch?v=io-YFfXbIXk&t=1613s) | **Caso infinito: parametrización y teorema con Lipschitz** | Se plantea H parametrizada por theta en R^P con norma acotada por B y pérdida K-Lipschitz en theta, con cota de orden √(P/n) con dependencia logarítmica en B y K. |
| [33:12](https://www.youtube.com/watch?v=io-YFfXbIXk&t=1992s) | **Idea de la prueba: discretizar el espacio** | Se explica por qué la union bound sobre infinitos eventos falla y se propone usar un subconjunto de representantes que cubra a todos los demás eventos. |
| [37:32](https://www.youtube.com/watch?v=io-YFfXbIXk&t=2252s) | **Definición de epsilon-cover** | Se define epsilon-cover de un conjunto mediante una métrica y su equivalencia con la unión de bolas de radio epsilon centradas en los puntos de C. |
| [43:03](https://www.youtube.com/watch?v=io-YFfXbIXk&t=2583s) | **Construcción de la grilla y tamaño del cover** | Se construye un cover finito con una grilla de lado epsilon/√P en norma l2 y se cuenta que su tamaño es del orden (3B/epsilon)^P. |
| [52:00](https://www.youtube.com/watch?v=io-YFfXbIXk&t=3120s) | **Extender la cota de la grilla a todo el espacio** | Se aplica Hoeffding y union bound sobre C, y luego se usa la Lipschitzness para pasar de los puntos de C a todos los parámetros con error 2κε. |
| [59:35](https://www.youtube.com/watch?v=io-YFfXbIXk&t=3575s) | **Tamaño del cover y elección heurística de epsilon** | Se plantea que log\|C\| es del orden de P log(κB/ε) y se muestra con una heurística que tomar ε del orden de √(P/n) da una probabilidad de falla de e^(-P). |
| [1:01:57](https://www.youtube.com/watch?v=io-YFfXbIXk&t=3717s) | **Cálculo formal de constantes y cota final** | Se hace el cálculo más cuidadoso con constantes y el término logarítmico, y se llega a la cota con probabilidad mayor a 1 menos e^(-P). |
| [1:07:47](https://www.youtube.com/watch?v=io-YFfXbIXk&t=4067s) | **Por qué mostrar la prueba y trade-off de epsilon** | Se explica que la prueba por fuerza bruta es útil para ver la intuición y que el término de discretización crece solo logarítmicamente al achicar epsilon. |
| [1:10:27](https://www.youtube.com/watch?v=io-YFfXbIXk&t=4227s) | **Complejidad de la clase: log|H», P y normas** | Se discute que log\|H\| no sirve para clases infinitas, que conviene usar dimensión o normas de los parámetros, y se adelanta la complejidad de Rademacher para las próximas clases. |
