# Statistical Learning: 6.3 Backward stepwise selection

**STATS-PY — Statistical Learning with Python** · Clase 42 de 108 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=c5aI9cowjRI)

## Resumen

El video explica backward stepwise selection, un método de selección de predictores que parte del modelo con todos los predictores y los elimina de a uno hasta llegar al modelo solo con intercepto. Compara su costo computacional con best subset selection y muestra que no alcanza con RSS o R² para elegir entre modelos de distinto tamaño, porque miden error de entrenamiento y no error de test.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** backward stepwise selection, forward stepwise selection, best subset selection, mínimos cuadrados (least squares), RSS y R², error de entrenamiento vs. error de test, cross-validation, AIC, BIC y R² ajustado, cantidad de modelos: p²/2, condición n > p, selección de modelos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=c5aI9cowjRI) | **Backward stepwise como alternativa opuesta a forward** | Se presenta backward stepwise como una alternativa eficiente a best subset selection que funciona al revés que forward stepwise. |
| [00:33](https://www.youtube.com/watch?v=c5aI9cowjRI&t=33s) | **Procedimiento: de Mp a M0 eliminando predictores** | Se explica que se arranca con el modelo de mínimos cuadrados con los p predictores y en cada paso se quita el predictor menos útil hasta llegar a M0. |
| [01:40](https://www.youtube.com/watch?v=c5aI9cowjRI&t=100s) | **Elección del modelo final con validación** | Se indica que entre los modelos M0 a Mp se elige usando cross-validation, AIC, BIC o R² ajustado. |
| [02:11](https://www.youtube.com/watch?v=c5aI9cowjRI&t=131s) | **Cantidad de modelos evaluados: aproximadamente p²/2** | Se señala que backward considera alrededor de p² modelos, en realidad p²/2, y se deja como ejercicio para pensar por qué. |
| [02:44](https://www.youtube.com/watch?v=c5aI9cowjRI&t=164s) | **Sin garantía de óptimo, pero útil para test** | Se aclara que backward no garantiza el mejor modelo para cada tamaño, pero puede dar mejores resultados en test y es más eficiente. |
| [03:15](https://www.youtube.com/watch?v=c5aI9cowjRI&t=195s) | **Requisito: n mayor que p para backward** | Se explica que backward solo puede usarse cuando hay más observaciones que variables, porque el modelo completo necesita mínimos cuadrados definidos, mientras forward funciona también con p mayor que n. |
| [03:49](https://www.youtube.com/watch?v=c5aI9cowjRI&t=229s) | **El modelo completo siempre gana en RSS y R²** | Se muestra que RSS siempre baja y R² siempre sube al agregar predictores, así que comparar modelos con esas métricas siempre favorece al más grande. |
| [04:52](https://www.youtube.com/watch?v=c5aI9cowjRI&t=292s) | **Por qué el error de entrenamiento no sirve para elegir** | Se concluye que RSS y R² basados en error de entrenamiento no sirven para elegir modelos con distinto número de predictores, porque se necesita un modelo con bajo error de test. |
