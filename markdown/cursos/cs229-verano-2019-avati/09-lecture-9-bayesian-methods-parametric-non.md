# Lecture 9 - Bayesian Methods - Parametric &  Non

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 9 de 23 · 1 h 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=IgUi7BDe1DQ)

## Resumen

La clase compara los enfoques frecuentistas y bayesianos, mostrando cómo la regla de Bayes permite calcular una distribución posterior y hacer predicciones con incertidumbre. Luego aplica la idea a la regresión lineal bayesiana y a los procesos gaussianos, un método no paramétrico basado en kernels.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Inferencia bayesiana, Prior y posterior, Posterior predictiva, Regresión lineal bayesiana, Procesos gaussianos, Kernel y teorema de Mercer, Condicionamiento gaussiano, Métodos paramétricos vs no paramétricos, Incertidumbre en predicciones, Estimación por máxima verosimilitud

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IgUi7BDe1DQ) | **Introducción: enfoques paramétrico y no paramétrico** | Se presenta el plan de la clase: métodos bayesianos con regresión lineal bayesiana como ejemplo paramétrico y procesos gaussianos como ejemplo no paramétrico. |
| [00:36](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=36s) | **Repaso de kernels, Mercer y SVM** | Se recuerda qué es un kernel, sus propiedades de simetría y semidefinición positiva, y por qué los métodos con kernel escalan según la cantidad de ejemplos. |
| [06:35](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=395s) | **Frecuentistas vs bayesianos: parámetro fijo o aleatorio** | Se contrasta tratar θ como constante desconocida con tratarlo como variable aleatoria con distribución a priori, y cómo cambia el estimador. |
| [09:21](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=561s) | **Prior, verosimilitud y regla de Bayes** | Se deriva la posterior p(θ\|x) = p(x\|θ)p(θ)/p(x), explicando cómo se obtiene p(x) por marginalización. |
| [13:09](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=789s) | **Receta bayesiana y posterior predictiva en supervisado** | Se aplica el procedimiento a aprendizaje supervisado: prior sobre θ, posterior con datos (x, y) y predicción integrando sobre θ. |
| [22:59](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=1379s) | **Predicción como promedio ponderado y subjetividad del prior** | Se interpreta la predicción como promedio ponderado de modelos según la posterior, y se discuten las críticas por la subjetividad de la elección del prior. |
| [26:14](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=1574s) | **Limitaciones de los modelos paramétricos** | La forma funcional fija limita la flexibilidad aunque haya muchos datos, lo que motiva los métodos no paramétricos que consideran un espacio amplio de funciones. |
| [30:49](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=1849s) | **Regresión lineal bayesiana: modelo y prior gaussiano** | Se plantea y_i = θᵀx_i + ε_i con ruido gaussiano y prior normal sobre θ, comparándolo con la regresión lineal estándar. |
| [34:43](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=2083s) | **Posterior de θ y relación con ecuaciones normales** | Se obtiene la posterior gaussiana de θ y se muestra que se parece a las ecuaciones normales con un término diagonal que agrega regularización. |
| [41:16](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=2476s) | **Posterior predictiva e incertidumbre en las predicciones** | Se explica que la posterior predictiva da una distribución y no un punto, y que la varianza crece lejos de los datos de entrenamiento. |
| [47:01](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=2821s) | **Intervalos de confianza frecuentistas vs intervalos bayesianos** | Se diferencia la interpretación de un intervalo de confianza frecuentista de la de un intervalo de probabilidad sobre el parámetro verdadero. |
| [50:11](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=3011s) | **Predictiva posterior en regresión bayesiana con gaussianas** | Se usa que una combinación lineal de una gaussiana es gaussiana para obtener la media y varianza de la predicción de y*. |
| [57:10](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=3430s) | **Analogía entre gaussianas multivariadas y procesos gaussianos** | Se traslada la intuición de vectores a funciones: el proceso gaussiano es una distribución sobre funciones definida por media y kernel. |
| [1:04:12](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=3852s) | **Propiedades de la gaussiana: marginalización y condicionamiento** | Se revisan marginalización, condicionamiento y suma de gaussianas, con el caso escalar para interpretar la correlación. |
| [1:14:54](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=4494s) | **Definición de procesos gaussianos con media y kernel** | Se define f ~ GP(m, k) y se establece la correspondencia uno a uno entre kernels y matrices de covarianza positivas. |
| [1:17:43](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=4663s) | **Marginalización a puntos de entrenamiento y test** | Se reduce el proceso infinito a un vector gaussiano finito con las matrices de kernel de los puntos de train y test. |
| [1:27:50](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=5270s) | **Ruido gaussiano y distribución conjunta de y y y*** | Se suma el ruido gaussiano σ²I a la matriz de kernel para obtener la distribución conjunta de las observaciones y las predicciones. |
| [1:33:18](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=5598s) | **Posterior predictiva de GP y el kernel como decisión clave** | Se obtienen la media y la covarianza posteriores, y se destaca que elegir el kernel es la única decisión de diseño, con necesidad de guardar el conjunto de entrenamiento. |
| [1:35:30](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=5730s) | **Límites de las propiedades gaussianas y otros procesos** | Se discute por qué las propiedades cerradas solo valen para gaussianas, con ruido no gaussiano o familias exponenciales, y se menciona el proceso de Wiener. |
| [1:42:36](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=6156s) | **Visualización de GP con distintos kernels en distill.pub** | Se muestran priors y posteriors con kernels RBF, periódico y lineal, y cómo la varianza baja cerca de los datos. |
| [1:45:45](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=6345s) | **Overfitting y trade-off de modelos no paramétricos** | Se debate si la flexibilidad del GP es overfitting, señalando que el concepto es impreciso y que con datos suficientes el método funciona bien. |
| [1:47:20](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=6440s) | **Composición de kernels y su efecto en el prior** | Se explica que pueden combinarse kernels existentes con reglas que preserven la validez, y cómo cambia el prior y el posterior. |
| [1:49:27](https://www.youtube.com/watch?v=IgUi7BDe1DQ&t=6567s) | **Cuándo usar GP: validación cruzada y aprendizaje de kernels** | Se responde que la elección del método y del kernel se decide por desempeño en validación cruzada, y se menciona que existen técnicas para aprender kernels. |
