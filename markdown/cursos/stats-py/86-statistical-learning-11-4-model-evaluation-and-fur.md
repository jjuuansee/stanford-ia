# Statistical Learning: 11.4 Model Evaluation and Further Topics

**STATS-PY — Statistical Learning with Python** · Clase 86 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=rRYfWAsG4RI)

## Resumen

El video presenta el C-index (concordance index de Harrell) como una medida de evaluación para modelos de supervivencia, en especial el modelo de Cox sobre un conjunto de test, y lo compara con el AUC de clasificación. Después repasa temas complementarios como otros tipos de censura, escalas de tiempo, covariables dependientes del tiempo, el supuesto de riesgos proporcionales y el software disponible.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** C-index (concordance index), AUC, Modelo de Cox, Risk score, Censura a derecha, Pares comparables, Censura por izquierda e intervalo, Escala temporal, Covariables dependientes del tiempo, Supuesto de riesgos proporcionales, Paquete survival, scikit-survival

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rRYfWAsG4RI) | **C-index como análogo del AUC en supervivencia** | Se introduce el C-index como una medida de precisión para modelos de supervivencia, análoga al AUC usado en clasificación. |
| [00:30](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=30s) | **Risk score por individuo y pares ordenados** | Se calcula el risk score estimado con el modelo de Cox para cada observación de test y se mide si el orden de riesgos coincide con el orden de los tiempos de supervivencia. |
| [01:34](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=94s) | **Manejo de la censura en pares comparables** | Solo se cuentan los pares cuyo orden de eventos se puede determinar, y la censura (indicador delta) define cuáles son esos pares. |
| [02:35](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=155s) | **Interpretación del C-index y resultado de 0.773** | El C-index se interpreta como la proporción de pares que el modelo ordena correctamente, y en el ejemplo de los datos de publicaciones da 0.773 en el conjunto de test. |
| [03:08](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=188s) | **Censura por izquierda e intervalo** | Además de la censura a derecha, existen censura por izquierda y por intervalo, que los métodos vistos (curvas de supervivencia, log-rank y Cox) también pueden manejar. |
| [03:40](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=220s) | **Elección de la escala temporal** | Normalmente se usa el tiempo calendario, pero en algunos casos conviene indexar el tiempo por edad u otra escala. |
| [04:10](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=250s) | **Covariables dependientes del tiempo en Cox** | Se explican las covariables medidas repetidamente en el tiempo (como la presión arterial), y cómo el modelo de Cox las incorpora usando el valor actual en cada risk set. |
| [05:12](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=312s) | **Riesgos proporcionales y otros métodos de supervivencia** | Se menciona la importancia de verificar el supuesto de riesgos proporcionales y que random forest, boosting y redes neuronales tienen sus propias formas de trabajar con datos de supervivencia, algunas sin ese supuesto. |
| [05:43](https://www.youtube.com/watch?v=rRYfWAsG4RI&t=343s) | **Software para análisis de supervivencia** | Se nombran los paquetes survival y glmnet en R, que cubren estos temas, y scikit-survival como opción en Python. |
