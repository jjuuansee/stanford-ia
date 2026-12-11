# Statistical Learning: 11.3 Estimation of Cox Model with Examples

**STATS-PY — Statistical Learning with Python** · Clase 85 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=ujIMPpl2Tr0)

## Resumen

La clase explica cómo estimar los coeficientes beta del modelo de riesgos proporcionales de Cox mediante la verosimilitud parcial (partial likelihood), que evita especificar el hazard basal. Luego compara el modelo con el log rank test, interpreta los coeficientes como riesgos relativos y muestra con un ejemplo de publicación de ensayos clínicos cómo el ajuste por confounding cambia la conclusión.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Modelo de riesgos proporcionales de Cox, Partial likelihood, Hazard basal h0(t), Riesgo relativo (relative risk), Datos censurados, Maximum likelihood, Score test, Log rank test, Tied failure times, Confounding, Curva de supervivencia ajustada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ujIMPpl2Tr0) | **Partial likelihood de Cox y cancelación del hazard basal** | Se construye la verosimilitud parcial por conjunto de riesgo, donde el hazard basal h0 se cancela en el cociente y no hace falta especificarlo. |
| [02:35](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=155s) | **Maximización de la verosimilitud parcial con ejemplo** | Se calcula la función de riesgo relativo en cada muerte, con los censurados en los denominadores, y se maximiza sobre beta con un algoritmo iterativo. |
| [03:37](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=217s) | **Inferencia: p-valores, errores estándar e intervalos** | La verosimilitud parcial permite testear beta_j = 0 y obtener errores estándar e intervalos de confianza, como en regresión lineal y logística. |
| [04:40](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=280s) | **Analogía con el t-test en modelos lineales** | Con una covariable binaria en regresión, el test del coeficiente equivale a un t-test de dos muestras, y se espera la misma coherencia en el modelo de Cox. |
| [05:44](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=344s) | **Score test equivalente al log rank test** | Con una covariable binaria, el score test del modelo de Cox coincide exactamente con el log rank test. |
| [06:15](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=375s) | **Por qué el modelo de Cox no tiene intercepto** | Un intercepto se absorbe en h0(t) y se cancela en los cocientes, así que no aporta información y no se incluye. |
| [06:46](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=406s) | **Tied failure times y origen del nombre partial likelihood** | Los empates en los tiempos de falla se manejan con más complejidad, y la verosimilitud parcial es una buena aproximación a la verosimilitud completa. |
| [07:49](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=469s) | **Curva de supervivencia predicha para un individuo** | El modelo de Cox estima la curva de supervivencia completa S(t\|x) según las features, no solo la media condicional como en regresión. |
| [08:19](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=499s) | **Modelo de Cox aplicado a datos de cáncer cerebral** | Se leen coeficientes, errores estándar, estadísticos z y p-valores de un modelo multivariado, destacando el índice de Karnofsky y el diagnóstico de glioma de alto grado. |
| [09:20](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=560s) | **Interpretación de coeficientes como riesgo relativo** | Un beta de -0.5 implica un riesgo relativo de 0.95 por unidad, es decir, 5% menos riesgo, y el signo negativo es favorable en este contexto. |
| [10:22](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=622s) | **Datos de publicación de ensayos clínicos del NIH** | Se presenta el dataset de 244 ensayos donde 88 quedan censurados sin publicar, y el log rank univariado no muestra diferencia (p = 0.36). |
| [11:24](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=684s) | **Confounding: el ajuste multivariado revela el efecto** | Al ajustar por otros factores, el resultado positivo del ensayo aparece como fuertemente significativo para acelerar la publicación, lo que indica confounding. |
| [12:28](https://www.youtube.com/watch?v=ujIMPpl2Tr0&t=748s) | **Curvas de supervivencia ajustadas por covariables** | Se fijan las demás covariables en sus medias y en la categoría más frecuente para comparar positivo contra negativo, y aparece una diferencia clara entre las curvas. |
