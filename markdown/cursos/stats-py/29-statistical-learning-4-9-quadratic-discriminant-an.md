# Statistical Learning: 4.9 Quadratic Discriminant Analysis and Naive Bayes

**STATS-PY — Statistical Learning with Python** · Clase 29 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=giCZkipHEmA)

## Resumen

El video presenta Quadratic Discriminant Analysis (QDA) y Naive Bayes como variantes de la regla de discriminante cuando las varianzas difieren entre clases o cuando se asume independencia condicional de las variables. Luego compara LDA con la regresión logística, mostrando que ambas dan fronteras lineales en log-odds pero estiman sus parámetros de forma distinta (discriminativa vs. generativa). Cierra con un adelanto de SVM, cross-validation y bootstrap.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Análisis discriminante lineal (LDA), Quadratic Discriminant Analysis (QDA), Naive Bayes, Independencia condicional, Densidad gaussiana, Funciones discriminantes, Frontera de decisión, Probabilidad a priori, Log-odds, Regresión logística, Aprendizaje generativo vs. discriminativo, Sesgo vs. varianza, Features mixtas, Support vector machine (SVM)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=giCZkipHEmA) | **Regla de clasificación con densidades generales** | Se explica que la regla de discriminante sirve con cualquier estimación de densidad, no solo con gaussianas. |
| [00:32](https://www.youtube.com/watch?v=giCZkipHEmA&t=32s) | **QDA: covarianzas distintas por clase** | Si las varianzas difieren entre clases, los términos cuadráticos no se cancelan y las funciones discriminantes son cuadráticas en x. |
| [01:04](https://www.youtube.com/watch?v=giCZkipHEmA&t=64s) | **Naive Bayes y el supuesto de independencia condicional** | Se asume que las variables son independientes dentro de cada clase, lo que reduce mucho la cantidad de parámetros, y se justifica por qué el sesgo resultante suele tolerarse en clasificación. |
| [02:40](https://www.youtube.com/watch?v=giCZkipHEmA&t=160s) | **Enfoque general con densidades no gaussianas** | Se puede usar cualquier estimador de densidad y enchufarlo en la regla, y muchos clasificadores se entienden desde ese punto de vista. |
| [03:12](https://www.youtube.com/watch?v=giCZkipHEmA&t=192s) | **Funciones discriminantes cuadráticas de QDA** | Se presentan las funciones discriminantes de QDA con el término de distancia con Σk, la probabilidad a priori y el término de determinante, que dan una frontera curva. |
| [03:42](https://www.youtube.com/watch?v=giCZkipHEmA&t=222s) | **LDA vs. QDA según la forma de la frontera real** | Con ejemplos gráficos, se muestra que LDA funciona bien si la frontera verdadera es lineal y que QDA captura la frontera curva cuando las covarianzas difieren. |
| [04:43](https://www.youtube.com/watch?v=giCZkipHEmA&t=283s) | **Naive Bayes con covarianzas diagonales** | Cuando hay muchas variables, Naive Bayes asume covarianzas diagonales y, tomando logaritmos, obtiene una función discriminante simple por clase. |
| [05:45](https://www.youtube.com/watch?v=giCZkipHEmA&t=345s) | **Naive Bayes con features mixtas** | Para variables cualitativas se reemplazan las densidades gaussianas por histogramas o funciones de masa de probabilidad sobre categorías discretas. |
| [06:16](https://www.youtube.com/watch?v=giCZkipHEmA&t=376s) | **LDA y regresión logística: ambos dan log-odds lineales** | Se muestra que en LDA con dos clases el log-odds es lineal en x, igual que en regresión logística, por lo que ambos producen modelos logísticos lineales. |
| [07:22](https://www.youtube.com/watch?v=giCZkipHEmA&t=442s) | **Discriminativo vs. generativo: cómo se estiman los parámetros** | La regresión logística maximiza la verosimilitud condicional de y dado x (aprendizaje discriminativo), mientras que LDA usa la verosimilitud completa de x e y (aprendizaje generativo). |
| [08:26](https://www.youtube.com/watch?v=giCZkipHEmA&t=506s) | **Resultados prácticos similares entre ambos métodos** | Aunque la estimación difiere, en la práctica LDA y regresión logística suelen dar resultados muy parecidos. |
| [08:58](https://www.youtube.com/watch?v=giCZkipHEmA&t=538s) | **Regresión logística con términos cuadráticos** | Se aclara que la regresión logística también puede ajustar fronteras cuadráticas agregando explícitamente términos como x² y productos cruzados. |
| [09:29](https://www.youtube.com/watch?v=giCZkipHEmA&t=569s) | **Adelanto: SVM, cross-validation y bootstrap** | El profesor anticipa que más adelante verá support vector machine y que la próxima sección trata cross-validation y bootstrap, con la participación de Brad Efron. |
