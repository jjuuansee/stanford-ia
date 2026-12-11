# Statistical Learning: 13.R.1 Bonferroni and Holm

**STATS-R — Statistical Learning with R** · Clase 103 de 104 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=3pelOJpcnxA)

## Resumen

La clase es el lab de multiple testing en R: se simulan 100 hipótesis con datos normales, se muestra por qué un p-value bajo 0.05 en muchas pruebas produce falsos rechazos y cómo cae el poder cuando el efecto es chico. Después se calcula la family-wise error rate y se aplican los ajustes de Bonferroni y Holm con p.adjust sobre datos de cinco fund managers.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Multiple testing, Hipótesis nula y p-value, Error tipo I (falso rechazo), Poder estadístico, Nivel de significancia alfa = 0.05, Family-wise error rate (FWER), Corrección de Bonferroni, Método de Holm, p.adjust en R, t-test

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3pelOJpcnxA) | **Preparación: semilla y 100 tests simulados** | Se fija la semilla y se crea una matriz de 10 filas por 100 columnas, donde cada columna es una hipótesis de media cero. |
| [00:32](https://www.youtube.com/watch?v=3pelOJpcnxA&t=32s) | **Desplazar medias y primer t-test** | Se suma 0.5 a las primeras 50 columnas y se corre un t-test sobre la primera, que da p-value 0.07 y no permite rechazar la nula. |
| [02:09](https://www.youtube.com/watch?v=3pelOJpcnxA&t=129s) | **Loop sobre 100 tests y tabla de decisiones** | Se corre el test en todas las columnas, se marca rechazo cuando el p-value es menor a 0.05 y se arma la tabla 2x2 de decisiones contra la verdad simulada. |
| [04:15](https://www.youtube.com/watch?v=3pelOJpcnxA&t=255s) | **Errores tipo I y bajo poder con efecto chico** | Hay 3 falsos rechazos, cerca de los 2.5 esperados por alfa, pero solo 10 de 50 hipótesis falsas se rechazan porque el efecto de 0.5 y las 10 observaciones dan poca evidencia. |
| [05:52](https://www.youtube.com/watch?v=3pelOJpcnxA&t=352s) | **Repetición con diferencia de media 1** | Con efecto 1 se rechazan 41 de 50 hipótesis falsas y solo 1 falso rechazo, y la diferencia con los 3 anteriores se atribuye a la variación aleatoria. |
| [06:55](https://www.youtube.com/watch?v=3pelOJpcnxA&t=415s) | **Family-wise error rate según cantidad de tests** | Se grafica la FWER asumiendo hipótesis independientes para m de 1 a 500 y tres valores de alfa, mostrando que sube rápido hacia 1. |
| [08:29](https://www.youtube.com/watch?v=3pelOJpcnxA&t=509s) | **Cinco fund managers y sus p-values** | Se carga el dataset de ISLR2, se toman cinco fund managers, se corre el t-test a cada uno y se ven los p-values, con los managers 1 y 3 como los más chicos. |
| [09:00](https://www.youtube.com/watch?v=3pelOJpcnxA&t=540s) | **Corrección de Bonferroni con p.adjust** | Bonferroni multiplica cada p-value por m, con m igual a 5, y lo trunca en 1, y se verifica con un cálculo manual que da lo mismo. |
| [10:02](https://www.youtube.com/watch?v=3pelOJpcnxA&t=602s) | **Método de Holm y el caso del manager 3** | Holm deja igual el menor p-value pero ajusta mejor el del manager 3, que queda apenas por debajo de 0.05 y permite rechazar la nula. |
| [10:34](https://www.youtube.com/watch?v=3pelOJpcnxA&t=634s) | **Bonferroni versus Holm y el umbral de 0.05** | Los docentes discuten cuál método preferir, señalan que Bonferroni es más conservador de lo necesario y que el corte de 0.05 es arbitrario. |
| [11:06](https://www.youtube.com/watch?v=3pelOJpcnxA&t=666s) | **Cierre informal y bromas sobre inversiones** | Se cierra la clase con comentarios sobre la confianza en el resultado del manager 3 y bromas sobre no invertir siguiendo consejos. |
