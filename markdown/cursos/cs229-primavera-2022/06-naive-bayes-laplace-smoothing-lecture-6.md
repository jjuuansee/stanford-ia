# Naive Bayes, Laplace Smoothing · Lecture 6

**CS229 — Machine Learning (Primavera 2022)** · Clase 6 de 19 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=ADj95edZc0w)

## Resumen

Stanford CS229 (2022, clase 6) repasa Gaussian Discriminant Analysis y compara los modelos generativos con la regresión logística. Después aplica el mismo esquema generativo a la clasificación de spam con Naive Bayes y explica el problema de las probabilidades cero resuelto con Laplace smoothing.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Gaussian Discriminant Analysis, Máxima verosimilitud (MLE), Frontera de decisión lineal, Modelo generativo vs discriminativo, Regresión logística, Naive Bayes, Independencia condicional, Bag of words (vector binario), Estimador por conteo, Problema de probabilidad cero, Laplace smoothing, Prior y tamaño de datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ADj95edZc0w) | **Repaso de GDA: MLE y frontera de decisión** | Se recuerda cómo se modela p(x\|y) con Gaussianas, cómo se estiman los parámetros por MLE y cómo la frontera de decisión resulta lineal cuando las covarianzas son iguales, con preguntas sobre múltiples clases y fronteras cuadráticas. |
| [09:08](https://www.youtube.com/watch?v=ADj95edZc0w&t=548s) | **GDA frente a regresión logística** | Se compara el modelo generativo con la regresión logística discriminativa: GDA asume más cosas sobre la distribución de x, lo que ayuda si los supuestos son correctos y perjudica si no lo son. |
| [17:48](https://www.youtube.com/watch?v=ADj95edZc0w&t=1068s) | **Poisson y cuándo conviene modelar x** | Un ejemplo con distribución Poisson muestra que una forma lineal puede aparecer con otros supuestos, y se discute que, con muchos datos, los métodos modernos evitan modelar x, mientras que con datos escasos o sin etiquetas sí hace falta. |
| [27:48](https://www.youtube.com/watch?v=ADj95edZc0w&t=1668s) | **Clasificación de spam y representación de texto** | Se plantea el filtro de spam como problema de clasificación y se codifica cada email como un vector binario de dimensión igual al tamaño del vocabulario, sin importar el orden ni la frecuencia de las palabras. |
| [34:56](https://www.youtube.com/watch?v=ADj95edZc0w&t=2096s) | **Naive Bayes: supuesto de independencia condicional** | Se introduce el supuesto de Naive Bayes de que las x_j son independientes dado y, se aclara qué significa y por qué es poco realista pero útil en la práctica, y se parametriza cada distribución Bernoulli. |
| [41:21](https://www.youtube.com/watch?v=ADj95edZc0w&t=2481s) | **Verosimilitud y log-likelihood de Naive Bayes** | Se escribe la verosimilitud del dataset como producto sobre ejemplos y sobre coordenadas, y luego el log-likelihood que hay que maximizar con los parámetros phi_y, phi_j\|y=1 y phi_j\|y=0. |
| [52:28](https://www.youtube.com/watch?v=ADj95edZc0w&t=3148s) | **Solución MLE de Naive Bayes por conteo** | Se resuelve el gradiente igualado a cero y se obtienen fórmulas que son básicamente conteos: la fracción de ejemplos positivos y la proporción de emails positivos (o negativos) donde aparece cada palabra. |
| [58:10](https://www.youtube.com/watch?v=ADj95edZc0w&t=3490s) | **Predicción con Bayes y el problema del 0/0** | Se usa la regla de Bayes para predecir y se muestra que una palabra nueva en el test (como aardvark) hace que la probabilidad estimada de x sea cero, generando una división 0/0. |
| [1:05:17](https://www.youtube.com/watch?v=ADj95edZc0w&t=3917s) | **Laplace smoothing con el ejemplo de la moneda** | Con una moneda sesgada se muestra que el estimador MLE da cero tras tres caras cruzadas, y se propone sumar 1 al numerador y 2 al denominador como un prior que suaviza la estimación, con poco efecto cuando hay muchos datos. |
| [1:16:11](https://www.youtube.com/watch?v=ADj95edZc0w&t=4571s) | **Laplace smoothing aplicado a spam y a phi_y** | Se aplica el suavizado a los parámetros de palabras del filtro de spam para que ninguno sea exactamente cero, y se discute si también conviene suavizar phi_y, concluyendo que importa menos cuando hay ejemplos de ambas clases. |
| [1:21:42](https://www.youtube.com/watch?v=ADj95edZc0w&t=4902s) | **Laplace con k clases y cierre de la clase** | Se generaliza el suavizado a una variable con k categorías (sumar 1 al numerador y k al denominador) y se cierra la clase anunciando que la próxima trata kernel methods y deep learning. |
