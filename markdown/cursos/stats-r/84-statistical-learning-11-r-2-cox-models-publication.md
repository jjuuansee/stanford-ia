# Statistical Learning: 11.R.2 Cox Models · Publication Data

**STATS-R — Statistical Learning with R** · Clase 84 de 104 · 4 min · [Ver en YouTube](https://www.youtube.com/watch?v=j3rcoz4u7m8)

## Resumen

El video analiza un conjunto de datos de artículos que describen ensayos clínicos y estudia si el tiempo hasta la publicación depende de que el resultado del ensayo sea positivo o nulo. Usa Kaplan-Meier y un modelo de Cox, con el test log-rank como comparación, y muestra cómo al incluir otras variables aparecen predictores significativos y efectos de confounding. Al final se concluye que el impacto del estudio, y no el de la revista, es uno de los predictores importantes.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** análisis de supervivencia, tiempo hasta publicación, censura (censoring), curva de Kaplan-Meier, modelo de riesgos proporcionales de Cox, test log-rank, p-valor, variable binaria (resultado positivo), confounding y masking, factor de impacto de la revista, sesgo de publicación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=j3rcoz4u7m8) | **Datos de publicación de ensayos clínicos** | Se presenta el dataset de artículos sobre ensayos clínicos, el resultado de interés (tiempo hasta la publicación) y la pregunta sobre si un resultado positivo acelera la publicación. |
| [01:02](https://www.youtube.com/watch?v=j3rcoz4u7m8&t=62s) | **Kaplan-Meier según resultado positivo o negativo** | Se definen las variables de tiempo y estado (publicado o censurado) y se estima la curva de Kaplan-Meier estratificada por resultado, que sugiere una publicación algo más rápida para los positivos. |
| [02:07](https://www.youtube.com/watch?v=j3rcoz4u7m8&t=127s) | **Mediana de publicación y tiempos largos** | Se comenta que la mediana de publicación ronda los dos años, un tiempo muy largo sobre todo en revistas médicas, y se discute si eso es habitual. |
| [02:37](https://www.youtube.com/watch?v=j3rcoz4u7m8&t=157s) | **Modelo de Cox y test log-rank univariado** | Se ajusta el modelo de riesgos proporcionales de Cox con la variable binaria de resultado, se compara con el test log-rank y se obtiene un p-valor no significativo. |
| [03:08](https://www.youtube.com/watch?v=j3rcoz4u7m8&t=188s) | **Modelo multivariable y confusión de predictores** | Se incorporan el resto de las variables (excepto el mecanismo de financiamiento) y aparecen predictores significativos como el factor de impacto y el endpoint clínico, mostrando que hay confounding y masking. |
| [03:38](https://www.youtube.com/watch?v=j3rcoz4u7m8&t=218s) | **Resultado positivo significativo en el modelo completo** | Con las demás variables en el modelo, el resultado positivo pasa a ser significativo; el video cierra resumiendo los predictores clave, con el impacto del estudio (no de la revista) entre ellos. |
