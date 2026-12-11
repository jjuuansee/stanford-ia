# Statistical Learning: 6.R.2 Forward Stepwise Regression

**STATS-R — Statistical Learning with R** · Clase 45 de 104 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=XiCXmecCMB4)

## Resumen

El video introduce forward stepwise selection como alternativa greedy a best subset selection, que produce una secuencia anidada de modelos. Luego compara los modelos con Cp, separa los datos en entrenamiento y validación para medir el error de predicción, e implementa en R una función predict para objetos regsubsets.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Forward stepwise selection, Best subset selection, Algoritmo greedy, Secuencia anidada de modelos, Cp (estadístico de Mallows), Validation set, Partición train/validación (2/3 y 1/3), RSS y RMSE, regsubsets (method = forward), model.matrix, predict.regsubsets (función propia)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XiCXmecCMB4) | **Forward stepwise como algoritmo greedy anidado** | Se contrasta forward stepwise, que agrega en cada paso la variable que más mejora el ajuste, con best subset, que evalúa todos los subconjuntos. |
| [00:30](https://www.youtube.com/watch?v=XiCXmecCMB4&t=30s) | **Ajuste forward con regsubsets sobre 19 variables** | Se usa regsubsets con method = forward para ajustar los 19 tamaños de modelo y se verifica que cada modelo contiene al anterior más una variable. |
| [01:33](https://www.youtube.com/watch?v=XiCXmecCMB4&t=93s) | **Gráfico de Cp y comparación con best subset** | Se grafica el Cp de los modelos forward y se compara con el patrón obtenido en best subset, que muestra un grupo estable de variables en la zona de Cp bajo. |
| [02:06](https://www.youtube.com/watch?v=XiCXmecCMB4&t=126s) | **Motivación para usar un validation set** | Se plantea seleccionar modelos con un conjunto de validación en lugar de Cp, adjusted R² o BIC. |
| [02:36](https://www.youtube.com/watch?v=XiCXmecCMB4&t=156s) | **Partición de 263 observaciones en 2/3 y 1/3** | Se decide usar aproximadamente 180 observaciones para entrenamiento y el resto para validación, fijando una semilla para reproducibilidad. |
| [03:08](https://www.youtube.com/watch?v=XiCXmecCMB4&t=188s) | **Muestreo aleatorio de índices con sample** | Se genera la secuencia 1 a 263 con seq y se extraen 180 índices sin reemplazo con sample para definir el conjunto de entrenamiento. |
| [04:09](https://www.youtube.com/watch?v=XiCXmecCMB4&t=249s) | **Ajuste forward sobre el conjunto de entrenamiento** | Se vuelve a correr regsubsets con method = forward usando solo las filas indexadas por train. |
| [04:40](https://www.youtube.com/watch?v=XiCXmecCMB4&t=280s) | **Matriz de diseño de validación con índice negativo** | Se arma la matriz x de validación con model.matrix usando la fórmula salary ~ ., indexando con -train para tomar las observaciones restantes. |
| [05:45](https://www.youtube.com/watch?v=XiCXmecCMB4&t=345s) | **Predicción manual para cada tamaño de modelo** | Como regsubsets no tiene método predict, se recorren los tamaños con coef, se seleccionan las columnas correspondientes y se multiplica por los coeficientes. |
| [06:53](https://www.youtube.com/watch?v=XiCXmecCMB4&t=413s) | **Cálculo y lectura del error de validación** | Se calcula el MSE de validación para cada tamaño, se grafica el RMSE y se observa que el mínimo está cerca de 5 variables, con cierto ruido por el tamaño del conjunto. |
| [07:55](https://www.youtube.com/watch?v=XiCXmecCMB4&t=475s) | **RSS de entrenamiento monótono y leyenda del gráfico** | Se superpone el RSS de entrenamiento, que decrece siempre por construcción de forward stepwise, y se agrega una leyenda con PCH 19 para mejorar la visualización. |
| [08:57](https://www.youtube.com/watch?v=XiCXmecCMB4&t=537s) | **Necesidad de una función predict para regsubsets** | Se explica que escribir código repetitivo a mano conviene encapsularlo en una función, y que la predicción para regsubsets se necesitará en la siguiente sesión. |
| [09:28](https://www.youtube.com/watch?v=XiCXmecCMB4&t=568s) | **Definición de predict.regsubsets paso a paso** | Se escribe el método predict.regsubsets usando el componente call y la fórmula guardada en el objeto, se construye la model.matrix, se extraen los coeficientes del tamaño pedido y se multiplica, dejando la función lista para cross-validation. |
