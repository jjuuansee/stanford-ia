# Statistical Learning: 13.1 Introduction to Hypothesis Testing

**STATS-PY — Statistical Learning with Python** · Clase 98 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=ti9NFdjf3sM)

## Resumen

Gareth James y Daniela Witten presentan la sección sobre multiple hypothesis testing, donde hacer miles de tests a la vez multiplica los falsos positivos y los hallazgos no reproducibles. Daniela repasa los fundamentos del test de hipótesis: H0 y H1, el estadístico t, el p-value y cómo interpretarlo.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** hipótesis nula (H0), hipótesis alternativa (H1), multiple hypothesis testing, falsos positivos, estadístico de test, t de dos muestras, p-value, distribución nula, reproducibilidad de hallazgos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ti9NFdjf3sM) | **Presentación de los docentes y de la sesión** | Gareth James y Daniela Witten, coautores de Introduction to Statistical Learning, presentan la sección sobre multiple hypothesis testing. |
| [01:04](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=64s) | **Importancia del multiple testing y los hallazgos espurios** | Un mal manejo del hypothesis testing lleva a resultados no reproducibles, y el problema crece con datasets enormes. |
| [02:37](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=157s) | **Plan de la sesión y qué es multiple testing** | Se define multiple hypothesis testing y se adelanta la estructura: repaso del test simple, métodos clásicos y enfoques modernos. |
| [03:09](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=189s) | **Hipótesis nula y alternativa: notación H0 y H1** | Se introduce el test simple con H0 y H1 usando el ejemplo de presión arterial en ratones, con una discusión sobre cómo pronunciar H0. |
| [04:11](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=251s) | **Múltiples tests y el riesgo de falsos positivos** | Con decenas de miles de biomarcadores aumenta mucho la chance de rechazar H0 por puro azar. |
| [05:16](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=316s) | **El test de hipótesis como pregunta de sí o no** | Daniela hace un repaso rápido: un test responde una pregunta binaria sobre parámetros como el coeficiente beta j o la diferencia de medias. |
| [06:18](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=378s) | **H0 como estado por defecto y analogía del juicio penal** | H0 es el supuesto inicial que sólo se abandona con evidencia suficiente, como la presunción de inocencia en un juicio penal. |
| [08:23](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=503s) | **Estadístico de test t de dos muestras** | Se construye el t de dos muestras para comparar la presión arterial de ratones tratados y de control, midiendo a cuántos desvíos de cero queda la diferencia. |
| [10:27](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=627s) | **Definición del p-value y su interpretación correcta** | El p-value es la probabilidad de observar un estadístico al menos tan extremo como el obtenido si H0 es verdadera, y no es la probabilidad de que H0 sea verdadera. |
| [12:33](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=753s) | **Distribución nula normal y cálculo del p-value** | Bajo H0 el estadístico sigue aproximadamente una normal(0,1), y con t igual a 2.33 el p-value resulta 0.02. |
| [13:35](https://www.youtube.com/watch?v=ti9NFdjf3sM&t=815s) | **Cómo interpretar un p-value de 0.02** | Un p-value de 0.02 equivale a un evento de 1 en 50: no garantiza que H0 sea falsa, pero cuanto más chico es el p-value, más sospechosa resulta H0. |
