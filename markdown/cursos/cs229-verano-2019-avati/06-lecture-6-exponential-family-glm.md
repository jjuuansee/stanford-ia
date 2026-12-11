# Lecture 6 - Exponential Family & GLM

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 6 de 23 · 1 h 54 min · [Ver en YouTube](https://www.youtube.com/watch?v=sj0iPn03i7Q)

## Resumen

La clase repasa la regresión lineal y la logística desde la perspectiva probabilística y presenta la familia exponencial: su forma general, sus componentes y propiedades. Luego usa esa familia para construir los modelos lineales generalizados (GLM), mostrando que la regresión lineal, la logística y softmax son casos particulares. Cierra con la regla de actualización común a todos los GLM y con la extensión a clasificación multiclase.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Familia exponencial, Base measure b(y), Estadístico suficiente T(y), Log partition function A(η), Parámetro natural η, Exponential tilting, Modelo lineal generalizado (GLM), Función de respuesta canónica, Regresión lineal como GLM gaussiano, Regresión logística como GLM Bernoulli, Regla de actualización común de los GLM, Softmax regression

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sj0iPn03i7Q) | **Recap de regresión lineal y logística** | Se repasan los supuestos probabilísticos de la regresión lineal (gaussiana) y la logística (Bernoulli) y las similitudes con theta transpose x. |
| [04:23](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=263s) | **Definición de la familia exponencial** | Se presenta la forma p(y\|η) = b(y) exp(η^T T(y) − A(η)) y el rol de cada componente: base measure, estadístico suficiente y log partition function. |
| [08:47](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=527s) | **Exponential tilting y normalización** | Se explica cómo construir una distribución de la familia exponencial a partir de una base measure multiplicándola por exp(ηy) y normalizando, con preguntas sobre la normalización. |
| [22:26](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=1346s) | **Bernoulli como familia exponencial** | Se reescribe la Bernoulli con manipulación algebraica, se identifican η = log(φ/(1−φ)), T(y)=y, A(η)=log(1+e^η) y b(y)=1, y aparece la función logística. |
| [29:38](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=1778s) | **Gaussiana como familia exponencial** | Con varianza fija igual a 1 se expande el cuadrado para obtener η = μ, A(η) = η²/2 y b(y) = e^(−y²/2)/√(2π). |
| [35:13](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=2113s) | **Propiedades: concavidad, media y varianza** | Se enuncia que la log-verosimilitud es cóncava en η, que la derivada de A(η) da la esperanza y su segunda derivada la varianza, y se conecta con la función generadora de momentos. |
| [42:51](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=2571s) | **Los tres supuestos de un GLM** | Se define el GLM con y\|x en familia exponencial, la predicción como E[y\|x] y η = θ^T x, junto con el flujo de datos x → θ^T x → η → y. |
| [50:32](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=3032s) | **Regresión lineal como GLM gaussiano** | Se muestra que al elegir la familia gaussiana, la hipótesis resultante es θ^T x y el método de máxima verosimilitud lleva a mínimos cuadrados. |
| [54:57](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=3297s) | **Regresión logística como GLM Bernoulli** | Eligiendo la familia Bernoulli aparece la hipótesis g(θ^T x) con g la sigmoide, y se discute que las funciones convexas o cóncavas se refieren a la loss y no al scatter plot de los datos. |
| [1:00:50](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=3650s) | **Visualización del modelo generativo lineal** | Se dibuja el proceso de generación de datos de la regresión lineal: una recta θ^T x, una gaussiana centrada en cada punto y el ruido que el aprendizaje debe separar. |
| [1:08:51](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=4131s) | **Elección de la distribución: validación vs. supuestos** | Se discute cómo elegir la familia exponencial en la práctica, probando alternativas sobre el conjunto de validación, y la diferencia entre el enfoque de machine learning y el de estadística clásica. |
| [1:12:32](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=4352s) | **Visualización de la regresión logística** | Se ilustra cómo φ = g(η) define la probabilidad de cada clase, cómo se muestrean las etiquetas a partir de ella y cómo se trabaja hacia atrás para estimar θ. |
| [1:19:23](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=4763s) | **Parámetros: θ, η, media y funciones de respuesta** | Se distinguen los parámetros del modelo θ, los naturales η y los de media, y se definen la función de respuesta canónica g y su inversa, el link canónico. |
| [1:25:37](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=5137s) | **Tipos de y y distribuciones asociadas** | Se relaciona el tipo de variable de salida (real, binaria, conteos, multiclase, positiva o distribuciones) con la familia exponencial adecuada, como Poisson, gamma, Dirichlet o beta. |
| [1:33:13](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=5593s) | **Receta general del GLM y regla de actualización** | Se resume la receta: elegir la distribución, escribirla en forma exponencial, obtener g y la regla de actualización θ ← θ + α(y − h(x))x, que es la misma para todos los GLM. |
| [1:37:30](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=5850s) | **Predicción y ajuste del umbral de decisión** | La predicción es h(x*) = g(θ^T x*), que puede requerir umbralizar o redondear según el tipo de salida, y el umbral se ajusta en el conjunto de validación. |
| [1:40:07](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=6007s) | **Softmax regression: un vector theta por clase** | Se pasa de la clasificación binaria a la multiclase usando un vector θ_k por clase y asignando la clase con mayor producto punto θ_k^T x. |
| [1:44:29](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=6269s) | **De scores a probabilidades con softmax** | Se explica cómo convertir scores reales en una distribución de probabilidad aplicando exponencial y normalización, con las propiedades de no negatividad y suma igual a 1. |
| [1:52:11](https://www.youtube.com/watch?v=sj0iPn03i7Q&t=6731s) | **Softmax como máximo suave y cierre** | Se justifica el nombre softmax como una versión diferenciable del máximo y se cierra el tema con la visión general de familia exponencial más η = θ^T x. |
