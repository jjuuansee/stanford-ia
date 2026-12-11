# Lecture 8 - Kernel Methods & Support Vector Machine

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 8 de 23 · 1 h 55 min · [Ver en YouTube](https://www.youtube.com/watch?v=p61QzJakQxg)

## Resumen

La clase repasa brevemente los modelos generativos vistos antes (GDA y naive Bayes) y luego introduce los kernel methods: cómo extender modelos lineales a hipótesis no lineales mediante feature maps y cómo evitar el costo de trabajar en espacios de muy alta dimensión. Cierra con una introducción a las Support Vector Machines, el concepto de margen, la formulación con hinge loss y su versión dual con vectores de soporte.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Modelos generativos (GDA y naive Bayes), Laplace smoothing, Feature maps, Kernel trick, Matriz de kernel, Representación de theta como combinación lineal de features, Kernel gaussiano, Teorema de Mercer, Margen funcional vs. geométrico, Hinge loss, Formulación dual del SVM, Vectores de soporte

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=p61QzJakQxg) | **Repaso de modelos generativos: GDA y naive Bayes** | Se recuerdan la likelihood conjunta, la regla de Bayes, las suposiciones de GDA y naive Bayes (Bernoulli y multinomial) y el suavizado de Laplace. |
| [06:28](https://www.youtube.com/watch?v=p61QzJakQxg&t=388s) | **Generativos vs. regresión logística y sample efficiency** | Se discute cuándo conviene GDA frente a regresión logística según si se cumplen las suposiciones de distribución y la forma logística del posterior. |
| [08:06](https://www.youtube.com/watch?v=p61QzJakQxg&t=486s) | **Límites de los modelos lineales y motivación de feature maps** | Se muestra cómo agregar términos polinomiales permite obtener fronteras no lineales en regresión y clasificación, y surge la pregunta de cuántas dimensiones usar. |
| [11:18](https://www.youtube.com/watch?v=p61QzJakQxg&t=678s) | **Descenso por gradiente con feature maps en regresión lineal** | Se define la terminología (atributos y features) y se escribe la regla de actualización de gradient descent reemplazando x por phi(x), analizando el costo computacional de espacios de alta dimensión. |
| [17:23](https://www.youtube.com/watch?v=p61QzJakQxg&t=1043s) | **Prueba por inducción: theta como combinación lineal de features** | Partiendo de theta0 = 0 se demuestra por inducción que todos los theta de gradient descent se pueden escribir como combinación lineal de los phi(x_i). |
| [29:48](https://www.youtube.com/watch?v=p61QzJakQxg&t=1788s) | **Reformulación en coeficientes beta y precálculo de productos** | Se reescribe la actualización en términos de los betas, se corrigen detalles de sumatorias y se observa que los productos internos entre ejemplos pueden precalcularse. |
| [36:49](https://www.youtube.com/watch?v=p61QzJakQxg&t=2209s) | **Definición de kernel como producto interno en feature space** | Se define k(x,z) como el producto interno de phi(x) y phi(z), mostrando que el espacio de entrada no es necesariamente R^d (puede ser strings o grafos). |
| [38:30](https://www.youtube.com/watch?v=p61QzJakQxg&t=2310s) | **Kernel polinomial: equivalencia y ahorro computacional** | Se muestra que el kernel 1 + <x,z> + <x,z>^2 + <x,z>^3 equivale a un producto interno de monomios, reduciendo el costo de O(d^3) a O(d). |
| [45:28](https://www.youtube.com/watch?v=p61QzJakQxg&t=2728s) | **Regresión lineal kernelizada: algoritmo** | Se arma el algoritmo que precalcula la matriz de kernel K y actualiza los betas en forma iterativa, en versión por ejemplo y vectorizada. |
| [50:21](https://www.youtube.com/watch?v=p61QzJakQxg&t=3021s) | **Predicción con kernels y necesidad de guardar ejemplos** | En entrenamiento y predicción no aparece phi(x), pero hay que guardar los ejemplos de entrenamiento, lo que limita la escalabilidad frente a betas dispersos como en SVM. |
| [1:06:54](https://www.youtube.com/watch?v=p61QzJakQxg&t=4014s) | **Kernel trick aplicado a otros algoritmos** | Se explica que el kernelización sirve para modelos lineales generalizados, generativos o discriminativos, supervisados o no supervisados. |
| [1:08:54](https://www.youtube.com/watch?v=p61QzJakQxg&t=4134s) | **Ejemplos de kernels y kernels como medidas de similitud** | Se presentan kernels de ejemplo (polinomiales) y el kernel gaussiano, interpretado como medida de similitud entre ejemplos. |
| [1:18:57](https://www.youtube.com/watch?v=p61QzJakQxg&t=4737s) | **Condiciones para ser kernel: simetría, PSD y Mercer** | Se enuncian las condiciones necesarias (simetría y matriz de kernel semidefinida positiva) y el teorema de Mercer como condición necesaria y suficiente, con intuiciones desde álgebra funcional. |
| [1:31:56](https://www.youtube.com/watch?v=p61QzJakQxg&t=5516s) | **Motivación de SVM: hiperplano separador y margen** | Se presenta el SVM como clasificador discriminativo que busca el hiperplano con mayor margen, usando etiquetas +1 y -1. |
| [1:42:12](https://www.youtube.com/watch?v=p61QzJakQxg&t=6132s) | **Margen funcional vs. geométrico y hinge loss** | Se explica por qué el margen funcional puede manipularse escalando w y b, cómo el margen geométrico lo corrige y cómo la hinge loss penaliza márgenes menores a 1. |
| [1:49:27](https://www.youtube.com/watch?v=p61QzJakQxg&t=6567s) | **Formulación primal convexa y dual del SVM** | Se presenta la formulación convexa con variables de holgura y su problema dual, donde aparecen productos internos entre pares de ejemplos y el kernel puede reemplazarlos. |
| [1:53:30](https://www.youtube.com/watch?v=p61QzJakQxg&t=6810s) | **Vectores de soporte y dispersión de los coeficientes** | Se cierra mostrando que los alphas del SVM son dispersos, de modo que solo los vectores de soporte, cercanos al hiperplano, deben guardarse. |
