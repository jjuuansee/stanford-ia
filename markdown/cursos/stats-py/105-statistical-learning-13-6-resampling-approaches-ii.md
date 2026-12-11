# Statistical Learning: 13.6 Resampling Approaches II

**STATS-PY — Statistical Learning with Python** · Clase 105 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=Zylc7K3hZoA)

## Resumen

El video explica cómo usar remuestreo por permutación para construir la distribución nula de un t-statistic de dos muestras y calcular un p-value, sin depender de la distribución teórica. Se muestra con datos de expresión génica cuándo el resultado coincide con la teoría y cuándo difiere, y se discuten las ventajas y costos del método.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** permutation test, hipótesis nula, two-sample t-statistic, distribución nula simulada, p-value bilateral, número de remuestreos B, distribución nula teórica, trade-off cómputo vs. supuestos, control de FDR, expresión génica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Zylc7K3hZoA) | **Idea del remuestreo bajo hipótesis nula** | Bajo la hipótesis nula se mezclan (shuffle) las observaciones de X e Y, se recalcula el t-statistic muchas veces (B grande) y así se simula la distribución nula. |
| [01:31](https://www.youtube.com/watch?v=Zylc7K3hZoA&t=91s) | **Cálculo del p-value bilateral por remuestreo** | El p-value es la fracción de estadísticos de datos reordenados que superan en valor absoluto al t-statistic observado, y el valor absoluto hace que la prueba sea bilateral. |
| [03:06](https://www.youtube.com/watch?v=Zylc7K3hZoA&t=186s) | **Ejemplo con expresión génica: remuestreo vs. teoría** | Se comparan la distribución nula simulada y la teórica para dos genes, observando p-values casi iguales en uno y diferencias en el otro. |
| [05:11](https://www.youtube.com/watch?v=Zylc7K3hZoA&t=311s) | **Cuándo conviene usar remuestreo** | Se discute el trade-off entre tiempo de cómputo y supuestos más débiles, y se señala que conviene remuestrear cuando la muestra es chica o la distribución nula teórica no está disponible. |
| [06:15](https://www.youtube.com/watch?v=Zylc7K3hZoA&t=375s) | **Extensiones: control de FDR y otros estadísticos** | Se menciona que el remuestreo también sirve para controlar el FDR y para otros estadísticos de prueba, aunque requiere diseñar el método según la hipótesis nula, lo cual no siempre es simple. |
| [07:16](https://www.youtube.com/watch?v=Zylc7K3hZoA&t=436s) | **Cierre y anuncio del lab en R** | Los docentes anuncian que la siguiente parte será el lab en R y bromean sobre la computadora usada en la grabación. |
