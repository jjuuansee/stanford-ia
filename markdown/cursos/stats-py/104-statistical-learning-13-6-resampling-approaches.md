# Statistical Learning: 13.6 Resampling Approaches

**STATS-PY — Statistical Learning with Python** · Clase 104 de 108 · 3 min · [Ver en YouTube](https://www.youtube.com/watch?v=BwjVTbU6is0)

## Resumen

El video presenta los métodos de remuestreo (sampling approaches) como una forma de hacer pruebas de hipótesis con pocos supuestos, sobre todo cuando la distribución nula del estadístico es desconocida o los supuestos son dudosos. Muestra que es un marco general que hay que adaptar a cada hipótesis y estadístico, y lo ilustra con la prueba t de dos muestras con muestras chicas, donde la computadora simula la distribución nula.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Remuestreo (resampling), Prueba de hipótesis, Hipótesis nula, Distribución nula del estadístico, p-valor, Estadístico t de dos muestras, Aproximación normal, Supuestos distribucionales, Muestras pequeñas, Simulación de la distribución nula

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BwjVTbU6is0) | **Remuestreo para testear hipótesis con pocos supuestos** | Se presenta el remuestreo como herramienta para hacer una o muchas pruebas de hipótesis de forma relativamente libre de supuestos. |
| [00:32](https://www.youtube.com/watch?v=BwjVTbU6is0&t=32s) | **Distribución nula del estadístico y el p-valor** | Se recuerda que el p-valor se calcula conociendo la distribución nula de T, que en el ejemplo es aproximadamente normal. |
| [01:02](https://www.youtube.com/watch?v=BwjVTbU6is0&t=62s) | **Cuándo la distribución nula es desconocida** | Se explica la motivación: la distribución nula puede ser desconocida o depender de supuestos que quizás no se cumplan. |
| [01:33](https://www.youtube.com/watch?v=BwjVTbU6is0&t=93s) | **Remuestreo como marco general a instanciar** | Se aclara que el remuestreo debe adaptarse al tipo de hipótesis y de estadístico, y que no es plug and play. |
| [02:05](https://www.youtube.com/watch?v=BwjVTbU6is0&t=125s) | **Prueba t de dos muestras: planteo y estadístico** | Se plantea la hipótesis de igualdad de medias entre dos grupos y se define el estadístico t con su aproximación normal para muestras grandes. |
| [02:35](https://www.youtube.com/watch?v=BwjVTbU6is0&t=155s) | **Límite de la aproximación normal con muestras chicas** | Se explica que con tamaños muestrales pequeños no se conoce la distribución nula teórica sin suponer más sobre los datos. |
| [03:07](https://www.youtube.com/watch?v=BwjVTbU6is0&t=187s) | **Simular la distribución nula con la computadora** | Se introduce la idea central del método: en vez de derivar la distribución nula, se simula con la computadora bajo la hipótesis nula. |
