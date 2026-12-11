# Factor Analysis/PCA · Lecture 14

**CS229 — Machine Learning (Primavera 2022)** · Clase 14 de 19 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=o2KzJdbOwMc)

## Resumen

La clase presenta factor analysis como un modelo generativo con variable latente para casos con muchas más dimensiones que datos, y muestra cómo las Gaussianas con covarianza de rango deficiente se vuelven estimables al imponer estructura. Después introduce PCA como alternativa no probabilística, que busca subespacios de baja dimensión que capturan la mayor varianza de los datos.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Factor analysis, Caso n << d (más dimensiones que datos), Variable latente de baja dimensión, Covarianza isotrópica (σ²I), Covarianza diagonal, MLE de la Gaussiana, Marginalización y condicionamiento de Gaussianas, EM aplicado a factor analysis, PCA, Centrado y escalado de datos, Proyección ortogonal y residual, Maximización de la varianza proyectada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o2KzJdbOwMc) | **Introducción y mapa del curso** | Se ubica factor analysis y PCA dentro del recorrido de EM y se adelantan los temas siguientes como ICA y weak supervision. |
| [01:40](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=100s) | **Caso n << d y la idea de variable latente** | Se explica por qué hay más dimensiones que datos, con el ejemplo de sensores en el campus, y por qué esto vuelve insostenible el ajuste directo. |
| [06:52](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=412s) | **Por qué la covarianza completa es problemática** | Al ajustar una Gaussiana, la covarianza muestral queda de rango menor que d, así que la inversa y el determinante no están bien definidos. |
| [12:19](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=739s) | **Recordatorio de MLE para Gaussianas** | Se repasa la maximización de la verosimilitud Gaussiana, la equivalencia con minimizar la log-verosimilitud y el estimador de la media cuando la covarianza es invertible. |
| [17:10](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=1030s) | **Covarianza isotrópica σ²I y su MLE** | Se restringe la covarianza a un único parámetro escalar y se deriva el estimador de σ² como promedio de las varianzas en todas las dimensiones. |
| [25:17](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=1517s) | **Covarianza diagonal y transición al modelo factor** | Se estima una varianza por dimensión, que se reduce a d problemas unidimensionales, y se explica cómo reducir parámetros permite estimar con menos datos. |
| [32:14](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=1934s) | **Modelo factor: definición generativa** | Se define x = μ + Λz + ε, con z latente de dimensión s chica, Λ como mapa lineal aprendido y ε como ruido gaussiano en dimensión d. |
| [36:55](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=2215s) | **Ejemplo de muestreo con d=2** | Se muestra paso a paso cómo se generan los datos: muestreo de z en 1D, proyección con Λ, desplazamiento por μ y agregado de ruido, con la analogía de sensores de temperatura. |
| [44:20](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=2660s) | **Supuestos: linealidad, dimensión latente chica y λ compartida** | Se discuten las limitaciones del mapa lineal, cómo interpretar s como dimensión latente y por qué Λ y μ son comunes a todos los datos mientras cada z y ε son propios de cada muestra. |
| [49:06](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=2946s) | **Marginalización y condicionamiento de Gaussianas** | Se presentan las dos propiedades de las Gaussianas en forma de bloques, que son cerradas bajo marginalización y condicionamiento, y que permiten resolver el modelo factor en forma cerrada. |
| [55:54](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=3354s) | **Covarianza marginal del modelo factor** | Se calculan los bloques de la covarianza conjunta de (z, x) usando E[zzᵀ]=I, la independencia entre z y ε, y la forma ΛΛᵀ+Φ para la covarianza de x. |
| [59:39](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=3579s) | **E-step de factor analysis** | El posterior de z dado x se obtiene por condicionamiento Gaussiano, y el M-step se reduce a estimar parámetros de una Gaussiana con z estimada. |
| [1:03:26](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=3806s) | **Contexto histórico y transición a PCA** | Se contrastan las escuelas bayesiana y frecuentista de ML y se presenta PCA como la versión no probabilística que se compara con factor analysis. |
| [1:05:29](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=3929s) | **Ejemplo de autos: dirección principal de variación** | Con datos de rendimiento de autos en ciudad y ruta se introduce la idea de una dirección principal y la reducción de dimensionalidad como objetivo. |
| [1:14:29](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=4469s) | **Preprocesamiento: centrado y escalado** | Se centran los datos restando la media y se escala cada variable por su varianza muestral para que las unidades no afecten el resultado. |
| [1:15:35](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=4535s) | **PCA como problema de optimización** | Se define el subespacio generado por direcciones ortonormales, se calcula la proyección de un punto como αᵢ = uᵢ·x y se expresa el error como residual. |
| [1:20:08](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=4808s) | **Residual y preguntas sobre la proyección** | Se explica que minimizar el residual de la proyección es equivalente a maximizar la parte proyectada, y se responden preguntas sobre normalización y la forma de la proyección. |
| [1:24:50](https://www.youtube.com/watch?v=o2KzJdbOwMc&t=5090s) | **Maximizar varianza y cierre de la clase** | Se plantea encontrar la dirección que maximiza la varianza proyectada, se anticipa que la solución es un problema de autovalores, y se cierra con los temas de la próxima clase, ICA y weak supervision. |
