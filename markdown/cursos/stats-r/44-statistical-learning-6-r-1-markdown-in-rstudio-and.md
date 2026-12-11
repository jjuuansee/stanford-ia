# Statistical Learning: 6.R.1 Markdown in RStudio and Best Subset Regression

**STATS-R — Statistical Learning with R** · Clase 44 de 104 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=r2uSyYTMfnU)

## Resumen

La clase presenta cómo usar R Markdown en RStudio para combinar texto y código R, y aplica esa forma de trabajo a la selección de modelos con best subset regression. Se prepara el dataset Hitters (eliminando filas con valores faltantes), se usa regsubsets del paquete leaps, se compara la selección con el estadístico Cp y se genera un HTML final con todo el análisis.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** R Markdown, chunks de código R, best subset regression, regsubsets, paquete leaps, estadístico Cp, selección de modelos, dataset Hitters, valores faltantes (na.omit), gráfico de subconjuntos, coeficientes del modelo, Knit HTML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=r2uSyYTMfnU) | **Introducción a la sesión de selección de modelos** | Se anuncia que la sesión trata sobre selección de modelos con validación y cross-validation, en formato R Markdown. |
| [00:32](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=32s) | **Qué es R Markdown y cómo funciona** | Se explica que R Markdown mezcla texto y código R en chunks y permite generar un documento HTML. |
| [01:34](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=94s) | **Estructura de chunks y ejecución de código** | Se muestra cómo se escriben los chunks de R, se ejecutan con atajo de teclado y se ven las convenciones básicas del documento. |
| [02:07](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=127s) | **Carga del dataset Hitters y valores faltantes** | Se carga la base Hitters de béisbol con la variable respuesta salary, se detectan 59 valores faltantes y se eliminan con na.omit. |
| [03:45](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=225s) | **Concepto de best subset regression** | Se repasa que best subset evalúa todos los modelos posibles para cada tamaño y se usa la función regsubsets del paquete leaps. |
| [04:47](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=287s) | **Ejecución y resumen de regsubsets** | Se corre regsubsets hasta tamaño 19, se examina el resumen de subconjuntos y se nota que no siempre son anidados. |
| [05:51](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=351s) | **Componentes del objeto summary de regsubsets** | Se identifican las métricas disponibles como R², RSS, R² ajustado, Cp y BIC para comparar modelos. |
| [06:55](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=415s) | **Selección del modelo con menor Cp** | Se grafica Cp contra el número de variables, se identifica el mínimo con which.min y se marca el punto elegido en rojo. |
| [07:59](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=479s) | **Interpretación del gráfico plot de regsubsets** | Se aprende a leer el gráfico de cuadrados negros y blancos que indica qué variables entran en cada modelo según el Cp. |
| [09:02](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=542s) | **Coeficientes del modelo elegido y cierre** | Se extraen los coeficientes del modelo de 10 variables y se cierra la sesión anunciando las siguientes sesiones con otros métodos. |
| [09:34](https://www.youtube.com/watch?v=r2uSyYTMfnU&t=574s) | **Generación del reporte HTML con Knit** | Se muestra cómo usar Knit HTML para generar una página web con comandos, encabezados, salida y gráficos del trabajo realizado. |
