# Statistical Learning: 13.2 Introduction to Multiple Testing and Family Wise Error Rate

**STATS-PY — Statistical Learning with Python** · Clase 100 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=-6zM6mydlfA)

## Resumen

Gareth y Daniela explican por qué realizar muchos tests de hipótesis a la vez produce muchos falsos positivos (errores de tipo I). Usan la analogía de 1.024 monedas justas y la historia de las jelly beans y el acné para mostrar cómo aparecen resultados "significativos" por azar. Luego presentan el family-wise error rate (FWER) como la probabilidad de cometer al menos un error de tipo I, y muestran con una fórmula y un gráfico cómo esa probabilidad crece hasta casi 100% cuando m es grande.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Múltiples tests de hipótesis, Error de tipo I (falso positivo), p-value, Family-wise error rate (FWER), Hipótesis nula, Nivel de significancia alpha, Independencia entre tests, Corrección por comparaciones múltiples, Problema de reproducibilidad, Tabla de decisiones V, S, R, m

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-6zM6mydlfA) | **Introducción al problema de múltiples tests** | Se plantea que hoy es común hacer miles de tests de hipótesis, a diferencia de los pocos que se hacían antes, y que rechazar todos los p-values menores a 1% genera muchos errores de tipo I. |
| [01:31](https://www.youtube.com/watch?v=-6zM6mydlfA&t=91s) | **Experimento de las 1.024 monedas justas** | Una moneda justa tirada 10 veces puede dar 10 caras con probabilidad 1/1024, así que entre 1.024 monedas se espera que una dé todo cara o todo ceca, con p-value cercano a 0,002. |
| [04:08](https://www.youtube.com/watch?v=-6zM6mydlfA&t=248s) | **Caso de las jelly beans y el acné** | Se ilustra con la caricatura de las jelly beans: con 20 colores, uno da p-value menor a 5% por azar, mostrando cómo se generan falsos hallazgos. |
| [05:41](https://www.youtube.com/watch?v=-6zM6mydlfA&t=341s) | **Relación con la reproducibilidad científica** | Los autores vinculan el problema con la crisis de reproducibilidad y con las noticias científicas que reportan hallazgos sin corregir por múltiples tests, con un breve comentario humorístico. |
| [06:13](https://www.youtube.com/watch?v=-6zM6mydlfA&t=373s) | **Cuantificación de errores de tipo I esperados** | Si todas las hipótesis nulas son verdaderas y se rechaza con p < 0,01, se esperan aproximadamente 0,01·m falsos rechazos; con 10.000 tests, unos 100. |
| [07:13](https://www.youtube.com/watch?v=-6zM6mydlfA&t=433s) | **Definición del family-wise error rate** | El FWER se define como la probabilidad de cometer al menos un error de tipo I, y se introduce la tabla de decisiones con los cuatro casos posibles usando V, S, R y m. |
| [08:48](https://www.youtube.com/watch?v=-6zM6mydlfA&t=528s) | **Analogía del juicio con múltiples acusados** | Gareth compara los tests con varios acusados: condenar a un inocente equivale a un error de tipo I, por lo que se busca que esa probabilidad sea muy baja. |
| [10:23](https://www.youtube.com/watch?v=-6zM6mydlfA&t=623s) | **Fórmula del FWER bajo independencia** | Asumiendo tests independientes, todas las hipótesis nulas verdaderas y rechazo si p < alpha, el FWER queda igual a 1 - (1 - alpha)^m. |
| [11:27](https://www.youtube.com/watch?v=-6zM6mydlfA&t=687s) | **Gráfico del FWER según m y alpha** | Con alpha = 1% y m = 50 el FWER ronda 5%, y con m = 500 supera 40%; por eso controlar el FWER exige alphas muy chicos cuando m es grande. |
