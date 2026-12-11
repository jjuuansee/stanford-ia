# Lecture 6: Dataset Split, ML Advice

**CS229 — Machine Learning (Primavera 2026)** · Clase 6 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=llnEgyyuYkQ)

## Resumen

Clase sobre el trade-off entre bias y variance: overfitting vs. underfitting, la descomposición matemática del error de test, y la regularización (ridge regression) como forma de reducir variance. También presenta ideas modernas (double descent, adaptive overfitting en ImageNet) y métodos de selección de modelos como cross-validation y hyperband.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** overfitting, underfitting, bias-variance decomposition, irreducible noise, regularización, ridge regression, double descent, interpolation, adaptive overfitting, dev set / holdout, k-fold cross-validation, hyperband / successive halving

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=llnEgyyuYkQ) | **Agenda y pregunta central de generalización** | Se presenta el plan de la clase (bias-variance, regularización, double descent, selección de modelos) y la pregunta de cómo elegir un modelo que generalice con una muestra finita y ruidosa. |
| [03:12](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=192s) | **Underfitting y overfitting con ejemplos de polinomios** | Con datos generados por una cuadrática más ruido gaussiano, se ajustan líneas (alto bias) y polinomios de alto grado (alta variance) sobre distintas muestras del dataset. |
| [10:33](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=633s) | **Fitting de ruido, inductive bias y curva clásica** | Se explica que el modelo ajusta ruido en vez de señal, qué significa interpolation e inductive bias, y el gráfico clásico de bias y variance contra complejidad del modelo. |
| [17:29](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=1049s) | **Overfitting en clasificación y preguntas** | Se muestra que el mismo problema aparece en clasificación, con islas en la decision boundary, y se discuten preguntas sobre cuándo esas irregularidades son una señal de overfitting. |
| [20:08](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=1208s) | **Setup de la descomposición bias-variance** | Se define el procedimiento: fijar un punto de test, muestrear el training set, entrenar h y medir el riesgo, con dos fuentes de aleatoriedad independientes (el dataset S y el ruido epsilon). |
| [32:10](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=1930s) | **Derivación: ruido, bias al cuadrado y variance** | Se expande el error cuadrático esperado en tres términos usando la predicción promedio h-bar, y se interpreta cada término y cómo reducirlo. |
| [40:53](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=2453s) | **Dev set y motivación de la regularización** | Se introduce el holdout o dev set para medir empíricamente el error y la regularización como forma de bajar la variance a costa de un poco de bias, con la interpretación bayesiana de prior. |
| [43:27](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=2607s) | **Ridge regression y penalización L2** | Se agrega el término rho por la norma de theta al cuadrado, se discute cómo elegir la penalización, y se conecta con weight decay y dropout. |
| [47:36](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=2856s) | **Ridge: solución de mínima norma y eigenvalues** | Se muestra que el caso underdetermined tiene infinitas soluciones y ridge elige la de mínima norma; la solución cerrada desplaza los eigenvalues en rho, mejora el condicionamiento y reduce la variance. |
| [57:05](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=3425s) | **Precisión numérica y otras formas de regularizar** | Se comenta la estabilidad numérica en precisión baja y otras técnicas como dropout, data augmentation y LayerNorm, y se responden dudas sobre cómo elegir rho y las normas fraccionales. |
| [1:02:19](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=3739s) | **Double descent y modelos sobreparametrizados** | Se muestra que más allá del umbral de interpolation el test error vuelve a bajar, lo que contradice la curva clásica y explica por qué los modelos enormes generalizan. |
| [1:06:00](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=3960s) | **Adaptive overfitting: ImageNet vs ImageNet-V2** | Se discute el riesgo de overfittear al test set a lo largo de muchos papers, y cómo ImageNet-V2 mostró una caída pareja de accuracy sin cambiar el ranking de modelos. |
| [1:10:44](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=4244s) | **Cross-validation y selección con dev set** | Se explica por qué no se elige hiperparámetros con el train set y cómo k-fold cross-validation aprovecha mejor los datos al partirlos en pedazos. |
| [1:12:50](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=4370s) | **Hyperband y successive halving** | Se presenta el algoritmo que corre todas las configuraciones pocos pasos, descarta la peor mitad y duplica el cómputo de las sobrevivientes para tunear hiperparámetros con poco cómputo. |
| [1:16:26](https://www.youtube.com/watch?v=llnEgyyuYkQ&t=4586s) | **Resumen final de la clase** | Se repasa overfit vs underfit, la descomposición en ruido, bias y variance, ridge regression, double descent y adaptive overfitting. |
