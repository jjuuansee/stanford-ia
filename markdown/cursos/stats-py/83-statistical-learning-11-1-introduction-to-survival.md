# Statistical Learning: 11.1 Introduction to Survival Data and Censoring

**STATS-PY — Statistical Learning with Python** · Clase 83 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=7_XK7mGMm1E)

## Resumen

La clase introduce el análisis de supervivencia, donde la variable de respuesta es el tiempo hasta que ocurre un evento y muchas observaciones están censuradas porque el evento no se observó durante el estudio. Se explica por qué descartar los datos censurados sesga los resultados, qué supuesto de independencia hay que asumir y cómo la curva de Kaplan-Meier estima la probabilidad de sobrevivir usando toda la información disponible. El ejemplo central es el dataset de cáncer cerebral.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** análisis de supervivencia, datos censurados, tiempo de falla (T) y tiempo de censura (C), indicador delta, supuesto de independencia condicional, sesgo por censura, curva de supervivencia, estimador Kaplan-Meier, probabilidades condicionales en cadena, fórmula de Greenwood, log-rank test, modelo de riesgos proporcionales de Cox, churn

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7_XK7mGMm1E) | **Análisis de supervivencia y su relación con regresión** | Se presenta el análisis de supervivencia como un problema de regresión donde la respuesta es un tiempo hasta un evento y aparece el problema de la censura. |
| [01:02](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=62s) | **Por qué conservar los datos censurados** | Se explica que hasta 70-80% de los pacientes pueden estar censurados y que esa información parcial sigue siendo valiosa para el modelo. |
| [02:04](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=124s) | **Figuras históricas y el paquete survival en R** | Se repasan los aportes de Kaplan, Meier, Mantel, Haenszel, Cox y Therneau, destacando la importancia del software que implementa estos métodos. |
| [02:35](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=155s) | **Aplicaciones fuera de medicina: el caso churn** | Se ejemplifica con la predicción de cancelaciones de clientes, donde los clientes que no cancelaron durante el estudio quedan censurados. |
| [03:36](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=216s) | **Notación: tiempos de falla, censura e indicador delta** | Se definen T y C para cada individuo, se observa el mínimo entre ambos como y, y se usa delta para indicar si el evento fue observado, con un ejemplo de cuatro pacientes. |
| [05:44](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=344s) | **Sesgo de censura y supuesto de independencia** | Se muestra cómo ignorar las razones de abandono sesga la supervivencia estimada, y se explica el supuesto de independencia condicional entre T y C que hay que verificar con los investigadores. |
| [07:47](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=467s) | **La curva de supervivencia como función del tiempo** | Se define la curva de supervivencia como la probabilidad de que el tiempo real de supervivencia sea mayor que un t fijo, y se ilustra con el ejemplo de churn. |
| [08:52](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=532s) | **Dataset de cáncer cerebral y estimación ingenua** | Se presenta el dataset brain cancer con sus predictores y se muestra que la proporción simple de sobrevivientes a 20 meses (55%) subestima la probabilidad al tratar a los censurados como muertes. |
| [09:54](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=594s) | **Kaplan-Meier: idea central y origen del método** | Se introduce el estimador Kaplan-Meier como forma insesgada de tratar la censura, y se cuenta la historia de los dos artículos independientes que Tukey hizo publicar juntos. |
| [10:58](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=658s) | **Cálculo del estimador Kaplan-Meier paso a paso** | Con cinco pacientes se muestra cómo se calcula la probabilidad condicional de sobrevivir en cada tiempo de falla y cómo se multiplican esas probabilidades. |
| [12:32](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=752s) | **Uso de observaciones censuradas en el denominador** | Se explica que los censurados aportan información mientras están en el estudio, lo que hace al método eficiente y justifica su simplicidad. |
| [13:34](https://www.youtube.com/watch?v=7_XK7mGMm1E&t=814s) | **Curva Kaplan-Meier aplicada al brain cancer** | Se muestra la curva resultante con errores estándar (fórmula de Greenwood) y se concluye que la probabilidad estimada a 20 meses es 71%, más realista que el 55% anterior. |
