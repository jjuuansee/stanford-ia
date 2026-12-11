# Statistical Learning: 5.Py Bootstrap

**STATS-PY — Statistical Learning with Python** · Clase 39 de 108 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=1BxtC6ZOvJQ)

## Resumen

La clase presenta el bootstrap como un método general de remuestreo con reemplazo para estimar la varianza de estadísticos complicados, sin fórmulas cerradas. Lo ilustra con un problema de inversión en dos activos que minimiza la varianza, y muestra cómo calcular el error estándar bootstrap en Python. Cierra con un ejercicio de regresión lineal y una mención a Brad Efron, su inventor.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** bootstrap, remuestreo con reemplazo, error estándar bootstrap, varianza de un estadístico, covarianza, problema de inversión en dos activos, intervalo de confianza, semilla aleatoria (seed), regresión lineal, cross-validation, Brad Efron

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1BxtC6ZOvJQ) | **Bootstrap para estimar la varianza de estadísticos complejos** | Se presenta el bootstrap como un procedimiento más general que cross-validation, útil para medir la variabilidad de estadísticos complicados. |
| [00:31](https://www.youtube.com/watch?v=1BxtC6ZOvJQ&t=31s) | **Estadístico de inversión sin forma cerrada** | Se describe el problema de elegir la inversión óptima en dos activos a partir de la ecuación 5.7 del libro, un cociente de varianzas y covarianzas sin expresión cerrada para su varianza. |
| [01:03](https://www.youtube.com/watch?v=1BxtC6ZOvJQ&t=63s) | **Función de covarianza y remuestreo con índices** | Se escribe en código la fórmula 5.7 como una función que recibe un data frame e índices, y el bootstrap muestrea filas con reemplazo. |
| [02:08](https://www.youtube.com/watch?v=1BxtC6ZOvJQ&t=128s) | **Error estándar bootstrap: concepto y ejemplo** | Se repite el remuestreo muchas veces, se calcula el estadístico en cada muestra (punto de partida cerca de 0,58, una réplica da 0,61) y la desviación estándar de esas estimaciones es el error estándar bootstrap. |
| [03:10](https://www.youtube.com/watch?v=1BxtC6ZOvJQ&t=190s) | **Función boot_SE escrita a mano y resultado** | Se revisa la función boot_SE que aplica el estimador a 1000 muestras bootstrap con semilla fija para reproducibilidad, obteniendo un error estándar de unos 0,09 y un intervalo aproximado de 0,58 ± 2 × 0,09. |
| [04:13](https://www.youtube.com/watch?v=1BxtC6ZOvJQ&t=253s) | **Ejercicio de regresión lineal y cierre** | Se deja como ejercicio aplicar el bootstrap a una regresión lineal con la misma lógica, y se destaca que el método es simple pero funciona con funciones complicadas, junto con la mención a Brad Efron, su inventor. |
