# Statistical Learning: 11.Py Cox Model: Brain Cancer Data

**STATS-PY — Statistical Learning with Python** · Clase 87 de 108 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=HUBmWuxu68M)

## Resumen

El lab del capítulo 11 introduce el análisis de supervivencia, donde los datos son tiempos hasta un evento y pueden estar censurados. Usa el dataset de cáncer de cerebro (88 pacientes) para ajustar curvas de Kaplan-Meier, comparar grupos con el test de logrank y entrenar un modelo de Cox de riesgos proporcionales. Al final interpreta los coeficientes y grafica curvas de supervivencia según el tipo de diagnóstico.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Análisis de supervivencia, Datos censurados, Función de pérdida para tiempos, Estimador de Kaplan-Meier, Curva de supervivencia, Test de logrank, Modelo de Cox de riesgos proporcionales, Función de riesgo (hazard), Coeficientes exponenciados e^β, Tests de Wald, score y razón de verosimilitud, Índice de Karnofsky, Paquete lifelines

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HUBmWuxu68M) | **Introducción al análisis de tiempo hasta evento** | Se presenta el capítulo y se explica que los datos de supervivencia son tiempos hasta un evento, como la muerte por cáncer o la publicación de un documento. |
| [01:04](https://www.youtube.com/watch?v=HUBmWuxu68M&t=64s) | **Censura y pérdida específica para datos de tiempo** | Se explica que el modelo de Cox usa una pérdida distinta al error cuadrático o a la clasificación, y que la censura se maneja dentro de esa pérdida. |
| [01:37](https://www.youtube.com/watch?v=HUBmWuxu68M&t=97s) | **Temas del lab y paquete lifelines** | Se enumeran los temas a ver: Kaplan-Meier, Cox, test de logrank y su versión multivariada, junto con las importaciones necesarias. |
| [02:09](https://www.youtube.com/watch?v=HUBmWuxu68M&t=129s) | **Dataset de cáncer de cerebro y sus variables** | Se describen las variables de cada paciente, incluidos el diagnóstico, el sexo, el índice de Karnofsky, el volumen tumoral y las variables time y status. |
| [03:43](https://www.youtube.com/watch?v=HUBmWuxu68M&t=223s) | **Ajuste y graficado del Kaplan-Meier** | Se ajusta un estimador de Kaplan-Meier, se compara su API con la de scikit-learn y se grafica la función de supervivencia con sus intervalos de error. |
| [05:51](https://www.youtube.com/watch?v=HUBmWuxu68M&t=351s) | **Curvas de Kaplan-Meier separadas por sexo** | Se comparan las curvas de supervivencia de hombres y mujeres usando groupby, y se nota que los intervalos se superponen y que una muestra más grande ayudaría. |
| [07:24](https://www.youtube.com/watch?v=HUBmWuxu68M&t=444s) | **Test de logrank para comparar dos grupos** | Se explica que el test de logrank compara la supervivencia entre dos grupos promediando sobre todos los tiempos, y se obtiene un p-valor de 0.23. |
| [08:59](https://www.youtube.com/watch?v=HUBmWuxu68M&t=539s) | **Modelo de Cox con una variable y relación con logrank** | Se ajusta un Cox con solo sexo, se obtiene el mismo p-valor que en el logrank y se presenta el modelo de Cox como una generalización de ese test. |
| [11:06](https://www.youtube.com/watch?v=HUBmWuxu68M&t=666s) | **Firma de fit en lifelines y test de razón de verosimilitud** | Se muestra que fit recibe dos columnas para la respuesta (tiempo y status) y se calcula el test de razón de verosimilitud, que también da 0.23. |
| [12:11](https://www.youtube.com/watch?v=HUBmWuxu68M&t=731s) | **Modelo de Cox completo y lectura de coeficientes** | Se eliminan los datos faltantes, se ajusta el modelo con todas las covariables y se interpreta el signo de los coeficientes como riesgo mayor o menor. |
| [14:51](https://www.youtube.com/watch?v=HUBmWuxu68M&t=891s) | **Curvas de supervivencia típicas por diagnóstico** | Se fijan valores típicos para las demás covariables y se grafican cuatro curvas, una por diagnóstico, mostrando que el glioma de alto grado tiene el peor pronóstico. |
