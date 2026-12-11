# Lecture 17-erm for probabilistic classif.

**EE104 — Introduction to Machine Learning** · Clase 17 de 19 · 37 min · [Ver en YouTube](https://www.youtube.com/watch?v=qHGk2KU-_EI)

## Resumen

La clase explica cómo entrenar un clasificador probabilístico mediante ERM (regularized ERM), usando la cross entropy loss como pérdida y la average negative log-likelihood sobre datos de test como métrica de desempeño. Muestra cómo las funciones softmax y sigmoide convierten las salidas de un predictor lineal en distribuciones de probabilidad, y que la regresión logística ya era, en el fondo, un clasificador probabilístico. Cierra con ejemplos en dos y tres clases (dataset Iris) sobre la incertidumbre de las predicciones.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** ERM probabilístico, Cross entropy loss, Negative log-likelihood promedio, Logistic unembedding (softmax), Función sigmoide, Regresión logística, Logistic loss, Regularized ERM, Incertidumbre de predicción, Norma de Theta y pendiente de la probabilidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qHGk2KU-_EI) | **ERM para clasificación probabilística** | Se presenta el clasificador probabilístico G_Theta, que devuelve una distribución sobre el conjunto de targets, y la idea de elegir Theta por ERM o regularized ERM. |
| [01:09](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=69s) | **Predicciones distribucionales y función de pérdida** | Se analiza cómo comparar una distribución predicha p-hat con un target v, lo que exige una pérdida que opere sobre objetos de tipos distintos. |
| [02:47](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=167s) | **Cross entropy como negative log-likelihood** | Se define l_ce como el negative log de la probabilidad que p-hat asigna al target observado, y se muestra que su promedio coincide con la métrica de desempeño que interesa. |
| [08:54](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=534s) | **Interpretación de la cross entropy como sorpresa** | La pérdida es grande cuando el target es poco plausible bajo p-hat y pequeña cuando es probable, lo que se relaciona con conceptos como surprise y perplexity. |
| [10:02](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=602s) | **Unembedding de vectores a distribuciones con softmax** | Como un predictor lineal produce vectores que no son distribuciones, se introduce el logistic map o soft-argmax, que los convierte en probabilidades válidas. |
| [15:59](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=959s) | **ERM con unembedding logístico frente al caso determinístico** | Se compara el procedimiento ERM de clasificación determinística con el probabilístico, donde el unembedding pasa a estar dentro de la función de pérdida. |
| [18:45](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=1125s) | **Cross entropy con softmax equivale a logistic loss** | Al simplificar la cross entropy con el unembedding logístico se obtiene la logistic loss, por lo que la regresión logística ya estaba computando probabilidades. |
| [23:37](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=1417s) | **Clasificación booleana con función sigmoide** | Se usa una sola probabilidad y la función sigmoide para el caso de dos clases, y se verifica que la cross entropy se reduce a la Boolean logistic loss. |
| [30:14](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=1814s) | **Ejemplos de incertidumbre y norma de Theta** | Se muestran problemas de dos clases con distintos grados de solapamiento, y cómo la norma de Theta controla qué tan rápido cambia la probabilidad. |
| [34:02](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=2042s) | **Clasificación de tres clases en el dataset Iris** | Se compara la clasificación determinística con la probabilística en Iris, donde se ve una zona de alta incertidumbre entre las clases que se solapan. |
| [35:39](https://www.youtube.com/watch?v=qHGk2KU-_EI&t=2139s) | **Resumen: métrica, ERM y unembedding probabilístico** | Se recapitula que la average log-likelihood es la métrica de desempeño, que el ERM con cross entropy es el mismo que el de los métodos deterministas y que la diferencia está en usar sigma para predecir probabilidades en lugar del vecino más cercano. |
