# Statistical Learning: 5.Py Cross-Validation

**STATS-PY — Statistical Learning with Python** · Clase 38 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=oYzo95sFoSY)

## Resumen

El video es la lab de validación de modelos del capítulo 5 de Statistical Learning con Python. Compara el validation set con cross-validation (LOOCV y K-fold) usando regresión lineal por mínimos cuadrados sobre el dataset Auto. Muestra cómo elegir el grado del polinomio y por qué la estimación del error depende del split.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** validation set, train/test split, cross-validation, LOOCV, K-fold cross-validation, MSE, selección del grado del polinomio, variabilidad según el random seed, scikit-learn cross_validate, wrapper sklearn_sm de statsmodels, shuffle y random_state

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=oYzo95sFoSY) | **Introducción a la validación de modelos** | Se presenta el objetivo de validar modelos entrenando en datos separados y evaluando en datos de validación o test que no participaron del entrenamiento. |
| [00:32](https://www.youtube.com/watch?v=oYzo95sFoSY&t=32s) | **API uniforme de scikit-learn y los imports** | Se explica que scikit-learn permite validar distintos estimadores casi con el mismo código y se revisan los imports clave como KFold, cross_validate y el wrapper de ISLP. |
| [02:04](https://www.youtube.com/watch?v=oYzo95sFoSY&t=124s) | **Validation set con regresión lineal en Auto** | Se parte el dataset Auto en dos mitades de 196 datos, se ajusta mínimos cuadrados con horsepower y se obtiene un MSE de 23.62 en validación. |
| [03:10](https://www.youtube.com/watch?v=oYzo95sFoSY&t=190s) | **Elegir el grado del polinomio con validation** | Se usa un loop con una función auxiliar para calcular el MSE en validación para distintos grados de horsepower, viendo mejora fuerte del lineal al cuadrático y poca o ninguna mejora después. |
| [04:16](https://www.youtube.com/watch?v=oYzo95sFoSY&t=256s) | **Variabilidad del resultado según el random seed** | Cambiar la semilla produce otra partición 50/50 y el MSE lineal pasa de 23.6 a 20.7, lo que muestra que el resultado depende del split. |
| [05:20](https://www.youtube.com/watch?v=oYzo95sFoSY&t=320s) | **Limitaciones del validation set y motivación de CV** | Se discute que usar solo la mitad de los datos para entrenar es un mal aprovechamiento, y que LOOCV entrena con 391 datos y reduce la variabilidad entre splits. |
| [06:22](https://www.youtube.com/watch?v=oYzo95sFoSY&t=382s) | **Primer cross-validate con regresión lineal** | Se usa sklearn_sm para envolver OLS de statsmodels y cross_validate para validar el modelo lineal con horsepower. |
| [06:53](https://www.youtube.com/watch?v=oYzo95sFoSY&t=413s) | **Leave-one-out cross-validation con cv igual a n** | Se pasa cv igual al número de filas, lo que equivale a LOOCV, ajustando el modelo n veces con n menos 1 datos cada vez. |
| [07:57](https://www.youtube.com/watch?v=oYzo95sFoSY&t=477s) | **10-fold cross-validation con KFold y shuffle** | Se define KFold con 10 splits, shuffle=True y random_state=0, de modo que cada ajuste usa alrededor del 90% de los datos. |
| [08:59](https://www.youtube.com/watch?v=oYzo95sFoSY&t=539s) | **Estimación por grado de polinomio con 10-fold** | Se corre un loop de cross-validation para polinomios hasta grado 5 y se observa el mismo patrón: no hay mejora más allá del cuadrático. |
| [09:32](https://www.youtube.com/watch?v=oYzo95sFoSY&t=572s) | **Cierre y tarea: ShuffleSplit para test y train** | Se menciona que el enfoque train/test también puede hacerse con ShuffleSplit en lugar de KFold, y se deja como ejercicio para hacer offline. |
