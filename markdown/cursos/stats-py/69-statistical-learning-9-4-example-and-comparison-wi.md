# Statistical Learning: 9.4 Example and Comparison with Logistic Regression

**STATS-PY — Statistical Learning with Python** · Clase 69 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=m5d7-URGnVY)

## Resumen

El video aplica support vector machines al dataset Heart, con dos clases (enfermedad cardíaca o no), y compara su desempeño con curvas ROC y AUC en datos de entrenamiento y de test. Después trata la clasificación multiclase (OVA y OVO) y termina con la relación entre SVM y regresión logística, incluyendo la hinge loss y las ventajas y desventajas de cada método.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** support vector classifier, kernel radial y parámetro gamma, curva ROC, AUC, overfitting en training vs test, parámetro de costo C, clasificación multiclase OVA y OVO, hinge loss, regresión logística vs SVM, vectores de soporte, soft margin, selección de variables con Lasso, probabilidades de clase

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:02](https://www.youtube.com/watch?v=m5d7-URGnVY&t=2s) | **Introducción: SVM aplicado al dataset Heart** | Se presenta el dataset Heart, con unas 10 variables y dos clases (enfermedad cardíaca o no), y se anuncia que se evaluará el desempeño de SVM en training y test. |
| [00:33](https://www.youtube.com/watch?v=m5d7-URGnVY&t=33s) | **Curvas ROC y umbral de decisión** | Se repasa cómo el umbral sobre la función ajustada define la frontera de decisión, y cómo la curva ROC traza verdaderos positivos contra falsos positivos al cambiar ese umbral. |
| [02:09](https://www.youtube.com/watch?v=m5d7-URGnVY&t=129s) | **AUC y comparación SVC lineal contra LDA** | Se explica el AUC como medida resumen de qué tan cerca de la esquina noroeste queda la curva, con valores entre 0.5 y 1, y se compara el SVC lineal con LDA en training, con rendimiento casi igual. |
| [03:15](https://www.youtube.com/watch?v=m5d7-URGnVY&t=195s) | **Kernel radial y efecto de gamma en training** | Se muestra que, en training, un gamma más grande produce una frontera más compleja y mejor ajuste, por lo que la comparación con gamma chico no es justa. |
| [04:19](https://www.youtube.com/watch?v=m5d7-URGnVY&t=259s) | **Evaluación de los clasificadores en test** | Se separan 80 observaciones como test y se muestra que el gamma más grande, que era el mejor en training, es el peor en test, mientras que el SVM lineal rinde bien por sobreajuste previo. |
| [05:22](https://www.youtube.com/watch?v=m5d7-URGnVY&t=322s) | **Gamma y C como hiperparámetros a ajustar** | Se explica que gamma y C son parámetros de ajuste que deben elegirse con cross-validation o un conjunto de validación, y que el kernel tiene dos hiperparámetros frente a uno del SVC lineal. |
| [05:58](https://www.youtube.com/watch?v=m5d7-URGnVY&t=358s) | **Clasificación multiclase: OVA y OVO** | Se describen los dos enfoques para más de dos clases: one versus all, con K clasificadores, y one versus one, con K choose 2 clasificadores y votación por pares. |
| [08:01](https://www.youtube.com/watch?v=m5d7-URGnVY&t=481s) | **SVM como optimización del margen en forma lineal** | Se introduce la reformulación del problema del support vector classifier como una suma de pérdidas más un término de penalización cuadrática tipo ridge, con parámetro lambda. |
| [09:02](https://www.youtube.com/watch?v=m5d7-URGnVY&t=542s) | **Hinge loss y su equivalencia con SVM** | Se describe la hinge loss, que es cero cuando el margen y·f(x) supera 1 y crece linealmente para puntos del lado equivocado, y se indica que su minimización equivale al SVM. |
| [10:37](https://www.youtube.com/watch?v=m5d7-URGnVY&t=637s) | **Pérdida logística y soft margin** | Se compara la log-likelihood de la regresión logística con la hinge loss, mostrando que la logística tiene una curva suave y puede verse como un soft margin que da más peso a puntos cercanos al margen. |
| [11:39](https://www.youtube.com/watch?v=m5d7-URGnVY&t=699s) | **Vectores de soporte frente a pérdida suave** | Se señala que la esquina de la hinge loss es la que produce pesos exactamente cero y por lo tanto los vectores de soporte, algo que la pérdida suave no tiene, aunque algunos pesos quedan cerca de cero. |
| [12:11](https://www.youtube.com/watch?v=m5d7-URGnVY&t=731s) | **Cuándo elegir SVM o regresión logística** | Se resume que SVM rinde mejor con clases casi separables y kernels no lineales, mientras que la regresión logística con penalización ridge o Lasso es más útil cuando hay solapamiento porque estima probabilidades. |
| [13:16](https://www.youtube.com/watch?v=m5d7-URGnVY&t=796s) | **Limitaciones de SVM: interpretación y probabilidades** | Rob Tibshirani señala el no free lunch: SVM usa todas las variables sin selección explícita, y no entrega probabilidades de clase, algo importante en problemas como diagnóstico de cáncer. |
| [14:18](https://www.youtube.com/watch?v=m5d7-URGnVY&t=858s) | **Alternativas: Lasso logístico y ajustes posteriores** | Se mencionan extensiones de la comunidad como la eliminación recursiva de variables y el cálculo de probabilidades ajustando una regresión logística sobre el SVM, y se propone directamente la regresión logística con Lasso como opción. |
