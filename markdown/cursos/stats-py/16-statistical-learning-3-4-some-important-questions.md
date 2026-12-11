# Statistical Learning: 3.4 Some important questions

**STATS-PY — Statistical Learning with Python** · Clase 16 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=50sv4UTjE90)

## Resumen

El video responde las preguntas clave que surgen al usar regresión lineal en problemas reales: si al menos un predictor sirve para predecir la respuesta, qué predictores son importantes y cómo elegirlos, y cómo incorporar variables cualitativas mediante variables dummy. Usa como ejemplo los datos de ventas y el dataset de tarjetas de crédito.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** regresión lineal múltiple, prueba F, porcentaje de varianza explicada (R²), best subsets regression, forward selection, backward selection, Cp de Mallows, AIC y BIC, validación cruzada, variable dummy, categoría baseline, variables cualitativas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=50sv4UTjE90) | **Preguntas clave que responde la regresión** | Se enumeran las preguntas típicas: si algún predictor es útil, cuáles importan, qué tan bien ajusta el modelo, qué predicción dar y qué tan precisa es. |
| [01:02](https://www.youtube.com/watch?v=50sv4UTjE90&t=62s) | **Prueba F: ¿algún predictor es útil?** | Se usa la caída del error de entrenamiento, el porcentaje de varianza explicada (0,897) y el estadístico F para concluir que los predictores tienen un efecto fuerte sobre las ventas. |
| [03:06](https://www.youtube.com/watch?v=50sv4UTjE90&t=186s) | **Búsqueda de subconjuntos de variables (best subsets)** | Se explica que probar todos los subconjuntos crece como 2^p, lo que con p=40 supera los mil millones de modelos y vuelve inviable el enfoque exhaustivo. |
| [04:42](https://www.youtube.com/watch?v=50sv4UTjE90&t=282s) | **Forward y backward selection** | Se describe agregar variables de a una según la menor RSS (forward) o eliminar de a una la menos significativa según el estadístico t (backward), con criterios de parada. |
| [07:19](https://www.youtube.com/watch?v=50sv4UTjE90&t=439s) | **Criterios para elegir el mejor modelo** | Se mencionan Cp de Mallows, AIC, BIC, R² ajustado y validación cruzada como formas de balancear error de entrenamiento y tamaño del modelo, que se verán en clases posteriores. |
| [07:55](https://www.youtube.com/watch?v=50sv4UTjE90&t=475s) | **Introducción a predictores cualitativos** | Se define qué son las variables categóricas o factor y se presenta el dataset de tarjetas de crédito con variables cuantitativas y cualitativas como género, estado de estudiante, estado civil y etnia. |
| [09:35](https://www.youtube.com/watch?v=50sv4UTjE90&t=575s) | **Variable dummy para dos niveles** | Se crea una variable 0/1 para género y se interpreta su coeficiente (19,73, p=0,66) como la diferencia frente a la categoría base, concluyendo que no hay diferencia significativa. |
| [11:43](https://www.youtube.com/watch?v=50sv4UTjE90&t=703s) | **Dummies para variables con tres niveles** | Se explica que una variable con k niveles necesita k-1 dummies, y se muestra cómo se codifica la etnia con dos variables indicadoras y African-American como referencia. |
| [13:48](https://www.youtube.com/watch?v=50sv4UTjE90&t=828s) | **Elección del baseline y sus contrastes** | Se aclara que la categoría base no cambia el ajuste ni la RSS del modelo, pero sí cambia las comparaciones realizadas y, por lo tanto, los valores p de cada coeficiente. |
