# Lecture 10 - non quadratic regularizers

**EE104 — Introduction to Machine Learning** · Clase 10 de 19 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=7BWI-58W42E)

## Resumen

La clase explica la regularización como forma de reducir la sensibilidad del predictor y mejorar la generalización, comparando la penalización cuadrática (ridge) con la penalización L1 (lasso). Muestra por qué L1 produce coeficientes exactamente cero y sirve para seleccionar features, y cierra con regularizadores no cuadráticos como L1/2 y la restricción de no negatividad, con la recomendación de elegir el regularizador por validación.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Regularización, Regularized empirical risk minimization, Ridge regression (regularizador L2), Lasso regression (regularizador L1), Sensibilidad worst-case a perturbaciones, Sparsidad y selección de features, Regularization path, Regularizador no negativo, Penalidad L1/2 (no convexa), Non-negative least squares, Hiperparámetro lambda y validación, Término de offset sin regularizar

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7BWI-58W42E) | **Regularización como control de sensibilidad** | Se presenta la idea de regularizar para que el predictor no sea muy sensible a cambios en x y generalice mejor, y su interpretación bayesiana como prior sobre theta. |
| [02:49](https://www.youtube.com/watch?v=7BWI-58W42E&t=169s) | **Penalidades separables: cuadrática, L1 y no negativa** | Se define la regularized ERM con lambda y penalidades q aplicadas componente a componente, con ejemplos de suma de cuadrados, valor absoluto y restricción no negativa. |
| [06:41](https://www.youtube.com/watch?v=7BWI-58W42E&t=401s) | **Sensibilidad worst-case y justificación de la norma L2** | Usando Cauchy-Schwarz sobre una bola L2 de perturbaciones, se muestra que la sensibilidad máxima del predictor lineal es epsilon por la norma 2 de theta. |
| [12:09](https://www.youtube.com/watch?v=7BWI-58W42E&t=729s) | **Perturbaciones en caja L-infinity y justificación de L1** | Con perturbaciones acotadas componente a componente, la máxima variación de la predicción es epsilon por la norma 1 de theta, lo que justifica el regularizador L1. |
| [16:31](https://www.youtube.com/watch?v=7BWI-58W42E&t=991s) | **Elegir regularizador por validación** | Se aclara que el análisis de perturbaciones no dice qué regularizador usar en cada problema, y que la forma práctica es probar ambos y comparar el error en test. |
| [18:09](https://www.youtube.com/watch?v=7BWI-58W42E&t=1089s) | **Ridge vs. lasso: solución cerrada frente a optimización convexa** | Ridge con pérdida cuadrática tiene solución analítica tipo mínimos cuadrados, mientras que lasso requiere optimización numérica convexa que converge al óptimo global. |
| [20:16](https://www.youtube.com/watch?v=7BWI-58W42E&t=1216s) | **Offset sin regularizar** | Cuando hay una feature constante, el coeficiente del offset no se regulariza porque no contribuye a la sensibilidad, y las penalidades se aplican solo desde theta_2 en adelante. |
| [21:59](https://www.youtube.com/watch?v=7BWI-58W42E&t=1319s) | **Sparsidad, interpretabilidad y selección de features** | Un predictor sparse usa pocas features, lo que lo hace más simple de interpretar y más barato de ejecutar, y ayuda cuando hay features irrelevantes que el entrenamiento usaría por ruido. |
| [26:22](https://www.youtube.com/watch?v=7BWI-58W42E&t=1582s) | **Por qué L1 produce coeficientes exactamente cero** | La penalidad cuadrática pierde incentivo a reducir theta cuando ya es chico, mientras que el valor absoluto mantiene el empuje hasta llegar exactamente a cero. |
| [28:33](https://www.youtube.com/watch?v=7BWI-58W42E&t=1713s) | **Regularization paths de ridge y lasso** | Se comparan las curvas de pérdida de entrenamiento y test y las trayectorias de los coeficientes en ridge y lasso, mostrando que lasso anula features una por una y tiene un mínimo de test más marcado. |
| [33:03](https://www.youtube.com/watch?v=7BWI-58W42E&t=1983s) | **Experimento: 200 features, selección y reentrenamiento** | Lasso deja 35 coeficientes no nulos de 200 y, al reentrenar con 7 features seleccionadas, ridge y lasso dan un test loss similar. |
| [37:00](https://www.youtube.com/watch?v=7BWI-58W42E&t=2220s) | **Penalidad L1/2: sparsidad más fuerte y no convexidad** | Se introduce una penalidad con raíz cuadrada que induce sparsidad aún más fuerte, pero no es una norma ni es convexa, por lo que los algoritmos pueden funcionar peor. |
| [40:43](https://www.youtube.com/watch?v=7BWI-58W42E&t=2443s) | **Regularizador no negativo y non-negative least squares** | Se impone theta_i mayor o igual a cero con una penalidad infinita para valores negativos, y se muestra que el predictor resultante es por tramos, no decreciente y convexo. |
| [46:00](https://www.youtube.com/watch?v=7BWI-58W42E&t=2760s) | **Truncar la solución de mínimos cuadrados falla** | Poner en cero los coeficientes negativos de la solución de mínimos cuadrados sin restricción da un ajuste muy malo, con pérdida 15 frente a 0.59 del ajuste regularizado. |
| [48:12](https://www.youtube.com/watch?v=7BWI-58W42E&t=2892s) | **Cierre: validar lambda y cuándo conviene lasso** | Se resume que hay que elegir lambda y regularizador por validación, que lasso ayuda cuando hay features irrelevantes y que no se puede determinar a priori cuál usar. |
