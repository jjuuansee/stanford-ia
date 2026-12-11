# Statistical Learning: 13.Py False Discovery Rate

**STATS-PY — Statistical Learning with Python** · Clase 107 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=c9-zvw3AY3Q)

## Resumen

La clase explica el false discovery rate (FDR) como alternativa al family-wise error rate en pruebas múltiples: en lugar de evitar cualquier error, controla la proporción de falsos descubrimientos entre los rechazos. Se muestra con un ejemplo de fund managers cómo se aplica el procedimiento Benjamini-Hochberg con fdr_bh y se compara con Bonferroni, y se describe gráficamente la regla de corte de Benjamini-Hochberg.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** False discovery rate (FDR), Family-wise error rate (FWER), Pruebas múltiples (multiple testing), Hipótesis nula, p-values y q-values, Procedimiento Benjamini-Hochberg, Corrección de Bonferroni, Ajuste de p-values (adjusted p-values), Umbral de corte por FDR

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=c9-zvw3AY3Q) | **FDR frente a FWER: qué controla cada uno** | Se explica que el FDR controla la proporción de errores entre los rechazos, a diferencia del FWER, que controla la probabilidad de cometer cualquier error. |
| [01:34](https://www.youtube.com/watch?v=c9-zvw3AY3Q&t=94s) | **Cuándo conviene FWER o FDR según el caso** | Se dan ejemplos de búsqueda de genes y de ensayos clínicos para mostrar que cada criterio es más útil en contextos distintos. |
| [02:05](https://www.youtube.com/watch?v=c9-zvw3AY3Q&t=125s) | **Aplicar fdr_bh a 2.000 fund managers** | Se usa la misma función de ajuste de p-values con fdr_bh para calcular q-values sobre los fund managers y elegir un umbral de FDR. |
| [03:07](https://www.youtube.com/watch?v=c9-zvw3AY3Q&t=187s) | **Comparar FDR del 10% con Bonferroni** | Se cuentan 146 managers que superan el mercado con FDR del 10%, mientras que con Bonferroni no supera el mercado ninguno. |
| [04:41](https://www.youtube.com/watch?v=c9-zvw3AY3Q&t=281s) | **Regla y gráfico del procedimiento Benjamini-Hochberg** | Se escribe la regla de Benjamini-Hochberg, que compara cada p-value ordenado con alpha por j/m, y se muestra en el gráfico cómo se fija el umbral y qué hipótesis se rechazan. |
