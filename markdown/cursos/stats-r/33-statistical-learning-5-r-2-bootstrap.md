# Statistical Learning: 5.R.2 Bootstrap

**STATS-R — Statistical Learning with R** · Clase 33 de 104 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=sM_Gve1K4II)

## Resumen

El video presenta el bootstrap, una técnica de Brad Efron para estimar la distribución muestral y el error estándar de estadísticos que son muy difíciles de calcular teóricamente. Lo ilustra con la fórmula no lineal de alpha para elegir la combinación de mínimo riesgo de dos inversiones, implementada en R con la función boot(). Al final muestra cómo leer el resumen y los gráficos de la distribución bootstrap.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** bootstrap, distribución muestral, error estándar, sesgo (bias), muestreo con reemplazo, estadístico no lineal, mínimo riesgo de portafolio, varianza y covarianza, boot() en R, with() en R, set.seed, Q-Q plot

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sM_Gve1K4II) | **Qué es el bootstrap y cuándo conviene** | Se presenta el bootstrap como herramienta para obtener la distribución muestral de estadísticos cuya teoría es difícil de desarrollar. |
| [00:32](https://www.youtube.com/watch?v=sM_Gve1K4II&t=32s) | **Fórmula de alpha para mínimo riesgo** | Se repasa la fórmula no lineal de alpha, basada en varianzas y covarianza, para combinar dos inversiones con el menor riesgo posible (sección 5.2 del libro). |
| [02:15](https://www.youtube.com/watch?v=sM_Gve1K4II&t=135s) | **Problema: error estándar de un estadístico no lineal** | Se plantea que no es obvio cuál es la variabilidad muestral de alpha, y que ahí el bootstrap resulta especialmente útil. |
| [02:49](https://www.youtube.com/watch?v=sM_Gve1K4II&t=169s) | **Función alpha() en R sobre el dataset portfolio** | Se escribe una función que calcula alpha a partir de los vectores x e y, y al correrla sobre portfolio da 0.5758. |
| [03:20](https://www.youtube.com/watch?v=sM_Gve1K4II&t=200s) | **Wrapper alpha.fn y uso de with()** | Se crea alpha.fn, que recibe un data frame y un índice de filas, y usa with() para trabajar con las variables x e y de la muestra; se verifica que con el índice original se obtiene el mismo valor. |
| [05:28](https://www.youtube.com/watch?v=sM_Gve1K4II&t=328s) | **Semilla aleatoria y muestra bootstrap** | Se fija set.seed(1) y se toma una muestra de 100 índices con reemplazo, que es lo que el bootstrap repite una y otra vez. |
| [05:59](https://www.youtube.com/watch?v=sM_Gve1K4II&t=359s) | **Ejecución de boot() con 1000 réplicas** | Se llama a boot() con el dataset portfolio, alpha.fn y 1000 réplicas, y el cálculo termina casi de inmediato. |
| [06:30](https://www.youtube.com/watch?v=sM_Gve1K4II&t=390s) | **Resumen de boot.out: sesgo y error estándar** | boot.out muestra la estimación original de 0.575, un sesgo despreciable y un error estándar de 0.08 calculado por bootstrap. |
| [07:01](https://www.youtube.com/watch?v=sM_Gve1K4II&t=421s) | **Histograma y Q-Q plot de la distribución bootstrap** | Los gráficos muestran una distribución casi simétrica y cercana a la gaussiana, con una cola derecha algo más pesada, y cierran con la idea de que el bootstrap da buenos errores estándar para estadísticos complicados. |
