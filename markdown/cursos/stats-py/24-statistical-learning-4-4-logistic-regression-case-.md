# Statistical Learning: 4.4 Logistic Regression Case Control Sampling and Multiclass

**STATS-PY — Statistical Learning with Python** · Clase 24 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=sYDDk6R-be0)

## Resumen

La clase explica el muestreo caso-control, muy usado en epidemiología y en datos muy desbalanceados: se pueden estimar bien los coeficientes de una regresión logística, pero el intercepto queda sesgado y se corrige con una transformación logit. Luego se generaliza la regresión logística a más de dos clases con la función softmax, también llamada regresión multinomial.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** case-control sampling, regresión logística, sesgo del intercepto, transformación logit, log-odds, muestreo prospectivo, datos desbalanceados, varianza de los coeficientes, ratio control/caso, función softmax, regresión multinomial, K-1 funciones lineales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sYDDk6R-be0) | **Sesgo en el riesgo por la muestra caso-control** | La muestra tiene 160 casos y 302 controles, así que el riesgo aparente (0.35) no coincide con el real (0.05) y el modelo sobreestimaría las probabilidades. |
| [00:30](https://www.youtube.com/watch?v=sYDDk6R-be0&t=30s) | **Coeficientes correctos y intercepto sesgado** | Si el modelo es correcto, los coeficientes de las x se estiman bien con muestreo caso-control, pero la constante queda incorrecta. |
| [01:00](https://www.youtube.com/watch?v=sYDDk6R-be0&t=60s) | **Corrección del intercepto con logit** | Se corrige el intercepto estimado sumando la diferencia entre los log-odds del riesgo real y del riesgo aparente. |
| [01:33](https://www.youtube.com/watch?v=sYDDk6R-be0&t=93s) | **Estudio prospectivo: costo y tiempo** | Seguir 1000 personas durante 20 años y registrar quién desarrolla la enfermedad es válido, pero requiere muchos recursos y años de espera. |
| [02:35](https://www.youtube.com/watch?v=sYDDk6R-be0&t=155s) | **Caso-control: elegir casos y controles ya existentes** | Se parte de personas que ya tienen o no tienen la enfermedad y se registran sus factores de riesgo, lo que lo vuelve rápido y popular en epidemiología. |
| [03:06](https://www.youtube.com/watch?v=sYDDk6R-be0&t=186s) | **Datos desbalanceados y clics en anuncios** | Con clics de 0.1% casi todas las observaciones son 0, por lo que no hace falta usar todos los datos y basta con muestrear los controles. |
| [03:37](https://www.youtube.com/watch?v=sYDDk6R-be0&t=217s) | **Varianza según la proporción control/caso** | La varianza depende sobre todo de la cantidad de casos, y a partir de unos 5 o 6 controles por caso la mejora se estanca. |
| [04:40](https://www.youtube.com/watch?v=sYDDk6R-be0&t=280s) | **Resumen de ventajas del caso-control** | Se repite que el caso-control es más barato y rápido que el seguimiento prospectivo, y que por eso es común en epidemiología. |
| [05:41](https://www.youtube.com/watch?v=sYDDk6R-be0&t=341s) | **Regresión logística con más de dos clases** | La regresión logística se generaliza a K clases, que es la versión que usa el paquete glmnet en R. |
| [06:13](https://www.youtube.com/watch?v=sYDDk6R-be0&t=373s) | **Función softmax para múltiples clases** | Cada clase tiene su propio modelo lineal, y las probabilidades se obtienen con exponenciales normalizadas por la suma de todas las clases. |
| [06:47](https://www.youtube.com/watch?v=sYDDk6R-be0&t=407s) | **Redundancia y representación simétrica** | Como algunos términos se cancelan, bastan K-1 funciones lineales, aunque para glmnet conviene la representación simétrica con K. |
| [07:22](https://www.youtube.com/watch?v=sYDDk6R-be0&t=442s) | **Nombre alternativo: regresión multinomial** | Se aclara que la regresión logística multiclase también se llama regresión multinomial. |
