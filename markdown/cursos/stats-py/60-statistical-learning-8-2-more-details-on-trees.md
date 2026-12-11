# Statistical Learning: 8.2 More details on Trees

**STATS-PY — Statistical Learning with Python** · Clase 60 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=JaoTOfTNOVk)

## Resumen

Clase del curso STATS-PY (Statistical Learning with Python) sobre árboles de regresión (CART). Explica cómo se predice con un árbol, cómo se hace la partición del espacio mediante splits secuenciales, por qué conviene crecer un árbol grande y luego podarlo, y cómo se elige el parámetro de complejidad alpha con cross-validation (cost complexity pruning) usando el dataset de baseball.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Árboles de regresión, Splits binarios y regiones, Predicción por media en nodos terminales, Función constante por partes (piecewise constant), Overfitting en árboles grandes, Cost complexity pruning (weakest link pruning), Parámetro de complejidad alpha, Cross-validation para elegir alpha, Trade-off bias-varianza, Suma de cuadrados residual (RSS), Dataset de baseball

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JaoTOfTNOVk) | **Predicción recorriendo el árbol** | Cómo se predice una observación de test bajando por el árbol hasta un nodo terminal y usando la media de entrenamiento de esa región. |
| [00:31](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=31s) | **Particiones por splits sucesivos en dos variables** | Ejemplo gráfico con X1 y X2 que muestra cómo los splits secuenciales y greedy generan cinco regiones rectangulares y una función constante por partes. |
| [03:07](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=187s) | **Tamaño del árbol: crecer grande y podar** | Por qué un árbol demasiado grande hace overfitting y uno detenido temprano puede ser miope, y por qué conviene crecer un árbol grande y luego podarlo para equilibrar bias y varianza. |
| [05:12](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=312s) | **Cost complexity pruning y función objetivo** | Se define la penalización por cantidad de nodos terminales con el parámetro alpha, análoga al lasso, y se elige el subárbol que minimiza el criterio. |
| [07:17](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=437s) | **Resumen del algoritmo de crecimiento y poda** | Pasos del algoritmo: árbol grande con regla de parada simple, poda, y selección de alpha por k-fold cross-validation. |
| [08:22](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=502s) | **Ejemplo con el dataset de baseball** | Se separa el dataset en entrenamiento y test, se construye el árbol grande en train y se usa six-fold cross-validation para estimar alpha. |
| [09:28](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=568s) | **Árbol completo antes de podar en baseball** | Se muestra el árbol grande de doce nodos terminales, donde los brazos largos corresponden a splits que reducen mucho la suma de cuadrados. |
| [10:31](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=631s) | **Curvas de error: CV, train y test vs tamaño** | Se compara el error de entrenamiento (que siempre baja) con el de cross-validation y el de test, que se minimizan alrededor de tres nodos terminales. |
| [11:37](https://www.youtube.com/watch?v=JaoTOfTNOVk&t=697s) | **Elección final del árbol de tres nodos** | Con base en la curva de cross-validation se elige el árbol de tres nodos mostrado al principio. |
