# Statistical Learning: 13.5 False Discovery Rate and Benjamini Hochberg Method

**STATS-PY — Statistical Learning with Python** · Clase 103 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=4RPUrwzgO6c)

## Resumen

El video introduce la false discovery rate (FDR) como alternativa al family-wise error rate cuando se hacen muchas pruebas de hipótesis y se tolera algún error de tipo I. Explica el procedimiento de Benjamini-Hochberg, lo compara con Bonferroni usando un gráfico con 2000 p-values y lo aplica paso a paso a un dataset de fondos de inversión.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** false discovery rate (FDR), family-wise error rate (FWER), error de tipo I, tabla de errores de pruebas múltiples, procedimiento de Benjamini-Hochberg, p-values ordenados, corrección de Bonferroni, nivel q de control del FDR, comparación múltiple con muchas hipótesis, falsos descubrimientos y descubrimientos correctos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4RPUrwzgO6c) | **Repaso del FWER y sus límites en pruebas múltiples** | Se recuerda la tabla de posibles resultados de m pruebas y por qué controlar la probabilidad de cualquier falso rechazo puede ser demasiado exigente cuando m es grande. |
| [01:31](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=91s) | **Definición de la false discovery rate** | Se define el FDR como la esperanza de V/R, es decir, la fracción de rechazos que son falsos descubrimientos, y se interpreta con un ejemplo de 20%. |
| [02:42](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=162s) | **Cuándo conviene tolerar falsos descubrimientos** | Se compara el caso judicial, donde no sirve ningún error, con el de un científico que testea 10.000 blancos de drogas y puede tolerar un FDR de 10% o 20%. |
| [04:46](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=286s) | **Procedimiento de Benjamini-Hochberg paso a paso** | Se explica cómo fijar q, ordenar los p-values, calcular L como el mayor j que cumple p(j) menor que qj/m y rechazar todas las hipótesis con p-values menores o iguales a p(L). |
| [06:23](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=383s) | **Garantía teórica de BH y ejemplo de 2000 p-values** | Se aclara que BH garantiza un FDR menor o igual a q, con una demostración más compleja que la de Bonferroni, y se introduce un gráfico con 2000 p-values ordenados en escala log. |
| [07:25](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=445s) | **Bonferroni frente a BH en el gráfico** | Con Bonferroni y alpha 0.1 no se rechaza ninguna hipótesis, mientras que BH con q 0.1 rechaza muchas al cruzar la recta de pendiente q/m. |
| [09:01](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=541s) | **Diferencia de garantías entre FWER y FDR** | Se contrasta la postura de no tolerar ningún falso positivo con la de tolerar algunos mientras la proporción de falsos descubrimientos quede acotada. |
| [09:33](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=573s) | **Aplicación de BH al dataset de fondos** | Sobre cinco p-values de gestores de fondos se comparan los p-values ordenados con los umbrales 0.01, 0.02, 0.03, 0.04 y 0.05 y se identifica que solo se rechazan las hipótesis 1 y 3. |
| [10:38](https://www.youtube.com/watch?v=4RPUrwzgO6c&t=638s) | **Conclusión del ejemplo de fondos y cierre** | Se observa que en este caso con m pequeño BH no produce más descubrimientos que el procedimiento de Holm, y que la diferencia con FWER aparece sobre todo cuando m es muy grande. |
