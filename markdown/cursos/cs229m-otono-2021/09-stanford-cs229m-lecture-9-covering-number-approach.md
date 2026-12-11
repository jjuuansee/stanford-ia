# Stanford CS229M - Lecture 9: Covering number approach, Dudley Theorem

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 9 de 20 · 1 h 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=wDfardbL50I)

## Resumen

La clase retoma la complejidad de Rademacher y usa covering numbers para acotarla cuando la clase de funciones es infinita, discretizando el espacio de salidas. Demuestra el teorema de Dudley (chaining), muestra cómo pasar de la suma a una integral de la log covering number y cierra con cotas de covering para modelos lineales y composiciones Lipschitz.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Complejidad de Rademacher, Massart Lemma, Epsilon cover y covering number, Métrica L2 normalizada (rho, L2(Pn)), Discretización del espacio de salidas, Cota trivial por covering, Teorema de Dudley, Chaining, Integral de Dudley sobre log covering number, Versión mejorada con corte en alpha, Modelos lineales con norma 2,1, Composición Lipschitz para covering numbers

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wDfardbL50I) | **Repaso: Massart Lemma y clases de funciones finitas** | Se recuerda que una clase de funciones F equivale al conjunto de vectores Q en R^n y que la Massart Lemma acota la complejidad de Rademacher de conjuntos finitos. |
| [03:20](https://www.youtube.com/watch?v=wDfardbL50I&t=200s) | **Discretización del espacio de salidas y covering number** | Para clases infinitas se discretiza el espacio de salidas Q con un epsilon-cover, se define el covering number y se fija la métrica rho normalizada que coincide en ambas vistas. |
| [11:23](https://www.youtube.com/watch?v=wDfardbL50I&t=683s) | **Cota trivial por covering con Cauchy-Schwarz** | Se aproxima cada vector por su vecino en el cover, se controla el error con Cauchy-Schwarz y se aplica Massart para obtener una cota de Rademacher con log del covering number. |
| [19:24](https://www.youtube.com/watch?v=wDfardbL50I&t=1164s) | **Enunciado del teorema de Dudley** | Se presenta la cota de Dudley como una integral sobre epsilon de la raíz del log covering number dividida por raíz de n, válida incluso para funciones no acotadas. |
| [22:02](https://www.youtube.com/watch?v=wDfardbL50I&t=1322s) | **Intuición del chaining: capas anidadas de discretización** | Se explica que la cota trivial es demasiado pesimista porque la forma de Q limita la correlación con sigma, así que conviene discretizar de nuevo el residuo. |
| [29:24](https://www.youtube.com/watch?v=wDfardbL50I&t=1764s) | **Prueba de Dudley: descomposición en covers nested** | Se define una sucesión de epsilon-covers C_j con epsilon_j = 2^-j epsilon_0, se escribe v como suma telescópica de u_j - u_{j-1} y se acota cada término con Massart usando la desigualdad triangular. |
| [45:52](https://www.youtube.com/watch?v=wDfardbL50I&t=2752s) | **De la suma de covers a la integral de Dudley** | Se comparan los rectángulos de la suma con el área bajo la curva sqrt(log N(epsilon)) y se concluye que la suma está acotada por la integral con una constante, dando la forma final del teorema. |
| [53:56](https://www.youtube.com/watch?v=wDfardbL50I&t=3236s) | **Cálculo de la integral para covering polinomiales** | Se evalúa la integral de Dudley para covering number del tipo (1/epsilon)^R, obteniendo una cota de orden sqrt(R/n), y se discute cuándo la integral es finita. |
| [1:01:09](https://www.youtube.com/watch?v=wDfardbL50I&t=3669s) | **Covering a^(R/epsilon^2) y versión mejorada con corte alpha** | Se muestra que el caso exponencial en 1/epsilon^2 hace divergir la integral y se resuelve integrando solo desde alpha, con alpha inverso polinomial en n, para obtener una cota logarítmica. |
| [1:07:28](https://www.youtube.com/watch?v=wDfardbL50I&t=4048s) | **Caso epsilon^1.5 donde la integral no sirve** | Se hace una heurística con covering de orden 1/epsilon^1.5 y se muestra que el corte alpha no balancea bien el término 4alpha, por lo que la técnica no alcanza. |
| [1:09:32](https://www.youtube.com/watch?v=wDfardbL50I&t=4172s) | **Plan de la clase y covering en modelos lineales** | Se anuncia que el resto de la clase cubre covering para modelos lineales y redes, y se enuncia el resultado de Tom Zhang para funciones lineales con normas p y q conjugadas. |
| [1:15:58](https://www.youtube.com/watch?v=wDfardbL50I&t=4558s) | **Funciones lineales multivariadas y norma 2,1** | Se define la norma 2,1 de una matriz como suma de normas de filas o columnas y se muestra que la cota de covering de un lineal multivariado es la suma de cotas de cada salida, bloque básico de una capa de red. |
| [1:20:57](https://www.youtube.com/watch?v=wDfardbL50I&t=4857s) | **Composición Lipschitz para covering numbers** | Se demuestra que si phi es kappa-Lipschitz, el covering de phi composed F con radio epsilon se controla con el covering de F con radio epsilon/kappa, usando un cover de F compuesto con phi. |
| [1:24:52](https://www.youtube.com/watch?v=wDfardbL50I&t=5092s) | **Cierre, preguntas y adelanto de deep nets** | Se aclara que la Lipschitz se usa con norma L2 en salidas vectoriales, se responden preguntas y se anuncia que la próxima clase trata redes profundas. |
