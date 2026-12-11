# Stanford CS229M - Lecture 5: Rademacher complexity, empirical Rademacher complexity

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 5 de 20 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=tkJd2B98hII)

## Resumen

La clase presenta la complejidad de Rademacher como herramienta para acotar la diferencia entre el riesgo empírico y el poblacional, de forma más fina que el conteo de parámetros. Se demuestra la cota en esperanza con la técnica de simetrización, se estudia el caso de clasificación binaria con pérdida 0-1 y se introduce la versión empírica para obtener cotas con alta probabilidad.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** uniform convergence, excess risk, complejidad de Rademacher (Rademacher complexity), variables de Rademacher, cota de generalización por Rademacher complexity, familia de pérdidas vs. clase de hipótesis, clasificación binaria con pérdida 0-1, simetrización (symmetrization), Rademacher complexity empírica, cotas con alta probabilidad, invarianza por traslación, regularización por complejidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tkJd2B98hII) | **Repaso de uniform convergence y cotas previas** | Se recuerdan las cotas de excess risk por uniform convergence para clases finitas y para clases parametrizadas por p parámetros. |
| [03:58](https://www.youtube.com/watch?v=tkJd2B98hII&t=238s) | **Limitaciones de las cotas por número de parámetros** | Se explica por qué las cotas que dependen de p exigen n mucho mayor que p, algo poco realista en redes sobreparametrizadas. |
| [06:41](https://www.youtube.com/watch?v=tkJd2B98hII&t=401s) | **Objetivo: complejidad más fina y regularización** | Se plantea buscar una complejidad que dependa de la norma o estructura de los parámetros y de la distribución, y que sirva para regularizar. |
| [09:20](https://www.youtube.com/watch?v=tkJd2B98hII&t=560s) | **Plan: cota en esperanza y luego alta probabilidad** | Se anticipa que primero se acota la esperanza del gap uniforme y después se pasa a una cota con alta probabilidad. |
| [11:06](https://www.youtube.com/watch?v=tkJd2B98hII&t=666s) | **Definición de Rademacher complexity** | Se define la complejidad de Rademacher de una familia de funciones como la correlación máxima entre sus salidas y signos aleatorios ±1. |
| [16:26](https://www.youtube.com/watch?v=tkJd2B98hII&t=986s) | **Monotonía en n y preguntas sobre la escala de f** | Se responde que la complejidad no tiene por qué ser trivialmente decreciente en n y que depende de la escala de f. |
| [18:01](https://www.youtube.com/watch?v=tkJd2B98hII&t=1081s) | **Teorema: generalización acotada por Rademacher complexity** | Se enuncia que el gap esperado entre riesgo empírico y poblacional de la familia de pérdidas está acotado por 2 veces la complejidad de Rademacher. |
| [24:31](https://www.youtube.com/watch?v=tkJd2B98hII&t=1471s) | **Caso binario con pérdida 0-1 y reducción a hipótesis** | Se reescribe la pérdida 0-1 de forma lineal en y·h(x) y se muestra que la complejidad de la familia de pérdidas es 1/2 la de la clase de hipótesis. |
| [35:21](https://www.youtube.com/watch?v=tkJd2B98hII&t=2121s) | **Advertencia: la relación con hipótesis no siempre vale** | Se aclara que la lectura intuitiva de memorizar etiquetas aleatorias vale exactamente para 0-1, pero no necesariamente para otras pérdidas como la exponencial. |
| [37:28](https://www.youtube.com/watch?v=tkJd2B98hII&t=2248s) | **Próximas clases y preguntas sobre grados de libertad** | Se adelanta que en las próximas clases se instanciará la complejidad en modelos concretos y se responde cómo se relaciona con el número de parámetros. |
| [39:34](https://www.youtube.com/watch?v=tkJd2B98hII&t=2374s) | **Hipótesis versus familia de pérdidas, y la constante 1/2** | Se distingue el output real de los modelos de la pérdida acotada y se aclara que la constante 1/2 depende de cómo se codifican las etiquetas. |
| [42:14](https://www.youtube.com/watch?v=tkJd2B98hII&t=2534s) | **Simetrización: muestra fantasma y swap de sup** | Se introduce una muestra fantasma Z' y se usa el intercambio entre sup y esperanza para volver simétrica la expresión. |
| [52:39](https://www.youtube.com/watch?v=tkJd2B98hII&t=3159s) | **Dos sumas, cota con 2R_n y qué se ganó** | Se separan los términos, se llega a 2 veces la complejidad de Rademacher y se discute que se eliminó E[f] y se agregó aleatoriedad simple. |
| [59:08](https://www.youtube.com/watch?v=tkJd2B98hII&t=3548s) | **Aleatoriedad simple de los signos y dependencia de P** | Se explica que los signos de Rademacher tienen una distribución simple, pero la complejidad sigue dependiendo de la distribución P de los datos. |
| [1:06:20](https://www.youtube.com/watch?v=tkJd2B98hII&t=3980s) | **Ejemplo de punto masa y preguntas sobre independencia** | Con una distribución concentrada en un punto la complejidad es del orden de 1/√n para cualquier familia acotada, y se discute si la independencia de features simplifica la cota. |
| [1:09:44](https://www.youtube.com/watch?v=tkJd2B98hII&t=4184s) | **Rademacher complexity empírica y cota con alta probabilidad** | Se define la versión empírica condicionada a la muestra y se enuncia un teorema que la relaciona con la esperanza mediante un término de orden log(2/δ)/(2n). |
| [1:16:26](https://www.youtube.com/watch?v=tkJd2B98hII&t=4586s) | **Observaciones sobre el término logarítmico y la traslación** | Se argumenta que el término extra de la cota es despreciable y que la complejidad empírica es invariante por traslación de las funciones, pero no por escala. |
| [1:21:10](https://www.youtube.com/watch?v=tkJd2B98hII&t=4870s) | **Preguntas finales sobre la tasa 1/√n** | Se explica por qué la complejidad suele decaer como 1/√n para una función fija y se cierra la clase con preguntas de los alumnos. |
