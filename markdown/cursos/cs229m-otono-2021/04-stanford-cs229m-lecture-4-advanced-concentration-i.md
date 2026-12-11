# Stanford CS229M - Lecture 4: Advanced concentration inequalities

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 4 de 20 · 1 h 31 min · [Ver en YouTube](https://www.youtube.com/watch?v=fKM6fcOkXuk)

## Resumen

La clase presenta desigualdades de concentración, que muestran que sumas y funciones de variables aleatorias independientes se concentran alrededor de su esperanza. Se desarrollan las variables sub-Gaussianas, la desigualdad de Hoeffding y la desigualdad de McDiarmid con su prueba, y se mencionan extensiones a variables no acotadas. Todo esto prepara la herramienta que se usará en la próxima clase, Rademacher complexity.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Desigualdades de concentración, Desigualdad de Chebyshev, Desigualdad de Markov, Variables sub-Gaussianas, Variance proxy, Función generadora de momentos (MGF), Cota de Chernoff y optimización de lambda, Desigualdad de Hoeffding, Desigualdad de McDiarmid, Condición de diferencias acotadas (bounded differences), Sensibilidades d+ y d- (van Handel), Desigualdad de Poincaré, Funciones Lipschitz, Variables sub-exponenciales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fKM6fcOkXuk) | **Repaso de clases previas y plan de la sesión** | Se recuerda el excess risk y la cota de uniform convergence, se anticipa que la próxima clase usará Rademacher complexity y hay un rato de logística con la pantalla compartida en Zoom. |
| [02:19](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=139s) | **Objetivos: concentración de sumas y de funciones** | Se fijan las dos familias de desigualdades a estudiar, colas de sumas de variables independientes y funciones con sensibilidad acotada, y se explica por qué son útiles en la teoría del aprendizaje estadístico. |
| [08:11](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=491s) | **Chebyshev y comparación con la cola Gaussiana** | Se presenta Chebyshev como cota sin estructura, se compara con el caso Gaussiano (log(1/δ) frente a 1/δ) y se muestra la diferencia entre decaimiento polinomial y exponencial. |
| [17:51](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=1071s) | **Definición de variables sub-Gaussianas** | Se define la sub-Gaussianidad mediante la función generadora de momentos, se da la versión equivalente con colas exponenciales en t cuadrado y se introduce el variance proxy. |
| [23:41](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=1421s) | **Equivalencia de definiciones y técnica de Chernoff** | Se muestra que las dos definiciones son equivalentes salvo constantes, usando Markov sobre potencias y exponenciales, y se optimiza lambda para obtener la cota de cola exponencial. |
| [33:18](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=1998s) | **Cola inferior y resumen de la idea sub-Gaussiana** | Se obtiene la cota para la cola inferior por simetría, se resumen las dos lecturas de sub-Gaussiana y se enuncia que la suma de sub-Gaussianas independientes también es sub-Gaussiana. |
| [36:29](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=2189s) | **Ejemplos: Rademacher, variables acotadas y Gaussianas** | Se verifica que las variables Rademacher, las acotadas en un intervalo [a, b] y las Gaussianas son sub-Gaussianas, con su variance proxy correspondiente, y se menciona un ejercicio de la tarea. |
| [43:53](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=2633s) | **Sub-exponenciales y prueba de la suma sub-Gaussiana** | Se presentan las variables sub-exponenciales como alternativa cuando la cola no es sub-Gaussiana, y luego se prueba la suma de sub-Gaussianas independientes factorizando la MGF por independencia. |
| [48:56](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=2936s) | **Funciones de variables independientes: McDiarmid** | Se enuncia la desigualdad de McDiarmid bajo la condición de diferencias acotadas, se verifica que una suma la cumple y se responde por qué no alcanza con pedir Lipschitz. |
| [59:58](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=3598s) | **Versión general de van Handel con sensibilidades** | Se relaja la condición de diferencias acotadas usando sensibilidades puntuales d+ y d-, y se compara el efecto de intercambiar el sup con la suma en la varianza proxy. |
| [1:06:42](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=4002s) | **Variables no acotadas: Poincaré y funciones Lipschitz** | Para variables Gaussianas se presenta la desigualdad de Poincaré sobre la varianza y, con funciones L-Lipschitz, una cota de cola sub-Gaussiana; luego hay preguntas sobre momentos superiores. |
| [1:13:48](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=4428s) | **Prueba de McDiarmid por descomposición telescópica** | Se definen las esperanzas condicionales z_i, se muestra que sus diferencias son centradas y acotadas por c_i y se combina todo con la MGF; la prueba se esboza por falta de tiempo. |
| [1:29:35](https://www.youtube.com/watch?v=fKM6fcOkXuk&t=5375s) | **Preguntas finales sobre la prueba y cierre** | Se aclara el paso de esperanza condicional por la ley de la esperanza total, se responden las últimas preguntas y se cierra la clase hasta el lunes siguiente. |
