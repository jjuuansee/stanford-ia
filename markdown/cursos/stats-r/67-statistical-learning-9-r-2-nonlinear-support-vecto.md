# Statistical Learning: 9.R.2 Nonlinear Support Vector Machine

**STATS-R — Statistical Learning with R** · Clase 67 de 104 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=VuQOjKk0_tE)

## Resumen

El video es una clase de STATS-R (Statistical Learning) que muestra cómo ajustar una Support Vector Machine no lineal con kernel radial en R, usando datos simulados del libro The Elements of Statistical Learning. Se grafican fronteras de decisión no lineales con contour(), se compara con la frontera de Bayes verdadera y se cierra explicando cómo generar un documento final con R Markdown y Knit.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Support Vector Machine no lineal, Kernel radial, Parámetro cost, Frontera de decisión, Frontera de Bayes, Contour plot en R, Decision values, Grilla de predicción, R Markdown y Knit, Datos simulados (mixture data)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VuQOjKk0_tE) | **Introducción al SVM no lineal y el parámetro cost** | Se retoma la SVM lineal de la sesión anterior y se menciona que el parámetro cost se ajusta normalmente con validación cruzada, lo que no se hace en esta sesión. |
| [00:32](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=32s) | **Carga de datos de The Elements of Statistical Learning** | Se cargan datos simulados desde una URL del libro y se revisa la estructura de la lista (x, y y otras variables). |
| [01:34](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=94s) | **Ajuste de SVM con kernel radial** | Se visualizan los datos bidimensionales, se convierte la respuesta en factor y se ajusta una SVM con kernel radial y cost = 5 sin escalar los datos. |
| [02:36](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=156s) | **Grilla de predicción y frontera no lineal** | Se usa expand.grid con los puntos de grilla incluidos en los datos para predecir la clase en cada punto y colorear la región de decisión. |
| [04:10](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=250s) | **Extracción de la función de decisión** | Se usa decision.values = TRUE y el atributo "decision" para obtener la función continua y no solo las etiquetas de clase. |
| [05:15](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=315s) | **Dibujo de la frontera aprendida con contour** | Se traza el contorno de nivel 0 de la función de decisión sobre la grilla, y se compara con la frontera verdadera (nivel 0.5 de prob), es decir, la frontera de Bayes. |
| [06:46](https://www.youtube.com/watch?v=VuQOjKk0_tE&t=406s) | **Cierre: R Markdown y generación del documento** | Se explica que las sesiones de SVM están escritas en R Markdown y que la función Knit produce un documento web compartible con código, figuras y resultados. |
