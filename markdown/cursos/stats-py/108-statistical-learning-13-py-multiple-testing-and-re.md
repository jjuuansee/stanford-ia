# Statistical Learning: 13.Py Multiple Testing and Resampling

**STATS-PY — Statistical Learning with Python** · Clase 108 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=mMFT44ra-Rg)

## Resumen

El video explica el permutation test, un test no paramétrico que construye una distribución nula a partir de los propios datos en lugar de depender de la tabla t, que requiere supuestos que pueden no cumplirse. Lo aplica al dataset Khan de expresión génica en cáncer infantil, comparando el t-test clásico con el resampling en un gen y luego extendiéndolo a múltiples genes con corrección por FDR (Benjamini-Hochberg).

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** permutation test, distribución nula, hipótesis nula (H0), t-test, p-valor, resampling, dataset Khan, múltiples comparaciones, Bonferroni, Holm, Benjamini-Hochberg, false discovery rate (FDR)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mMFT44ra-Rg) | **Límites de los supuestos del t-test** | Se plantea que el t-test de Student asume distribuciones que pueden no cumplirse, y que por eso conviene un procedimiento más robusto. |
| [01:05](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=65s) | **Idea de la distribución nula por permutación** | Se describe construir la distribución nula a partir de los datos como reemplazo de la tabla t para calcular el p-valor. |
| [01:36](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=96s) | **Dataset Khan y t-test en el gen 11** | Se presenta el dataset Khan (unos 2000 genes, 83 pacientes, cuatro clases de cáncer infantil) y se corre un t-test con varianza agrupada comparando las clases 2 y 4. |
| [02:40](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=160s) | **Lógica del resampling bajo la hipótesis nula** | Bajo H0 se reasignan al azar las observaciones de los dos grupos manteniendo los tamaños muestrales y se recalcula el estadístico t. |
| [03:13](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=193s) | **Permutaciones y p-valor en el gen 11** | Se repiten 10.000 reshuffles del vector de respuesta, se guardan los estadísticos y se obtiene un p-valor de unos 0,04, muy cercano al del t-test. |
| [04:19](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=259s) | **Histograma permutado frente a la distribución t** | Se compara el histograma de los 10.000 estadísticos bajo nula con la curva t teórica, que resultan bastante similares para este gen. |
| [04:51](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=291s) | **Extensión a todos los genes y corrección múltiple** | Se calcula un p-valor por gen con el test no paramétrico y se mencionan Bonferroni, Holm y Benjamini-Hochberg para controlar las múltiples comparaciones. |
| [05:22](https://www.youtube.com/watch?v=mMFT44ra-Rg&t=322s) | **FDR con Benjamini-Hochberg sobre nuevos p-valores** | Se explica que el lab aplica Benjamini-Hochberg a los p-valores nuevos para obtener la lista de genes seleccionados y que el resto del lab queda para hacer offline. |
