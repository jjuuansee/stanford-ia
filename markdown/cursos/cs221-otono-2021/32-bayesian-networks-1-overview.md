# Bayesian Networks 1 - Overview

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 32 de 60 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=fA7zP6EcVdw)

## Resumen

Introducción a las Bayesian networks como modelos generativos que definen una distribución conjunta mediante distribuciones condicionales locales, a diferencia de las Markov networks, que usan preferencias. Se muestran aplicaciones como topic modeling, visión como inversa de gráficos, códigos de corrección de errores y matching de ADN, y se discuten sus ventajas frente al aprendizaje supervisado y sus límites. Cierra con el plan de los próximos módulos: inferencia, HMMs, filtrado de partículas y aprendizaje.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Bayesian networks, Modelos generativos, Factor graph, Distribuciones condicionales locales, Markov networks, Latent Dirichlet Allocation (LDA), Visión como inversa de gráficos, Códigos de paridad de baja densidad, Inferencia bayesiana, Herencia mendeliana, Razonamiento causal e intervenciones, Datos faltantes heterogéneos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fA7zP6EcVdw) | **Introducción a Bayesian networks y repaso previo** | Se recuerdan los CSP y las Markov networks como modelos basados en variables, y se presenta Bayesian networks como una forma de definir distribuciones con un factor graph cuyos factores tienen significado especial. |
| [00:37](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=37s) | **Origen de Bayesian networks y comparación con Markov networks** | Se explica que Judea Pearl las desarrolló en los 80 y que, mientras las Markov networks codifican preferencias, las Bayesian networks modelan un proceso generativo con condicionales locales. |
| [02:11](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=131s) | **Aplicaciones: topic modeling y visión como inversa de gráficos** | Se describe LDA para descubrir temas ocultos en documentos y la idea de recuperar descripciones semánticas de imágenes invirtiendo un motor gráfico, aunque con escalado limitado. |
| [03:17](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=197s) | **Comunicaciones y corrección de errores con inferencia** | Se muestra cómo una Bayesian network modela la relación entre bits originales y bits con ruido para que el receptor recupere la información mediante inferencia bayesiana. |
| [04:21](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=261s) | **Matching de ADN: forense y víctimas de desastres** | Se explica cómo, usando el árbol familiar y la herencia mendeliana, se puede identificar a una persona a partir de familiares, con sus implicancias éticas de privacidad y su uso en desastres aéreos. |
| [05:59](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=359s) | **Ventajas frente al aprendizaje supervisado tradicional** | Se destaca que las Bayesian networks manejan datos faltantes heterogéneos, incorporan conocimiento previo, aprenden con pocas muestras, son interpretables y permiten introspección de variables intermedias. |
| [08:07](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=487s) | **Modelos causales y límites de las Bayesian networks** | Se introducen las preguntas de intervención y contrafactuales, que quedan fuera del curso, y se reconoce que en visión, habla y lenguaje el deep learning las ha reemplazado por tener mucho más datos. |
| [09:08](https://www.youtube.com/watch?v=fA7zP6EcVdw&t=548s) | **Plan de los próximos módulos sobre Bayesian networks** | Se anticipa el recorrido: formalización, probabilistic programming, inferencia exacta con forward-backward en HMMs, particle filtering, aprendizaje con Laplace smoothing y el algoritmo EM. |
