# Statistical Learning: 3.R Regression in R

**STATS-R — Statistical Learning with R** · Clase 14 de 104 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=gNZfqHhq_B4)

## Resumen

Sesión práctica en RStudio sobre regresión lineal en R. Se usa el dataset Boston para ajustar modelos simples y múltiples con lm(), leer sus resúmenes, hacer predicciones con intervalos de confianza y revisar residuos. También se cubren interacciones, términos cuadráticos y polinomios, variables cualitativas con Carseats y cómo escribir funciones propias.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** regresión lineal simple, lm() y fórmulas con ~, summary() de un modelo, intervalos de confianza, predict(), regresión múltiple y dot (.), gráficos de residuos, update() de modelos, interacciones (lstat*age), términos cuadráticos con I() y poly(), variables dummy y contrasts(), funciones propias con dot-dot-dot (...)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gNZfqHhq_B4) | **Carga de librerías y exploración del dataset Boston** | Se cargan las librerías y se revisan las variables del dataset Boston con names() y la ayuda (506 filas, 14 columnas, con medv y lstat como variables principales). |
| [02:06](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=126s) | **Regresión lineal simple medv ~ lstat** | Se grafica medv contra lstat, se ajusta el modelo con lm(), se leen print() y summary() y se agrega la recta al gráfico con abline(). |
| [05:12](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=312s) | **Componentes del modelo, confint() y predict()** | Se revisan los componentes del objeto lm, se calculan intervalos de confianza de los coeficientes y se predicen valores nuevos de lstat con intervalos. |
| [06:48](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=408s) | **Regresión múltiple: lstat + age y todas las variables** | Se ajusta un modelo con dos predictores, luego uno con todas las variables usando la notación ., y se observa que age deja de ser significativa por la correlación con otros predictores. |
| [08:55](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=535s) | **Diagnóstico con gráficos de residuos** | Se usan los cuatro gráficos de plot() de un modelo lm, con foco en los residuos contra los valores ajustados para detectar no linealidades. |
| [09:58](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=598s) | **Actualizar modelos con update() y quitar predictores** | Con update() y la fórmula . - age se reajusta el modelo sin age y sin otra variable no significativa, y todos los términos quedan significativos. |
| [10:58](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=658s) | **Interacciones entre predictores con el operador *** | Se ajusta lstat*age, que incluye los efectos principales y la interacción (notada con :), y se interpreta que la interacción resulta algo significativa. |
| [11:31](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=691s) | **Término cuadrático con I() y ejecución de varios comandos** | Se agrega lstat^2 protegido con I() para que R lo trate como potencia aritmética, y se muestra cómo ejecutar varios comandos en una línea separados por punto y coma. |
| [12:34](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=754s) | **Graficar el ajuste cuadrático con points()** | Se usa attach() para acceder a las variables de Boston y points() para dibujar los valores ajustados del modelo cuadrático en rojo, porque abline() solo sirve para rectas. |
| [14:40](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=880s) | **Polinomios con poly() y riesgo de sobreajuste** | Se ajusta un polinomio de grado 4 con poly() y se grafica en azul; la curva empieza a sobreajustar los datos, sobre todo en la cola derecha. |
| [15:19](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=919s) | **Caracteres de graficado: pch y cex** | Se muestra la tabla de símbolos de pch del 1 al 20 y se usa cex = 2 para agrandar los puntos. |
| [15:50](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=950s) | **Variables cualitativas: fix() y summary() de Carseats** | Se usa fix() para ver el dataset Carseats, que trata sobre sillas para niños, y summary() para mostrar medidas resumen en variables numéricas y tablas de frecuencias en las categóricas. |
| [17:32](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=1052s) | **Modelo de ventas de Carseats con interacciones** | Se ajusta sales ~ . con interacciones entre income:advertising y age:price, y se ve que solo la primera es significativa. |
| [18:06](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=1086s) | **Codificación dummy de ShelveLoc con contrasts()** | Con contrasts() se muestra cómo R codifica el factor ShelveLoc de tres niveles en dos variables dummy, con bad como categoría de referencia (0 y 0). |
| [19:11](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=1151s) | **Escribir una función propia: regplot()** | Se define regplot con function(x, y) para ajustar una regresión, graficar los puntos y agregar la recta en rojo, y se prueba con price y sales. |
| [20:14](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=1214s) | **Pasar argumentos extra con dot-dot-dot (...)** | Se agrega ... a la función para reenviar argumentos extra a plot(), y así poder poner etiquetas en los ejes y cambiar el color de los puntos. |
| [21:17](https://www.youtube.com/watch?v=gNZfqHhq_B4&t=1277s) | **Cierre: practicar y explorar la ayuda de R** | El docente resume la introducción a los modelos lineales en R y recomienda seguir practicando con las funciones y los archivos de ayuda. |
