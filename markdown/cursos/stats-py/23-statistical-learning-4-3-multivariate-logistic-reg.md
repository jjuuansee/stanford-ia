# Statistical Learning: 4.3 Multivariate Logistic Regression

**STATS-PY — Statistical Learning with Python** · Clase 23 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=1uJVE8bkabc)

## Resumen

El video explica la regresión logística multivariada, que extiende el modelo a varias variables con un intercepto y un coeficiente por cada una. Muestra con datos reales cómo las correlaciones entre predictores pueden cambiar el signo y la significancia de los coeficientes, usando el ejemplo de balance, student y default y el dataset de enfermedad cardíaca de Sudáfrica.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** regresión logística multivariada, modelo lineal generalizado (GLM), coeficientes e intercepto, error estándar, estadístico z y valor p, confounding, correlación entre predictores, signo de coeficientes en modelos múltiples, estudio caso-control, matriz de dispersión (scatter plot matrix), factores de riesgo, variables surrogate, family = binomial en R

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1uJVE8bkabc) | **Regresión logística multivariada y ajuste en R** | Se generaliza la transformación logística a varias variables con un coeficiente por cada una y se ajusta con GLM en R usando balance, income y student. |
| [01:34](https://www.youtube.com/watch?v=1uJVE8bkabc&t=94s) | **Por qué el coeficiente de student cambia de signo** | Se observa que student tenía coeficiente positivo solo, pero negativo en el modelo multivariado, y se plantea que puede deberse a las correlaciones entre variables. |
| [02:08](https://www.youtube.com/watch?v=1uJVE8bkabc&t=128s) | **Confounding entre balance y student en default** | El gráfico de balance y default muestra que los estudiantes tienen más balance pero, a igual balance, incumplen menos, así que el efecto marginal está confundido. |
| [03:42](https://www.youtube.com/watch?v=1uJVE8bkabc&t=222s) | **Dataset de enfermedad cardíaca en Sudáfrica** | Se presenta un estudio retrospectivo caso-control con 160 casos de infarto y 302 controles, hombres blancos de 15 a 64 años en la región de Western Cape, con siete factores de riesgo. |
| [05:17](https://www.youtube.com/watch?v=1uJVE8bkabc&t=317s) | **Lectura de la matriz de dispersión de factores** | Se usa la matriz de dispersión coloreada por estado de enfermedad para mostrar relaciones entre pares de factores como tabaco y presión sistólica. |
| [06:23](https://www.youtube.com/watch?v=1uJVE8bkabc&t=383s) | **Objetivo: entender factores de riesgo, no predecir** | Se aclara que la meta es interpretar el rol de cada factor de riesgo y no solo predecir la probabilidad, y se suma una digresión sobre el estudio de intervención en dietas. |
| [07:26](https://www.youtube.com/watch?v=1uJVE8bkabc&t=446s) | **Ajuste del GLM binomial al dataset cardíaco** | Se muestra el código en R con glm, chd como respuesta, la notación de fórmula con punto y family binomial para ajustar el modelo heartfit. |
| [08:28](https://www.youtube.com/watch?v=1uJVE8bkabc&t=508s) | **Resultados significativos del modelo cardíaco** | Se interpretan las salidas de summary: tabaco, LDL, historia familiar y edad son significativos, mientras que obesidad y alcohol no lo son. |
| [09:01](https://www.youtube.com/watch?v=1uJVE8bkabc&t=541s) | **Correlaciones que vuelven no significativas algunas variables** | Se explica que obesidad y alcohol pierden significancia por su correlación con edad, tabaco y LDL, actuando como variables surrogate entre sí. |
