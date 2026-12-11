# Bayesian Networks 8 - Smoothing

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 39 de 60 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=M7rWvN_0xbw)

## Resumen

El video explica cómo estimar los parámetros de una red bayesiana con máxima verosimilitud y por qué esto puede dar probabilidades cero que sobreajustan el modelo. Presenta el Laplace smoothing, que suma un valor lambda a cada conteo, y muestra cómo el efecto del suavizado se diluye a medida que aparecen más datos.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Redes bayesianas, Estimación por máxima verosimilitud (MLE), Conteo y normalización, Overfitting, Laplace smoothing, Lambda (valor de suavizado), Pseudo-cuentas, Probabilidad condicional, Distribución uniforme, Datos de entrenamiento

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=M7rWvN_0xbw) | **Repaso de MLE en redes bayesianas** | Se recuerda el ejemplo de dos variables (género y rating) y cómo estimar sus parámetros contando y normalizando los datos. |
| [00:38](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=38s) | **Probabilidad cero por falta de datos** | Se muestra que P(rating=2 \| comedia) queda en 0 solo porque no apareció en los datos, lo que es un caso de overfitting. |
| [01:43](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=103s) | **Idea del Laplace smoothing con ejemplo numérico** | Se introduce sumar un lambda a cada conteo inicial y se recalculan las distribuciones locales con los datos de entrenamiento. |
| [03:22](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=202s) | **Resultado del suavizado sobre la probabilidad cero** | La probabilidad de rating 2 dada comedia pasa de 0 a 1/7, de modo que incluso los eventos no vistos reciben probabilidad positiva. |
| [03:55](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=235s) | **Algoritmo general de MLE con suavizado** | Para cada distribución local se agrega lambda a cada conteo, luego se cuentan los datos, se recuenta y se normaliza. |
| [04:27](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=267s) | **Lambda como pseudo-cuentas** | Se interpreta el suavizado como si se hubieran observado lambda ejemplos ficticios antes de tener datos reales. |
| [04:58](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=298s) | **Cómo influye la magnitud de lambda** | Un lambda mayor acerca las estimaciones a la distribución uniforme, comparando los casos con lambda 1/2 y lambda 1. |
| [05:29](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=329s) | **Los datos terminan imponiéndose al suavizado** | Con muchos ejemplos de drama, la estimación se acerca a 0.999 aunque se use suavizado, porque la evidencia supera al lambda. |
| [06:33](https://www.youtube.com/watch?v=M7rWvN_0xbw&t=393s) | **Resumen final del suavizado** | Se recapitula que el suavizado aleja las probabilidades de cero hacia la uniforme y que su efecto desaparece con más datos. |
