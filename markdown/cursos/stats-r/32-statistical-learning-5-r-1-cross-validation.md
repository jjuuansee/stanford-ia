# Statistical Learning: 5.R.1 Cross Validation

**STATS-R — Statistical Learning with R** · Clase 32 de 104 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=nwD-03ncOZ8)

## Resumen

El video presenta los métodos de validación en R, empezando por leave-one-out cross validation (LOOCV) con CV.GLM y con una fórmula de atajo para modelos lineales basada en los residuos y el apalancamiento. Después usa el error de validación para elegir el grado de un polinomio sobre el dataset Auto y compara LOOCV con 10-fold cross validation, que recomienda por ser más estable y más barato de calcular.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** cross validation, leave-one-out cross validation (LOOCV), 10-fold cross validation, CV.GLM, error de predicción, fórmula de atajo para LOOCV, residuos ajustados, apalancamiento (h_ii) y matriz hat, corrección de sesgo en CV, regresión polinómica, selección del grado del polinomio, dataset Auto

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nwD-03ncOZ8) | **Carga de paquetes y del dataset Auto** | Se cargan ISLR y boot con require, y se recuerda revisar la ayuda de CV.GLM antes de usarla. |
| [01:04](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=64s) | **Gráfico de millas por galón contra caballos de fuerza** | Se grafica mpg contra horsepower con plot y una fórmula, y se observa que el consumo baja al aumentar la potencia. |
| [02:06](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=126s) | **LOOCV con CV.GLM y su salida** | CV.GLM ajusta el modelo lineal n veces por fuerza bruta, y su salida trae el error sin corregir y otro corregido por sesgo. |
| [03:40](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=220s) | **Fórmula de atajo para LOOCV con residuos** | Se presenta la fórmula que obtiene el error leave-one-out a partir de los residuos del ajuste completo dividiéndolos por 1 menos h_ii. |
| [05:18](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=318s) | **Apalancamiento h_ii y su interpretación** | Se explica que h_ii es la self influence de cada observación y que valores cercanos a 1 inflan su residuo. |
| [06:22](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=382s) | **Implementación propia de LOOCV en R** | Se escribe la función LOOCV usando lm.influence para extraer h, y se verifica que da 24.23, igual que CV.GLM. |
| [07:56](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=476s) | **Selección del grado polinomial con LOOCV** | Se ajustan polinomios de grado 1 a 5 en un loop y el error baja fuerte al pasar al grado 2, sin mejoras grandes después. |
| [09:31](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=571s) | **Concepto de 10-fold CV y su costo** | Se explica que el dataset se divide en 10 partes y el modelo se ajusta solo 10 veces, y por qué CV.GLM no usa el atajo para LOOCV. |
| [10:35](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=635s) | **10-fold CV con CV.GLM sobre el gráfico** | Se calcula el error con k = 10 y se superpone en rojo sobre el gráfico de LOOCV, mostrando conclusiones parecidas. |
| [11:06](https://www.youtube.com/watch?v=nwD-03ncOZ8&t=666s) | **Recomendación de preferir 10-fold CV** | Se concluye que 10-fold es una medida más estable que LOOCV y, en general, más barata de calcular. |
