# Statistical Learning: 11.Py Cox Model: Publication Data

**STATS-PY — Statistical Learning with Python** · Clase 88 de 108 · 4 min · [Ver en YouTube](https://www.youtube.com/watch?v=H2AE2KS89-w)

## Resumen

La clase usa un dataset sobre el tiempo que tarda en publicarse un ensayo clínico, tratado con análisis de supervivencia aunque no sea supervivencia real. Se ajusta un modelo de Cox con la variable de resultado positivo o negativo, se comparan los resultados con el logrank test y se muestra cómo agregar variables puede cambiar la significancia de una variable por efecto de confusión. Al final se propone como ejercicio un logrank multivariado con datos simulados de call center.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Análisis de supervivencia, Tiempo hasta el evento, Modelo de Cox, Hazard, Logrank test, Curvas de supervivencia, Variable categórica, Error estándar, Factores de confusión, p-valor, Logrank test multivariado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=H2AE2KS89-w) | **Tiempo hasta publicación como dato de supervivencia** | Se presenta el dataset de ensayos clínicos y se aclara que el análisis de supervivencia sirve para cualquier dato de tiempo hasta un evento, no solo para supervivencia real. |
| [00:31](https://www.youtube.com/watch?v=H2AE2KS89-w&t=31s) | **Variable posres: resultados positivos y negativos** | Se explica la variable categórica posres, que indica si el ensayo tuvo resultado positivo (1) o negativo (0), y por qué los negativos se publican menos. |
| [01:03](https://www.youtube.com/watch?v=H2AE2KS89-w&t=63s) | **Modelo de Cox y logrank test con posres** | Se interpreta el hazard como tiempo hasta el evento de publicación y se ajusta un Cox con posres, comparándolo con el logrank test sobre la curva completa de supervivencia. |
| [02:39](https://www.youtube.com/watch?v=H2AE2KS89-w&t=159s) | **Modelo multivariable: quitar mech y agregar impact** | Se elimina la variable de mecanismo de financiamiento, se incorpora impact como medida posterior a la publicación y se observa que algunas variables pasan a ser significativas. |
| [03:12](https://www.youtube.com/watch?v=H2AE2KS89-w&t=192s) | **Confusión: posres se vuelve significativo** | Se muestra que, al incluir más variables, el efecto de posres gana significancia porque otros factores estaban interfiriendo, igual que en la regresión lineal. |
| [04:14](https://www.youtube.com/watch?v=H2AE2KS89-w&t=254s) | **Logrank multivariado en datos de call center** | Se presenta el ejemplo simulado de call center con variables de tres niveles, se introduce el logrank multivariado con tablas de 2x3 o 3x2, y se deja el análisis como tarea. |
