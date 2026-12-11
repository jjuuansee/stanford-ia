# Statistical Learning: 13.3 Bonferroni Method for Controlling FWER

**STATS-PY — Statistical Learning with Python** · Clase 101 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=xML6pCgPv2c)

## Resumen

El video presenta los métodos clásicos para controlar la family-wise error rate (FWER) en pruebas múltiples, con foco en la corrección de Bonferroni. Explica su justificación con la desigualdad de la unión y la aplica a un ejemplo de cinco fund managers, mostrando el costo de perder poder estadístico y por qué hay que contar todas las pruebas realizadas.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** family-wise error rate (FWER), corrección de Bonferroni, desigualdad de la unión (union bound), error tipo I, p-value, hipótesis nula, nivel alpha, test múltiple, poder estadístico, fund managers (ejemplo), retorno excedente

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xML6pCgPv2c) | **Métodos clásicos para controlar el FWER** | Se plantea el problema de controlar el FWER y se anticipa que los métodos clásicos sirven para un m mediano, mientras que otros enfoques modernos son para m muy grande. |
| [00:30](https://www.youtube.com/watch?v=xML6pCgPv2c&t=30s) | **Derivación de la corrección de Bonferroni** | Se muestra que la probabilidad de la unión de los eventos de error tipo I está acotada por la suma de probabilidades, lo que lleva a rechazar solo si p < alpha/m. |
| [02:03](https://www.youtube.com/watch?v=xML6pCgPv2c&t=123s) | **Ventajas de Bonferroni y ejemplo de fund managers** | Se destacan las dos razones de su popularidad, que garantiza el control del FWER y es simple de aplicar, y se presenta el dataset de cinco fund managers. |
| [03:05](https://www.youtube.com/watch?v=xML6pCgPv2c&t=185s) | **Interpretación de retornos y p-values de los fund managers** | Se explica qué miden la media, el desvío y el p-value de cada manager, y que la hipótesis nula es que el retorno excedente verdadero es cero. |
| [04:10](https://www.youtube.com/watch?v=xML6pCgPv2c&t=250s) | **Aplicación de Bonferroni con m igual a 5** | Sin corrección, los managers uno y tres parecen significativos, pero con el umbral corregido de 1% solo el manager uno sigue siendo significativo. |
| [05:14](https://www.youtube.com/watch?v=xML6pCgPv2c&t=314s) | **Costo de Bonferroni: menos rechazos posibles** | Se remarca que la corrección es simple pero reduce la cantidad de hipótesis que se pueden rechazar, porque el umbral se vuelve más exigente. |
| [05:44](https://www.youtube.com/watch?v=xML6pCgPv2c&t=344s) | **Honestidad al reportar todas las pruebas realizadas** | Se explica que la corrección es necesaria solo si se reconoce que se hicieron varias pruebas, y que ignorar los demás managers evita la corrección de forma engañosa. |
| [06:16](https://www.youtube.com/watch?v=xML6pCgPv2c&t=376s) | **Multiple testing al explorar datos sin declararlo** | Se advierte que mirar los datos y elegir después la hipótesis más interesante equivale a hacer muchas pruebas implícitas, y eso genera problemas de multiple testing aunque no haya mala intención. |
