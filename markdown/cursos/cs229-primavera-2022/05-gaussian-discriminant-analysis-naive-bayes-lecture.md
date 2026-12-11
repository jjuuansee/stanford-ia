# Gaussian discriminant analysis, Naive Bayes · Lecture 5

**CS229 — Machine Learning (Primavera 2022)** · Clase 5 de 19 · 1 h 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=RMy_1mO4HLk)

## Resumen

Primera clase de modelos generativos del curso: se compara p(y|x) con p(x,y) y se introduce Gaussian Discriminant Analysis (GDA) con la regla de Bayes. Después se desarrolla la máxima verosimilitud para estimar sus parámetros y se muestra que la frontera de decisión resultante es lineal. Naive Bayes queda para la clase siguiente.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Modelos generativos vs discriminativos, Gaussian Discriminant Analysis (GDA), Regla de Bayes para clasificación, Gaussiana multivariada: media y covarianza, Prior p(y) como distribución Bernoulli, Maximum likelihood estimation (MLE), Log-likelihood y gradiente igual a cero, Covarianza compartida entre clases, Indicator function en las fórmulas del MLE, Supuesto de datos i.i.d., Frontera de decisión lineal, Naive Bayes (anticipo)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RMy_1mO4HLk) | **Logística y formato de la clase** | El profesor presenta las próximas semanas del curso, anuncia que usará el pizarrón y pide comentarios sobre el formato. |
| [01:06](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=66s) | **Discriminativos vs generativos: p(y|x) y p(x,y)** | Se define la diferencia entre modelar la distribución condicional p(y\|x) y modelar la conjunta p(x,y) usando la regla de la cadena. |
| [07:05](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=425s) | **Clasificación con la regla de Bayes** | Se explica cómo obtener p(y\|x) a partir de p(x\|y) y p(y) con Bayes, y se responden preguntas sobre la validez de los modelos discriminativos. |
| [11:21](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=681s) | **Plan de GDA y Naive Bayes** | Se presentan los dos casos del marco generativo: GDA para x continuo y Naive Bayes para x discreto con el ejemplo de spam. |
| [11:52](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=712s) | **Supuesto gaussiano: x dado y** | Se asume que p(x\|y) es una Gaussiana d-dimensional, con media y covarianza que dependen de la clase. |
| [14:27](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=867s) | **Repaso de la Gaussiana multivariada** | Se revisan la esperanza, la matriz de covarianza, la forma de la densidad y cómo cambian las figuras según la covarianza. |
| [25:49](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=1549s) | **Ejemplo de cáncer y parámetros de GDA** | Con un ejemplo de tumores benignos y malignos se fijan los parámetros mu0, mu1 y Sigma, y se justifica por qué las medias son distintas. |
| [32:46](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=1966s) | **Máxima verosimilitud e independencia de datos** | Se define la likelihood de los parámetros, se factoriza usando que los ejemplos son independientes y se plantea el MLE. |
| [40:26](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=2426s) | **MLE generativo vs likelihood condicional discriminativa** | Se comparan la maximización de la conjunta p(x,y) en modelos generativos con la de la condicional p(y\|x) en modelos discriminativos. |
| [43:45](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=2625s) | **Suposiciones y tradeoffs entre ambos enfoques** | Se discute cuántas suposiciones imponer sobre los datos, el riesgo de modelar mal y el valor de la Gaussiana como supuesto razonable. |
| [46:56](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=2816s) | **Extensiones: y continua y múltiples Gaussianas** | Se responde qué pasa si y es continua, cómo elegir la cantidad de distribuciones y cómo tratar subpoblaciones dentro de una clase. |
| [50:36](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=3036s) | **Log-likelihood y cálculo analítico del MLE** | Se pasa a log-likelihood para convertir productos en sumas y estabilizar números, y se plantea igualar los gradientes a cero, como en el ejercicio del homework. |
| [57:09](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=3429s) | **Soluciones cerradas de phi, mu0 y mu1** | Se presentan las soluciones del MLE: phi es la fracción de positivos y cada media es el promedio de los ejemplos de su clase, con la notación de función indicadora. |
| [1:11:16](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=4276s) | **Covarianza MLE y caso de sigma compartida** | Se muestra la fórmula de Sigma como promedio de las covarianzas por clase y se aclara que, si cada clase tuviera su propia Sigma, no habría solución analítica cerrada. |
| [1:15:09](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=4509s) | **Predicción con argmax y regla del 0.5** | Se plantea predecir la clase más probable y se demuestra que, con dos clases, equivale a elegir y=1 cuando p(y=1\|x) supera 0.5. |
| [1:23:45](https://www.youtube.com/watch?v=RMy_1mO4HLk&t=5025s) | **Frontera de decisión lineal en GDA** | Se deriva que, al sustituir los parámetros, p(y=1\|x) queda en forma logística y la frontera de decisión es una función lineal de x. |
