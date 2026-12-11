# Data Organization

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 57 de 63 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=1yLUN57_c1E)

## Resumen

Christopher Potts explica cómo organizar datasets para evaluar sistemas de NLP. Repasa el split clásico train/dev/test y sus riesgos, como el sobreajuste implícito a los mismos conjuntos de test a lo largo del tiempo. Luego compara dos variantes de cross-validation, random splits y K-folds, con sus ventajas, desventajas y herramientas de scikit-learn.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** train/dev/test split, test set como honor system, sobreajuste a benchmarks, comparación justa (apples-to-apples), hyperparameter optimization, cross-validation, random splits, stratified splits, K-folds cross-validation, trade-off tamaño de train/test, scikit-learn model_selection

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1yLUN57_c1E) | **Introducción y objetivo de la clase** | Potts presenta la parte 4 de la serie sobre métodos y métricas, centrada en cómo organizar datasets para evaluar en NLP. |
| [00:36](https://www.youtube.com/watch?v=1yLUN57_c1E&t=36s) | **Split clásico train/dev/test y sus límites** | Se explica el formato train/dev/test, que requiere datasets grandes porque los splits de dev y test no sirven para entrenar. |
| [01:08](https://www.youtube.com/watch?v=1yLUN57_c1E&t=68s) | **Reglas del test set y honor system** | El test set se usa una sola vez al final del desarrollo, con reporte único, lo que permite estimar la generalización real. |
| [01:41](https://www.youtube.com/watch?v=1yLUN57_c1E&t=101s) | **Sobreajuste implícito a dev y test sets** | Al reutilizar los mismos conjuntos a lo largo de los años, el progreso en benchmarks puede deberse a lecciones implícitas sobre el test set y no al progreso real de la tarea. |
| [02:12](https://www.youtube.com/watch?v=1yLUN57_c1E&t=132s) | **Datasets sin split y comparaciones justas** | Cuando un dataset no trae split predefinido, hay que usar el mismo régimen de evaluación para comparar modelos de forma válida, sobre todo en datasets chicos. |
| [03:15](https://www.youtube.com/watch?v=1yLUN57_c1E&t=195s) | **Imponer un split al inicio del proyecto** | Fijar un split desde el comienzo simplifica el setup experimental y reduce la necesidad de hyperparameter optimization, siempre que el dataset sea grande. |
| [03:46](https://www.youtube.com/watch?v=1yLUN57_c1E&t=226s) | **Cuándo pasar a cross-validation** | En datasets chicos, un split fijo deja poco dato y el rendimiento varía mucho, por lo que conviene usar cross-validation y promediar los resultados. |
| [04:18](https://www.youtube.com/watch?v=1yLUN57_c1E&t=258s) | **Dos variantes de cross-validation** | Se introduce la idea de particionar el dataset varias veces y promediar las métricas para obtener un resumen confiable del desempeño. |
| [04:49](https://www.youtube.com/watch?v=1yLUN57_c1E&t=289s) | **Random splits y estratificación** | Se describe repetir k veces mezclar y dividir el dataset en train y test, y en general estratificar para mantener la distribución de clases. |
| [05:22](https://www.youtube.com/watch?v=1yLUN57_c1E&t=322s) | **Splits no estratificados para stress test** | Puede tener sentido usar distribuciones distintas entre train y test, por ejemplo balanceadas o sesgadas, para forzar al sistema en una hipótesis concreta. |
| [05:52](https://www.youtube.com/watch?v=1yLUN57_c1E&t=352s) | **Ventajas y desventajas de random splits** | La proporción train/test es independiente del número de splits, pero no hay garantía de que cada ejemplo se use la misma cantidad de veces, lo que puede afectar datasets chicos. |
| [06:56](https://www.youtube.com/watch?v=1yLUN57_c1E&t=416s) | **Herramientas de scikit-learn para random splits** | Se mencionan ShuffleSplit, StratifiedShuffleSplit y train_test_split del paquete model_selection para generar splits de forma flexible. |
| [07:27](https://www.youtube.com/watch?v=1yLUN57_c1E&t=447s) | **K-folds cross-validation: procedimiento** | Con tres folds se hacen tres experimentos, usando cada fold como test una vez y los otros dos como train. |
| [07:59](https://www.youtube.com/watch?v=1yLUN57_c1E&t=479s) | **Ventajas y límites de K-folds** | Cada ejemplo aparece exactamente k-1 veces en train y una vez en test, pero el valor de K fija la proporción train/test, algo que puede ser inflexible. |
| [09:01](https://www.youtube.com/watch?v=1yLUN57_c1E&t=541s) | **Comparación final y herramientas de K-folds** | Se contrasta la independencia de los random splits con la rigidez de K-folds y se listan KFold, StratifiedKFold y cross_val_score en scikit-learn. |
