# Statistical Learning: 11.R.3 Cox Models II   Call Center Data

**STATS-R — Statistical Learning with R** · Clase 85 de 104 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=w6VAT8jqTjk)

## Resumen

El video aplica un modelo de Cox de riesgos proporcionales a un caso simulado de tiempos de espera en un call center, donde el evento es que atiendan la llamada y los clientes que cortan antes quedan censurados. Primero se simulan los datos con un hazard lineal conocido, luego se comparan curvas de Kaplan-Meier con log-rank tests y, por último, se ajusta el modelo de Cox con todas las variables.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Análisis de supervivencia, Censura a la derecha, Modelo de Cox (riesgos proporcionales), Función hazard, Hazard ratio, Codificación one-hot y categoría de referencia, Simulación de datos de supervivencia, Curvas de Kaplan-Meier, Log-rank test, Relación señal-ruido en simulaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=w6VAT8jqTjk) | **Planteo del problema: tiempos de espera en call center** | Se presenta el caso simulado donde el tiempo hasta que atienden la llamada es la variable respuesta y los clientes que cortan quedan censurados. |
| [01:06](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=66s) | **Variables del diseño y codificación one-hot** | Se muestran las variables operators, center y time, y cómo las categóricas se codifican con one-hot eliminando un nivel como baseline. |
| [01:38](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=98s) | **Coeficientes verdaderos y función hazard simulada** | Se fijan los betas del modelo lineal que definen el hazard verdadero, con una función de escalado para generar los datos. |
| [02:43](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=163s) | **Interpretación de los coeficientes como hazard ratios** | Se explica que cada operador adicional multiplica el riesgo por 1.041 y que el centro B tiene un riesgo 0.74 veces el del centro A, es decir, esperas algo mayores. |
| [03:15](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=195s) | **Generación de datos con simsurv y censura** | Con el paquete coxed y la función simsurv se generan los datos con un tiempo máximo de 1000 segundos, lo que produce censura a la derecha. |
| [04:21](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=261s) | **Calibrar la señal: prueba y error en simulaciones** | Se discute lo difícil que es saber la relación señal-ruido en datos de supervivencia y que en la práctica se ajusta el tamaño de los betas mirando los p-valores. |
| [05:23](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=323s) | **Curvas de Kaplan-Meier por centro y tiempo** | Se grafican las curvas de Kaplan-Meier estratificadas por centro, que se ven muy distintas, y luego por franja horaria, que se ven similares. |
| [05:54](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=354s) | **Log-rank test: center es significativo** | Se aplica el log-rank test y se concluye que center es significativo aunque en el gráfico la diferencia no parecía grande. |
| [06:28](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=388s) | **Granularidad de las curvas y tamaño de muestra** | Se nota que las curvas son muy granulares porque hay muchos eventos, lo que indica que la muestra es suficiente para detectar diferencias sutiles. |
| [06:59](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=419s) | **Log-rank sobre time y ajuste del modelo de Cox** | El log-rank sobre time también resulta muy significativo y luego se ajusta el Cox con todas las variables, encontrando efectos del centro B y de la franja horaria. |
| [07:30](https://www.youtube.com/watch?v=w6VAT8jqTjk&t=450s) | **Cierre: resumen de los tres ejemplos** | Se resume que en los tres ejemplos el proceso de modelado con Cox es simple y muy útil para datos de supervivencia. |
