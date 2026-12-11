# Statistical Learning: 13.4 Holm's Method for Controlling FWER

**STATS-PY — Statistical Learning with Python** · Clase 102 de 108 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=8r_pMRnG97s)

## Resumen

Gareth y el narrador presentan el método de Holm para controlar la family-wise error rate (FWER) como alternativa a Bonferroni. Explican cómo funciona el procedimiento escalonado sobre los p-valores ordenados, lo muestran con el ejemplo de los fund managers y con gráficos, y comparan cuándo Holm logra más rechazos. Al final concluyen que Bonferroni, más simple, suele alcanzar y es el más usado.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Holm's method, family-wise error rate (FWER), Bonferroni correction, p-valores ordenados, hipótesis nula, umbral alpha/m, múltiples pruebas de hipótesis, conservadurismo de Bonferroni, rechazos (discoveries), fund managers (ejemplo)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8r_pMRnG97s) | **Introducción al método de Holm** | Se presenta Holm como alternativa algo superior a Bonferroni, aunque más complicada, y se explica que arranca con los mismos tests y p-valores. |
| [00:30](https://www.youtube.com/watch?v=8r_pMRnG97s&t=30s) | **Procedimiento escalonado de Holm paso a paso** | Se ordenan los p-valores de menor a mayor y se compara cada uno con alpha/(m+1-j), buscando el primer punto donde se rompe la regla para rechazar los nulos anteriores. |
| [02:02](https://www.youtube.com/watch?v=8r_pMRnG97s&t=122s) | **Holm frente a Bonferroni en el ejemplo de managers** | Con los fund managers, Holm rechaza dos hipótesis (la segunda cae justo bajo el umbral alpha/(m-1)) mientras Bonferroni rechaza solo una, y ambos controlan el FWER. |
| [03:06](https://www.youtube.com/watch?v=8r_pMRnG97s&t=186s) | **Por qué Bonferroni puede ser demasiado conservador** | Se aclara que Bonferroni garantiza un FWER de como máximo 5%, pero en la práctica puede quedar bastante por debajo, lo que lo vuelve excesivamente conservador. |
| [03:38](https://www.youtube.com/watch?v=8r_pMRnG97s&t=218s) | **Gráfico de 10 tests: el umbral de Holm** | Con m=10 se muestra que la línea de Holm arranca igual que la de Bonferroni pero queda estrictamente por encima, permitiendo un rechazo extra (punto rojo) que Bonferroni no logra. |
| [04:41](https://www.youtube.com/watch?v=8r_pMRnG97s&t=281s) | **Ejemplo extremo: 8 rechazos contra 3** | Un caso muy extremo donde Bonferroni rechaza tres hipótesis y Holm ocho, mostrando que el método puede generar muchos más descubrimientos. |
| [05:12](https://www.youtube.com/watch?v=8r_pMRnG97s&t=312s) | **Cuándo elegir Holm o Bonferroni** | Se discute que Holm rechaza más pero es algo más complejo, mientras Bonferroni es más simple y suele alcanzar; los presentadores bromean sobre su propia pereza y la popularidad de Bonferroni. |
