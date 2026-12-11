# Statistical Learning: 9.3 Feature Expansion and the SVM

**STATS-PY — Statistical Learning with Python** · Clase 68 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=02icdqOJsH4)

## Resumen

La clase explica cómo lograr fronteras de decisión no lineales en un support vector classifier mediante feature expansion, por ejemplo con polinomios. Después muestra por qué conviene usar productos internos y kernels, como el polinómico y el radial, que permiten trabajar en espacios de muy alta dimensión sin calcularlos explícitamente. Cierra con el rol del parámetro gamma en la suavidad de la frontera.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** feature expansion, support vector classifier, transformaciones polinómicas, frontera de decisión no lineal, producto interno, support vectors, sparsity en el espacio de datos, kernel trick, kernel polinómico, kernel radial, parámetro gamma, regularización implícita

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=02icdqOJsH4) | **Feature expansion con transformaciones polinómicas** | Se introduce la idea de agregar transformaciones como X1², X2² y X1·X2 para ganar separación en un espacio de mayor dimensión. |
| [01:06](https://www.youtube.com/watch?v=02icdqOJsH4&t=66s) | **Frontera no lineal al proyectar al espacio original** | Se muestra que un hiperplano lineal en el espacio expandido se vuelve no lineal al proyectarse de vuelta, con ejemplos de grado 2 y 3 y sus márgenes. |
| [03:43](https://www.youtube.com/watch?v=02icdqOJsH4&t=223s) | **Limitaciones de los polinomios en altas dimensiones** | Se explica que los polinomios de grado alto se vuelven inestables y costosos, lo que motiva un enfoque más controlado para introducir no linealidades. |
| [04:16](https://www.youtube.com/watch?v=02icdqOJsH4&t=256s) | **Productos internos y forma dual del clasificador** | Se muestra que el clasificador lineal puede escribirse con productos internos entre observaciones, y que los parámetros se estiman con la matriz de productos internos de n por n. |
| [06:22](https://www.youtube.com/watch?v=02icdqOJsH4&t=382s) | **Support vectors y sparsity en el espacio de datos** | Se identifican los support vectors como los puntos con alphas no nulos, y se señala que la sparsity ocurre sobre los datos y no sobre las features. |
| [08:26](https://www.youtube.com/watch?v=02icdqOJsH4&t=506s) | **Kernels como funciones de similitud** | Se explica que un kernel es una función bivariada que calcula productos internos, interpretables como medidas de similitud entre observaciones, sin necesidad de conocer el espacio de features. |
| [10:01](https://www.youtube.com/watch?v=02icdqOJsH4&t=601s) | **Kernel polinómico y su espacio implícito** | Se muestra que el kernel (x·x' + 1)^d calcula el producto interno en el espacio de polinomios de grado d sin visitar ese espacio, con un ejemplo para p = 2 y d = 2. |
| [11:35](https://www.youtube.com/watch?v=02icdqOJsH4&t=695s) | **Kernel radial y su espacio de dimensión infinita** | Se presenta el kernel radial, derivado de la distribución gaussiana, que calcula productos internos en un espacio de dimensión infinita y se aplica al ejemplo de las dos clases. |
| [13:08](https://www.youtube.com/watch?v=02icdqOJsH4&t=788s) | **Por qué no hay overfitting en dimensión infinita** | Se explica que los coeficientes del kernel achican fuertemente las dimensiones más onduladas, de modo que el modelo no sobreajusta aunque el espacio sea enorme. |
| [14:10](https://www.youtube.com/watch?v=02icdqOJsH4&t=850s) | **Parámetro gamma y suavidad de la frontera** | Se describe gamma como un parámetro de ajuste análogo a 1 sobre la desviación estándar de la gaussiana: gamma grande produce fronteras más onduladas y gamma chico, más suaves. |
