# Statistical Learning: 11.R.1 Survival Curves   Brain Cancer Data

**STATS-R — Statistical Learning with R** · Clase 83 de 104 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=hfKYYexJfuY)

## Resumen

Lab del capítulo 11 de Statistical Learning sobre análisis de supervivencia, usando un dataset de 88 pacientes con cáncer cerebral. Se construyen curvas de Kaplan-Meier, se compara la supervivencia por sexo con log-rank test y se ajusta un modelo de Cox, uni y multivariable, interpretando riesgos relativos y el supuesto de riesgos proporcionales.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Análisis de supervivencia, Datos censurados (status), Curva de Kaplan-Meier, Log-rank test, Score test, Modelo de riesgos proporcionales de Cox, Hazard ratio / riesgo relativo, Supuesto de riesgos proporcionales, Estratificación por variable, Valores típicos de covariables (media y moda), Funciones survfit, survdiff y coxph

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hfKYYexJfuY) | **Presentación del lab y formato del material** | Se anuncia el lab del capítulo 11 y se explica que, en vez de seguir el código paso a paso, se mira el HTML generado con R Markdown, que incluye los gráficos y los outputs. |
| [01:03](https://www.youtube.com/watch?v=hfKYYexJfuY&t=63s) | **Dataset de cáncer cerebral: variables y codificación de status** | Se describen los 88 pacientes del paquete ISLR2, las variables de sexo, diagnóstico y Karnofsky index, y se aclara que status=1 indica muerte y 0 indica censura. |
| [02:44](https://www.youtube.com/watch?v=hfKYYexJfuY&t=164s) | **Curvas de Kaplan-Meier marginales y por sexo** | Con survfit se construye la curva de Kaplan-Meier general y después estratificada por sexo, con colores, leyenda e intervalos de confianza. |
| [04:15](https://www.youtube.com/watch?v=hfKYYexJfuY&t=255s) | **Log-rank test para comparar supervivencia por sexo** | Con survdiff se obtiene un p-valor no significativo (alrededor de 0.23), y se remarca que el tamaño muestral efectivo depende del número de eventos y no de los 88 pacientes. |
| [05:51](https://www.youtube.com/watch?v=hfKYYexJfuY&t=351s) | **Cox con sexo y equivalencia con log-rank** | Se ajusta coxph usando solo sexo como predictor y se verifica que el score test da el mismo resultado que el log-rank test. |
| [06:56](https://www.youtube.com/watch?v=hfKYYexJfuY&t=416s) | **Supuesto de riesgos proporcionales** | Se discute si el riesgo relativo entre sexos es constante en el tiempo, ya que parece cambiar en el período medio, y qué implicaría que la razón de riesgos sea constante. |
| [07:59](https://www.youtube.com/watch?v=hfKYYexJfuY&t=479s) | **Cox multivariable: coeficientes y significancia** | Se agregan diagnóstico, Karnofsky index y otras variables, y se interpretan los coeficientes exponenciados como riesgo relativo frente a meningioma, junto con p-valores que miden el efecto de quitar cada variable manteniendo las demás. |
| [10:03](https://www.youtube.com/watch?v=hfKYYexJfuY&t=603s) | **Curvas ajustadas por diagnóstico con valores típicos** | Para graficar el efecto del diagnóstico se fijan los demás predictores en su media (cuantitativos) o moda (categóricos), y se explica que el efecto de cada variable depende del nivel de las otras por la forma no lineal del modelo. |
| [11:40](https://www.youtube.com/watch?v=hfKYYexJfuY&t=700s) | **Resultado: meningioma mejor y HG glioma peor** | Se comparan las curvas ajustadas por diagnóstico: meningioma tiene la mejor supervivencia, HG glioma la peor (el mayor riesgo relativo) y LG glioma y el resto son casi iguales. |
