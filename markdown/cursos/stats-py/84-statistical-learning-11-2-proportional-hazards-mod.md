# Statistical Learning: 11.2 Proportional Hazards Model

**STATS-PY — Statistical Learning with Python** · Clase 84 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=lP42Vly2MVg)

## Resumen

El video introduce el log-rank test como alternativa para comparar curvas de supervivencia de dos grupos, teniendo en cuenta la censura. Después presenta la función de hazard y el modelo de riesgos proporcionales de Cox, que modela el efecto de las covariables sin especificar la baseline hazard. Cierra con el supuesto de proporcionalidad y cuándo deja de valer.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** log-rank test, Kaplan-Meier, censura (censoring), función de hazard (hazard rate), force of mortality, modelo de riesgos proporcionales de Cox, baseline hazard no paramétrica, relative risk, supuesto de proporcionalidad, hazards que se cruzan, número de eventos vs. tamaño muestral, p-valor bilateral

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lP42Vly2MVg) | **Log-rank test para comparar dos curvas** | Se presenta el log-rank test de Mantel y Haenszel como análogo al t-test para datos de supervivencia, aplicado a las curvas Kaplan-Meier de hombres y mujeres. |
| [01:02](https://www.youtube.com/watch?v=lP42Vly2MVg&t=62s) | **Construcción del log-rank por tiempos de falla** | Se definen los tiempos de muerte d_k, los pacientes en riesgo r_k y las muertes q_k por grupo, con la discusión sobre empates en los tiempos de muerte. |
| [03:08](https://www.youtube.com/watch?v=lP42Vly2MVg&t=188s) | **Estadístico de prueba y aproximación normal** | Se centra y normaliza la cantidad de muertes del grupo 1 contra lo esperado bajo H0 y se aproxima el estadístico W con una normal estándar para obtener el p-valor. |
| [05:14](https://www.youtube.com/watch?v=lP42Vly2MVg&t=314s) | **Resultado del ejemplo y p-valor bilateral** | El log-rank da W = 1.2 y p = 0.2, no se rechaza H0, y se justifica el uso de un p-valor bilateral; también se discute el poder con 88 pacientes y pocos eventos. |
| [06:50](https://www.youtube.com/watch?v=lP42Vly2MVg&t=410s) | **Puente hacia regresión con datos censurados** | Se explica por qué no alcanza con regresar Y (o log Y) sobre X cuando hay censura, y se propone un enfoque secuencial en tiempo de falla, parecido a Kaplan-Meier. |
| [08:27](https://www.youtube.com/watch?v=lP42Vly2MVg&t=507s) | **Hazard rate o force of mortality** | Se define la función de hazard como la probabilidad instantánea de morir dado que se sobrevivió hasta t, y se muestra su correspondencia biunívoca con la función de supervivencia. |
| [10:01](https://www.youtube.com/watch?v=lP42Vly2MVg&t=601s) | **Formulación del modelo de riesgos proporcionales** | El hazard de un individuo con covariables x_i es un baseline hazard no especificado multiplicado por exp(x_i'β), y la exponencial asegura que el hazard sea positivo. |
| [11:03](https://www.youtube.com/watch?v=lP42Vly2MVg&t=663s) | **Relative risk, baseline no paramétrica y anécdota** | Se interpreta el cociente de hazards como relative risk frente a un individuo de referencia, se destaca la flexibilidad de la baseline no paramétrica y se cuenta la anécdota del paper de Cox. |
| [13:05](https://www.youtube.com/watch?v=lP42Vly2MVg&t=785s) | **Ejemplo gráfico: hazards proporcionales** | Con una covariable binaria, la diferencia entre log-hazards es constante y las curvas de supervivencia no se cruzan, lo que ilustra el supuesto de proporcionalidad. |
| [14:09](https://www.youtube.com/watch?v=lP42Vly2MVg&t=849s) | **Hazards que se cruzan y límites del modelo** | Cuando los hazards se cruzan, las curvas de supervivencia también se cruzan y el modelo sin modificaciones no lo captura, aunque el supuesto suele ser razonable y hay formas de verificarlo. |
