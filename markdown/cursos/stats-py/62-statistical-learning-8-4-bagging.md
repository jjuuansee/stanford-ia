# Statistical Learning: 8.4 Bagging

**STATS-PY — Statistical Learning with Python** · Clase 62 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=_cKAxjnInfA)

## Resumen

La clase presenta bagging (bootstrap aggregation), una técnica de Leo Breiman que promedia muchos árboles entrenados con muestras bootstrap para reducir la varianza sin podar los árboles. Después explica random forests, que decorrelaciona los árboles eligiendo predictores al azar en cada split, y muestra resultados en datos Heart y de expresión génica, junto con el error out-of-bag y la cantidad de árboles necesaria.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** bagging (bootstrap aggregation), muestras bootstrap con reemplazo, reducción de varianza por promedio, árboles sin poda (bajo sesgo), voto mayoritario en clasificación, error out-of-bag, validación cruzada leave-one-out, random forests, decorrelación entre árboles, selección aleatoria de m predictores (m ≈ √p), screening no supervisado de predictores, sobreajuste al agregar árboles

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_cKAxjnInfA) | **Bagging: idea de Breiman y bootstrap** | Se presenta bagging como un ensamble de árboles que usa bootstrap para mejorar el error de predicción, y se cuenta por qué una idea que parecía extraña resultó ser un gran avance. |
| [01:35](https://www.youtube.com/watch?v=_cKAxjnInfA&t=95s) | **Varianza de promedios de observaciones independientes** | Se recuerda que el promedio de n observaciones independientes con varianza sigma cuadrado tiene varianza sigma cuadrado sobre n, lo que motiva promediar modelos. |
| [02:06](https://www.youtube.com/watch?v=_cKAxjnInfA&t=126s) | **Bagging: bootstrap y promedio de árboles grandes** | Como no hay varios training sets, se crean pseudo training sets con bootstrap, se crece un árbol en cada uno sin podarlo y se promedian sus predicciones. |
| [03:40](https://www.youtube.com/watch?v=_cKAxjnInfA&t=220s) | **Árboles sin poda: bajo sesgo, varianza por promedio** | Podar reduce varianza pero agrega sesgo, así que Breiman propone usar árboles frondosos de bajo sesgo y bajar la varianza con el promedio. |
| [04:11](https://www.youtube.com/watch?v=_cKAxjnInfA&t=251s) | **Bagging en clasificación con voto mayoritario** | Para clasificar, cada árbol vota una clase y se elige la más votada entre los B árboles, por ejemplo 150 contra 50. |
| [04:42](https://www.youtube.com/watch?v=_cKAxjnInfA&t=282s) | **Resultados de bagging en el dataset Heart** | Se muestra el error de test en función del número de árboles, comparándolo con un único árbol, con una mejora de alrededor de 1 punto porcentual. |
| [05:43](https://www.youtube.com/watch?v=_cKAxjnInfA&t=343s) | **Out-of-bag como validación cruzada sin costo** | Cada bootstrap deja afuera cerca de un tercio de las observaciones, y promediando solo los árboles que no la usaron se obtiene un error estimado tipo leave-one-out. |
| [07:16](https://www.youtube.com/watch?v=_cKAxjnInfA&t=436s) | **Random forests: decorrelacionar los árboles** | Como el error del promedio baja cuando los árboles están menos correlacionados, en cada split se consideran solo m predictores elegidos al azar, con m cerca de la raíz de p. |
| [09:20](https://www.youtube.com/watch?v=_cKAxjnInfA&t=560s) | **Random forest frente a bagging en Heart** | Se muestra que random forest mejora el error de test entre 1 y 2 puntos respecto de bagging, y que su estimación out-of-bag también mejora. |
| [09:52](https://www.youtube.com/watch?v=_cKAxjnInfA&t=592s) | **Datos de expresión génica: 349 pacientes, 15 clases** | Se presenta un ejemplo de alta dimensión con 4.718 genes para predecir el tipo de cáncer, donde la clase normal es una más entre 15. |
| [10:54](https://www.youtube.com/watch?v=_cKAxjnInfA&t=654s) | **Screening no supervisado de genes: ¿es trampa?** | Se reduce a 500 genes eligiendo los de mayor varianza sin usar la clase, lo que no sesga el resultado porque el screening es no supervisado. |
| [11:26](https://www.youtube.com/watch?v=_cKAxjnInfA&t=686s) | **Diseño del experimento con distintos valores de m** | Se divide en train y test, se ajusta random forest en train para tres valores de m y se compara con bagging, que equivale a m igual a p. |
| [12:01](https://www.youtube.com/watch?v=_cKAxjnInfA&t=721s) | **Resultados en expresión génica: árbol único vs. forest** | Un árbol único tiene error de 50 a 60 por ciento, el error baja rápido con random forest y se estabiliza hacia los 100 árboles, con una mejora de 3 a 4 puntos sobre bagging. |
| [13:04](https://www.youtube.com/watch?v=_cKAxjnInfA&t=784s) | **Cantidad de árboles y sobreajuste** | Agregar árboles nunca produce sobreajuste, solo reduce la varianza hasta estabilizarse, así que el error out-of-bag sirve para decidir cuándo parar. |
