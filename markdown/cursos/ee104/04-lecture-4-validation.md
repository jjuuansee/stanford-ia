# Lecture 4 - validation

**EE104 — Introduction to Machine Learning** · Clase 4 de 19 · 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=N2lwsB1qfJw)

## Resumen

La clase introduce la validación como forma de evaluar predictores con métricas de error (MSE, RMSE, MAE) y de estimar si un modelo generaliza a datos no vistos. Presenta la división train/test, el sobreajuste con polinomios de grado creciente y la validación k-fold, y cierra con buenas prácticas para no filtrar información del conjunto de prueba.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** métrica de error (performance metric), MSE, RMSE y MAE, generalización, datos in-sample y out-of-sample, split train/test aleatorio, sobreajuste (overfitting), k-fold cross-validation, fuga de información (leakage), conjunto de validación vs. conjunto de prueba, reentrenamiento con todos los datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=N2lwsB1qfJw) | **Cómo evaluar y comparar distintos predictores** | Se plantea la necesidad de comparar predictores de distinto tipo mediante una métrica de error sobre los datos. |
| [02:15](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=135s) | **Métricas de error: MSE, RMSE, MAE y error fraccional** | Se definen la norma 2, el error cuadrático medio, su raíz, el error absoluto medio y el error fraccional, con sus unidades e interpretación. |
| [06:11](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=371s) | **Dependencia de la métrica y del dataset** | Un predictor puede ganar con una métrica y perder con otra, y los resultados solo valen para el dataset usado; las métricas son agnósticas al predictor. |
| [08:16](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=496s) | **Generalización: rendimiento en datos no vistos** | Se define generalización como buen desempeño sobre datos que no participaron en el aprendizaje, bajo supuestos probabilísticos como muestras de una misma distribución. |
| [10:31](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=631s) | **Datos in-sample y out-of-sample como métodos prácticos** | Se propone separar datos de entrenamiento y datos no vistos para comprobar en la práctica si un predictor generaliza o sobreajusta. |
| [11:41](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=701s) | **Ejemplo de millas recorridas con recta de ajuste** | Con 12 puntos se ajusta una recta por mínimos cuadrados y se verifica que los 14 puntos restantes quedan cerca, lo que sugiere generalización. |
| [14:28](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=868s) | **Validación out-of-sample con split aleatorio** | Se divide el dataset en entrenamiento y prueba (por ejemplo 80-20) de forma aleatoria para evitar sesgos por el orden de los datos, como día y noche en las fotos. |
| [18:16](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=1096s) | **Error de entrenamiento vs. error de prueba** | Se explica que importa sobre todo el error de prueba y que el 1-NN tiene error de entrenamiento nulo, por lo que ese valor no indica desempeño real. |
| [19:26](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=1166s) | **Interpretación de los cuatro casos de error** | Se analizan las combinaciones de error de entrenamiento y de prueba altos y bajos, identificando el buen generalizador, el sobreajuste y el mal desempeño general. |
| [22:03](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=1323s) | **Elegir entre predictores candidatos según error de prueba** | Se propone elegir el candidato con menor error de prueba, aunque a veces conviene aceptar un error algo mayor a cambio de un modelo más simple. |
| [23:06](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=1386s) | **Ejemplo 1D: kNN y polinomios de grado creciente** | Se comparan kNN con k=1, 2 y 3 y ajustes afines, cuadráticos y cúbicos, mostrando que el error de entrenamiento baja con la complejidad y el de prueba puede no hacerlo. |
| [28:32](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=1712s) | **Ajuste polinomial y sobreajuste por ruido** | Con 60 datos se muestra que el error de entrenamiento siempre baja al subir el grado, mientras que el de prueba sube en grados altos porque el modelo ajusta el ruido. |
| [36:32](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=2192s) | **Validación cruzada k-fold** | Se divide el dataset en k subconjuntos y se rota cuál se usa para prueba, obteniendo k errores y k predictores para medir media, desvío y estabilidad. |
| [39:24](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=2364s) | **Variabilidad de parámetros y repetición de splits aleatorios** | Se ilustra con datos sintéticos la estabilidad de los parámetros entre folds y se repite el split aleatorio mil veces para estimar la distribución del error de prueba. |
| [43:40](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=2620s) | **Fuga de información y split train/validación/test** | Se advierte que reusar el conjunto de prueba filtra información al entrenamiento, y se propone un conjunto de validación separado y un test reservado. |
| [46:22](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=2782s) | **Reentrenar el procedimiento con todos los datos** | Una vez validado el algoritmo, se lo vuelve a entrenar con todo el dataset, usando el hiperparámetro elegido, por ejemplo k=6 en kNN. |
| [47:25](https://www.youtube.com/watch?v=N2lwsB1qfJw&t=2845s) | **Cierre: de evaluar predictores a construirlos** | Se resume que ya se puede juzgar si un predictor es bueno y que el próximo paso del curso es aprender a construir predictores. |
