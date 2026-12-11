# Statistical Learning: 3.2 Hypothesis Testing and Confidence Intervals

**STATS-PY — Statistical Learning with Python** · Clase 14 de 108 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=3GiWpRfkSjc)

## Resumen

El video explica el test de hipótesis sobre la pendiente de una regresión lineal simple: se plantea H0 (beta1 = 0), se calcula el estadístico t y su p-value, y se aplica al ejemplo de publicidad de TV y ventas. Después se muestra la relación entre tests e intervalos de confianza, y se introduce el R² como medida de la varianza explicada por el modelo.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Test de hipótesis, Hipótesis nula (H0: beta1 = 0), Hipótesis alternativa, Estadístico t, Distribución t (n - 2 grados de libertad), P-value, Error estándar del coeficiente, Intervalo de confianza, Suma residual de cuadrados (RSS), R² (fracción de varianza explicada), Correlación al cuadrado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3GiWpRfkSjc) | **Introducción al test de hipótesis sobre la pendiente** | Se presenta la hipótesis nula (no hay relación, beta1 = 0) frente a la alternativa (beta1 distinto de 0) como la primera pregunta a hacer sobre un predictor. |
| [01:02](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=62s) | **Estadístico t y cálculo del p-value** | Se define el estadístico t como la pendiente estimada dividida por su error estándar, que sigue aproximadamente una distribución t con n - 2 grados de libertad bajo H0, y se explica el p-value. |
| [02:06](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=126s) | **Resultados del ejemplo con TV y ventas** | Se interpretan los coeficientes, errores estándar y estadísticos t del modelo con solo TV; el t de 17 da un p-value muy chico y se concluye que la publicidad en TV tiene efecto sobre las ventas. |
| [03:43](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=223s) | **Equivalencia entre tests de hipótesis e intervalos de confianza** | Se explica que si el test rechaza H0 el intervalo no contiene al 0, y si no rechaza el intervalo sí lo contiene, por lo que el intervalo además muestra el tamaño del efecto. |
| [04:50](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=290s) | **Magnitud del efecto y cierre de la regresión simple** | Se interpreta el límite inferior del intervalo para el efecto de TV (0.042, en miles de dólares por unidad de sales) y se introduce la pregunta sobre el ajuste global del modelo. |
| [05:22](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=322s) | **Error residual y suma de cuadrados** | Se retoma la RSS que minimiza least squares y el error medio cuadrático residual, comparándolo con el error de un modelo que solo predice la media (TSS). |
| [06:27](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=387s) | **R² como fracción de varianza explicada** | Se define R² como (TSS - RSS) / TSS, se muestra que siempre es menor o igual a TSS por la optimización de least squares, y que equivale al cuadrado de la correlación entre x e y. |
| [07:31](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=451s) | **Interpretación del R² según el dominio** | Con TV el R² es 0.61, lo que se considera muy alto para negocios y finanzas, y se aclara que la interpretación de un R² depende del área de aplicación, como medicina. |
| [08:02](https://www.youtube.com/watch?v=3GiWpRfkSjc&t=482s) | **Cierre y transición a regresión múltiple** | Se cierra la regresión con un solo predictor y se anuncia que la próxima sección aborda la regresión múltiple con varios predictores. |
