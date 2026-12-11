# Lecture 2 - Background

**CS236 — Deep Generative Models (2023)** · Clase 2 de 18 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=rNEujZmD2Tg)

## Resumen

La clase introduce el problema de aprender un modelo generativo que aproxime una distribución de datos desconocida, y por qué la maldición de la dimensionalidad vuelve inviable representarla directamente. Repasa factorizaciones con regla de la cadena, supuestos de independencia, redes bayesianas, Naive Bayes y regresión logística, y termina con cómo las redes neuronales permiten construir modelos generativos profundos como el VAE.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Distribución de datos p_data, Maldición de la dimensionalidad, Familia de modelos y función de pérdida, Regla de la cadena, Independencia condicional, Supuesto de Markov, Redes bayesianas (DAG), Naive Bayes, Modelo generativo vs discriminativo, Regresión logística y sigmoide, Densidad gaussiana, Variational autoencoder (VAE)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rNEujZmD2Tg) | **Plan y maldición de la dimensionalidad** | Presenta el plan de la clase y el problema de representar distribuciones de probabilidad sobre espacios de alta dimensión. |
| [02:11](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=131s) | **Marco general de un modelo generativo** | Explica datos, p_data, familia de modelos y función de pérdida, y para qué sirve tener una densidad: muestreo, density estimation, anomalías y aprendizaje no supervisado. |
| [09:59](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=599s) | **Distribuciones básicas y explosión combinatoria** | Muestra cómo Bernoulli y categórica sirven para pocas variables, pero el número de parámetros crece exponencialmente al modelar píxeles RGB o imágenes binarias. |
| [18:55](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=1135s) | **Independencia total y regla de la cadena** | Muestra que asumir independencia reduce drásticamente los parámetros pero es un supuesto demasiado fuerte, y presenta la regla de la cadena como factorización general sin supuestos. |
| [22:39](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=1359s) | **Factorización autorregresiva y supuesto de Markov** | Calcula cuántos parámetros necesita cada factorización por regla de la cadena y cómo el supuesto de Markov lo reduce a un crecimiento lineal en n. |
| [29:37](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=1777s) | **Redes bayesianas y factorización por DAG** | Define redes bayesianas como grafos acíclicos dirigidos y usa el ejemplo del examen, la inteligencia y la nota para mostrar cómo las dependencias locales simplifican el joint. |
| [39:41](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=2381s) | **Naive Bayes para clasificar spam** | Modela emails con palabras independientes dada la clase y aplica Bayes para estimar p(y\|x) y clasificar nuevos mensajes. |
| [46:31](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=2791s) | **Generativo vs discriminativo: qué modela cada uno** | Compara la factorización p(x,y) con p(y\|x) y explica por qué el modelo discriminativo no modela las entradas, mientras que el generativo sí. |
| [50:45](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=3045s) | **Regresión logística y la función sigmoide** | Introduce la regresión logística como modelo de p(y\|x) con combinación lineal de features y sigmoide para obtener probabilidades válidas. |
| [56:35](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=3395s) | **Preguntas sobre independencia y producto de marginales** | Responde preguntas de la clase aclarando que la regresión logística no implica una factorización conjunta del tipo producto de marginales. |
| [59:15](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=3555s) | **Frontera lineal, Naive Bayes vs logística e imputación** | Discute la frontera de decisión lineal, el doble conteo de evidencia de Naive Bayes y por qué el discriminativo no puede imputar valores faltantes. |
| [1:04:45](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=3885s) | **De regresión logística a redes profundas** | Muestra que agregar capas ocultas da más flexibilidad, y que las redes neuronales pueden reemplazar los condicionales de la regla de la cadena con pesos compartidos. |
| [1:13:16](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=4396s) | **Variables continuas: densidades y Gaussianas** | Pasa de pmf a pdf, presenta la Gaussiana y la mezcla de dos Gaussianas como redes bayesianas simples con una variable latente. |
| [1:18:02](https://www.youtube.com/watch?v=rNEujZmD2Tg&t=4682s) | **VAE como red bayesiana y cierre** | Presenta el VAE con z gaussiana y x condicionada por redes neuronales, y anuncia que la próxima clase trata modelos autorregresivos. |
