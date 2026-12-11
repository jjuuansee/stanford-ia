# NLP Methods and Metrics, Part 5: Data Organization

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 43 de 50 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=JJ5TE2_-_uM)

## Resumen

El video explica cómo organizar los datos para evaluar modelos: por qué NLP usa splits fijos de train/dev/test y qué problemas tienen. Después presenta cross-validation como alternativa para datasets chicos o sin particiones, comparando random splits con k-fold y sus trade-offs.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** train/dev/test split, test set bajo llave, hill climbing sobre el test set, datasets sin splits predefinidos, cross-validation, random splits, muestreo estratificado, intervalo de confianza en evaluaciones, k-fold cross-validation, optimización de hiperparámetros, varianza en la evaluación con datasets chicos, scikit-learn

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JJ5TE2_-_uM) | **Splits train/dev/test y uso del test set** | Se explica por qué NLP trabaja con splits fijos de train, dev y test, el acuerdo de usar el test set solo al final y el riesgo de hill climbing comunitario sobre él. |
| [01:43](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=103s) | **Datasets sin splits predefinidos** | Se muestra que datasets de otras disciplinas, como psicología, suelen venir sin particiones y que hay que usar los mismos splits en todos los experimentos para comparaciones robustas. |
| [02:14](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=134s) | **Imponer splits versus datasets chicos** | Imponer splits sirve en datasets grandes y reduce la optimización de hiperparámetros, pero en datasets chicos deja evaluaciones muy ruidosas, lo que motiva usar cross-validation. |
| [03:16](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=196s) | **Random splits: procedimiento y trade-offs** | Se describe repetir k veces el shuffle y el split train/test, agregar los scores con promedio o intervalos de confianza y usar splits estratificados, señalando como ventaja que k es independiente del tamaño de train y como desventaja que no todos los ejemplos se usan la misma cantidad de veces. |
| [04:51](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=291s) | **Recomendación de random splits con scikit-learn** | El profesor dice que los random splits son su opción preferida para datasets de tamaño razonable y recomienda usar las utilidades de scikit-learn para implementarlos. |
| [05:22](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=322s) | **K-fold cross-validation: procedimiento** | Se ilustra con tres folds disjuntos cómo cada fold cumple de forma rotativa el rol de test mientras los demás se usan para entrenar, cubriendo todas las combinaciones. |
| [05:55](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=355s) | **Trade-offs de k-fold: acoplamiento entre k y train** | Cada ejemplo aparece k-1 veces en train y una vez en test, pero el valor de k fija el porcentaje de train y test, lo que impide elegir cantidad de experimentos sin cambiar la proporción de datos. |
| [06:59](https://www.youtube.com/watch?v=JJ5TE2_-_uM&t=419s) | **Preferencia por random splits y cierre** | Se concluye que random splits es preferible casi siempre por la confusión que introduce k-fold, y se remite a scikit-learn para implementar k-fold con los protocolos deseados. |
