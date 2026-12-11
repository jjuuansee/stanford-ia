# Lecture 3 - predictors

**EE104 — Introduction to Machine Learning** · Clase 3 de 19 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=8EfqiUVBI9s)

## Resumen

La clase introduce los predictores en machine learning como funciones que estiman una salida y a partir de una entrada x, con features obtenidas mediante un mapeo de embedding. Recorre predictores no paramétricos (vecino más cercano, k-NN y su versión suave), predictores lineales y polinomiales, árboles de decisión y redes neuronales feed-forward, y cierra con la idea de parametrizar el predictor para entrenarlo sobre los datos.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Ajuste de datos: y ≈ f(x), Feature map (embedding) Phi y Psi, Feature constante y offset (bias), Predictor g(x) y predicción y-hat, Predictor parametrizado g(x; Theta), Vecino más cercano (nearest neighbor), Regiones de Voronoi, k-nearest neighbors y promedio, Soft nearest neighbor con pesos y rho, Predictor lineal y desigualdad de Cauchy-Schwarz, Árboles de decisión (predictores constantes por tramos), Red neuronal feed-forward, capas y activaciones (ReLU)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8EfqiUVBI9s) | **Ajuste de datos: relación entre x e y** | Se plantea el problema de ajustar y ≈ f(x), con x como variable independiente, y como target o label, y la posibilidad de relaciones ruidosas o probabilísticas. |
| [02:11](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=131s) | **Features y mapeo de embedding** | Se explica que x suele ser un vector de features construido a partir de datos crudos (documentos, pacientes, clientes) mediante una función Phi, con la primera componente constante igual a 1. |
| [06:02](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=362s) | **Dataset de pares y conocimiento previo sobre f** | Se definen los n pares de datos (x_i, y_i) y se discuten restricciones a priori sobre f, como suavidad o no negatividad, que el modelo debería respetar. |
| [08:18](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=498s) | **Predictor, predicción con datos nuevos y generalización** | Se define el predictor g que estima y-hat a partir de x, se muestra cómo predecir sobre un u nuevo aplicando Phi y la inversa de Psi, y se remarca que el objetivo es buen desempeño en datos no vistos. |
| [11:04](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=664s) | **Predictores parametrizados y regresión lineal** | Se introduce el predictor g(x; Theta), el entrenamiento o tuning como elección de Theta, y la regresión lineal ajustada por mínimos cuadrados. |
| [13:49](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=829s) | **Predictor de vecino más cercano (1D)** | Se describe el predictor que devuelve el y del x_i más cercano, sin entrenamiento, y se muestra su forma como función constante por tramos con discontinuidades a mitad de camino entre puntos. |
| [18:20](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=1100s) | **Regiones de Voronoi en el caso multidimensional** | Se extiende el predictor a más dimensiones, mostrando que cada dato define una región poliédrica (Voronoi) donde la predicción es constante. |
| [21:27](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=1287s) | **Predictor k vecinos más cercanos y promedio** | Se generaliza el predictor tomando los k vecinos más cercanos y promediando sus y, lo que suaviza el ruido en los datos. |
| [23:01](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=1381s) | **Implementación en Julia del k-NN** | Se recorre el código que calcula distancias al cuadrado, ordena los índices con sortperm, selecciona los k más cercanos y promedia sus targets, con la idea de que el código refleje la matemática. |
| [27:25](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=1645s) | **Regiones de k-NN con k=2 y suavizado** | Se muestra que con k=2 las regiones se asocian a pares de datos, hay más regiones y la función resultante es más plana y menos variable. |
| [29:32](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=1772s) | **Soft nearest neighbor con pesos dependientes de x** | Se presenta una versión suave del vecino más cercano que promedia los y con pesos exponenciales controlados por el parámetro rho, que se reduce al vecino más cercano cuando rho es chico. |
| [33:49](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=2029s) | **Predictores lineales y sensibilidad a Theta** | Se define g(x) = Theta^T x, se interpreta cada Theta_i como el efecto de x_i sobre y-hat y se demuestra con Cauchy-Schwarz que Theta pequeño hace al predictor insensible a cambios en x. |
| [39:20](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=2360s) | **Término constante (offset) y predictores polinomiales** | Se explica que fijar la primera feature en 1 agrega un término constante o bias al predictor lineal, y que un embedding polinomial permite obtener un ajuste no lineal en u usando un predictor lineal en x. |
| [42:39](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=2559s) | **Árboles de decisión como predictores por tramos** | Se describe un predictor de árbol booleano con condiciones en las componentes de x en los nodos internos y valores constantes en las hojas, y se muestra cómo construir el árbol para un caso unidimensional. |
| [46:55](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=2815s) | **Redes neuronales feed-forward: composición, capas y activaciones** | Se presenta la red como composición de funciones g_1, g_2, g_3 con activaciones intermedias z_i, cada capa siendo una función afín seguida de una activación elemento a elemento, con ejemplos como ReLU y sigmoide, y el diagrama de la red de tres capas con sus dimensiones y pesos. |
| [1:00:04](https://www.youtube.com/watch?v=8EfqiUVBI9s&t=3604s) | **Resumen: predictores, parámetros y entrenamiento** | Se resume que un predictor es una función de R^d a R^m con forma fija y parámetros Theta que se eligen para ajustar los datos, y que el entrenamiento se verá más adelante. |
