# Statistical Learning: 3.Py Multiple Linear Regression Package

**STATS-PY — Statistical Learning with Python** · Clase 19 de 108 · 2 min · [Ver en YouTube](https://www.youtube.com/watch?v=pGOr3HZhUZQ)

## Resumen

El video explica la regresión lineal múltiple con dos predictores (age y lstat) para estimar el valor mediano de las viviendas en distritos censales. Muestra cómo armar la matriz de diseño con fit_transform, cómo incluir todas las features menos la respuesta y cómo excluir una variable del modelo.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Regresión lineal múltiple, Matriz de diseño, fit_transform, ModelSpec, statsmodels, Coeficientes y errores estándar, Variable de respuesta (median value), Selección de features con drop

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pGOr3HZhUZQ) | **fit_transform como atajo de fit y transform** | Se presenta la regresión múltiple con age y lstat y se explica que fit_transform llama fit y luego transform en un solo paso. |
| [00:30](https://www.youtube.com/watch?v=pGOr3HZhUZQ&t=30s) | **Matriz de diseño y resumen con statsmodels** | Se compara armar la matriz de diseño en un paso contra hacerlo en varios, y se usa el objeto de statsmodels para obtener la tabla de resultados con los efectos de lstat y age. |
| [01:32](https://www.youtube.com/watch?v=pGOr3HZhUZQ&t=92s) | **Usar todas las features menos la respuesta** | Se usan las columnas de Boston excluyendo median value para pasar todos los predictores al ModelSpec sin escribir sus nombres a mano. |
| [02:04](https://www.youtube.com/watch?v=pGOr3HZhUZQ&t=124s) | **Excluir age del conjunto de predictores** | Se elimina age de la lista de columnas para ajustar el modelo sin esa variable, quedando una fila menos en la matriz de diseño. |
