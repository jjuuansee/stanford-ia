# Lecture 7 - GDA, Naive Bayes & Laplace Smoothing

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 7 de 23 · 1 h 53 min · [Ver en YouTube](https://www.youtube.com/watch?v=yieIOW9Kaw4)

## Resumen

La clase continúa el curso de Machine Learning con los modelos generativos: se compara p(x,y) con los modelos discriminativos vistos antes, y se explica Gaussian Discriminant Analysis (GDA) para features continuas. Después se desarrolla Naive Bayes para features discretas, con ejemplos de clasificación de spam, Bernoulli y multinomial event models, y Laplace smoothing.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Modelo discriminativo p(y|x), Modelo generativo p(x,y), Class prior p(y), Regla de Bayes y posterior, Gaussian Discriminant Analysis (GDA), Máxima verosimilitud (MLE), Independencia condicional, Naive Bayes, Bernoulli event model, Multinomial event model, Laplace smoothing, Frontera lineal de GDA y regresión logística

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yieIOW9Kaw4) | **Repaso de modelos discriminativos y plan de clase** | Se recuerdan linear regression, logistic regression y GLMs como modelos discriminativos que estiman p(y\|x), y se anuncia que hoy se verán GDA y Naive Bayes. |
| [00:34](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=34s) | **Modelado generativo: p(x,y) y class prior** | Se introduce modelar la distribución conjunta p(x,y), factorizada como p(x\|y)p(y), y se explica qué significa el class prior p(y). |
| [05:33](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=333s) | **Regla de Bayes y predicción por argmax** | Se usa Bayes para obtener el posterior p(y\|x) y se muestra que, para predecir la clase, alcanza con maximizar p(x\|y)p(y) sin calcular p(x). |
| [12:21](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=741s) | **Tipos de features: GDA continuo y Naive Bayes discreto** | Se aclara que GDA se usa con x continuo y Naive Bayes con x discreto, ambos limitados a clasificación con y discreta y se ejemplifica con clasificación de texto. |
| [14:31](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=871s) | **El modelo como data generating process en GDA** | Se describe el proceso generativo de GDA: primero se muestrea y de un Bernoulli y luego x de una normal con media según la clase y covarianza compartida. |
| [24:32](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=1472s) | **Log-likelihood y máxima verosimilitud en GDA** | Se escribe la log-likelihood conjunta sobre los datos IID, se factoriza en p(x\|y)p(y) y se maximiza respecto de los parámetros igualando los gradientes a cero. |
| [35:06](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=2106s) | **Estimadores MLE de GDA e interpretación de indicadoras** | Se presentan las soluciones cerradas para phi, mu0, mu1 y sigma, interpretando los indicadores como conteos por clase y la resta de la media correspondiente a cada label. |
| [43:22](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=2602s) | **El posterior de GDA tiene forma de regresión logística** | Se muestra que con covarianza compartida p(y=1\|x) toma la forma sigmoide de la regresión logística, por lo que cualquier GDA se puede escribir como logistic regression. |
| [52:03](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=3123s) | **Frontera de decisión: covarianzas iguales o distintas** | Se explica que con covarianza compartida la frontera es una recta, y que con covarianzas distintas aparece una frontera cuadrática, equivalente a features polinómicas. |
| [55:22](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=3322s) | **GDA vs regresión logística: supuestos y eficiencia** | Se compara que GDA es más eficiente en muestras si sus supuestos gaussianos se cumplen, mientras que la regresión logística es más robusta y suele ser la primera opción en la práctica. |
| [59:18](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=3558s) | **Motivación de Naive Bayes e independencia condicional** | Se motiva Naive Bayes con datos como emails representados por palabras y se repasa la diferencia entre independencia e independencia condicional dado y. |
| [1:03:30](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=3810s) | **Bernoulli event model: representación multi-hot** | Se convierte cada mensaje en un vector binario de tamaño igual al vocabulario, indicando si cada palabra aparece o no, y se define el modelo con parámetros phi_y y phi_j\|y. |
| [1:12:24](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=4344s) | **Factorización y MLE del Naive Bayes** | Se usa la independencia condicional para factorizar p(x\|y) como producto de Bernoullis y se obtienen los estimadores MLE contando mensajes por clase donde aparece cada palabra. |
| [1:21:48](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=4908s) | **Predicción con Bayes y problema de palabras no vistas** | Se aplica Bayes para clasificar un nuevo email comparando los numeradores, y se detecta que una palabra nunca vista produce 0/0 y anula toda la probabilidad. |
| [1:25:45](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=5145s) | **Laplace smoothing: corrección de conteos en cero** | Se explica Laplace smoothing con el ejemplo del sol y de las monedas, sumando 1 al conteo de cada clase y el tamaño de la clase al denominador para evitar probabilidades 0 o 1. |
| [1:35:07](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=5707s) | **Multinomial event model: conteo de palabras por posición** | Se presenta la variante multinomial donde cada palabra de cada mensaje se modela como categórica sobre el vocabulario, con parámetros phi_k\|y normalizados por el total de palabras de la clase. |
| [1:41:40](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=6100s) | **Comparación práctica de Bernoulli y multinomial** | Se muestra con un ejemplo cómo el Bernoulli cuenta en cuántos mensajes aparece cada palabra mientras el multinomial cuenta ocurrencias totales, y cómo cambia el Laplace smoothing en cada caso. |
| [1:49:17](https://www.youtube.com/watch?v=yieIOW9Kaw4&t=6557s) | **Preguntas finales sobre conteos y cierre** | Se responden dudas sobre palabras repetidas muchas veces en un solo mensaje y sobre la suma de +V en el denominador, y se cierra la clase con la invitación a consultar después. |
