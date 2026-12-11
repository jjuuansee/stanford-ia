# Statistical Learning: 8.6 Bayesian Additive Regression Trees

**STATS-PY — Statistical Learning with Python** · Clase 64 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=xWhPwHZF4c0)

## Resumen

Un video de la serie STATS-PY sobre Bayesian Additive Regression Trees (BART), un método de ensamble basado en árboles de decisión que, a diferencia de bagging, random forest y boosting, modifica árboles existentes mediante perturbaciones aleatorias en lugar de ajustar árboles nuevos. Se explica su base bayesiana (prior, posterior y MCMC), su comparación con boosting en el dataset Heart y por qué suele funcionar bien sin mucho tuning.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** BART (Bayesian Additive Regression Trees), Ensamble de árboles de decisión, Bagging y random forest, Boosting sobre residuos, Perturbaciones de árboles, Residuo parcial, Burn-in, Prior y posterior bayesianos, MCMC, Intervalos de incertidumbre por percentiles, Overfitting y tasa de aprendizaje lenta, Dataset Heart

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xWhPwHZF4c0) | **Introducción a BART y su relación con otros ensambles** | Se presenta BART como método de ensamble con árboles y se lo compara con bagging, random forest y boosting. |
| [01:01](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=61s) | **BART frente a boosting y random forest** | Se explica que BART combina el muestreo aleatorio de random forest con el ajuste sobre residuos de boosting, con una novedad en la generación de árboles. |
| [02:04](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=124s) | **Estructura general: K árboles y B iteraciones** | Se describe la idea de K árboles que arrancan desde el nodo raíz y se perturban en B pasos, con la predicción final como promedio. |
| [04:10](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=250s) | **Notación y predicción inicial del algoritmo** | Se formaliza la notación de las predicciones por árbol e iteración y la predicción inicial como promedio de Y. |
| [04:43](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=283s) | **Residuos parciales y perturbación de árboles existentes** | Se explica que en cada iteración se calcula el residuo parcial y se perturba el árbol previo en lugar de ajustar uno nuevo. |
| [05:14](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=314s) | **Tipos de perturbación: podar, agregar o cambiar predicciones** | Se detallan las tres perturbaciones posibles: agregar o podar ramas, o cambiar los valores predichos en los nodos terminales. |
| [06:49](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=409s) | **Promedio de predicciones y burn-in** | Se explica que la predicción final promedia todos los árboles y pasos descartando las primeras L iteraciones de burn-in. |
| [07:51](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=471s) | **Comparación de BART con boosting y su menor overfitting** | Se discute que BART ajusta más lento que boosting, lo que reduce el overfitting, y se ven ventajas como obtener cuantiles. |
| [08:52](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=532s) | **Ejemplo con datos Heart: BART vs. boosting** | Se comparan los errores de entrenamiento y test de BART y boosting en el dataset Heart, mostrando que BART no sobreajusta tanto. |
| [09:55](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=595s) | **Fundamento bayesiano y MCMC en BART** | Se muestra que las perturbaciones corresponden a un prior sobre los parámetros y que el algoritmo es un MCMC que muestrea la posterior. |
| [11:27](https://www.youtube.com/watch?v=xWhPwHZF4c0&t=687s) | **Valores recomendados de B, K y burn-in** | Se sugieren valores típicos como 200 árboles, 1000 iteraciones y burn-in de 100, y se destaca que funciona bien sin tuning. |
