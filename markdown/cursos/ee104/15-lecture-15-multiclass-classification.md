# Lecture 15 - multiclass classification

**EE104 — Introduction to Machine Learning** · Clase 15 de 19 · 33 min · [Ver en YouTube](https://www.youtube.com/watch?v=xX-hnw2lFBI)

## Resumen

La clase introduce la clasificación multiclase, donde la variable objetivo toma K valores que se embeben como vectores en R^m y se recuperan por cercanía. Se construye geométricamente la función de pérdida a partir de hiperplanos y distancias con signo, y se comparan la pérdida hinge (SVM) y la pérdida logística multiclase, ilustradas con el dataset Iris.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** clasificación multiclase, embedding de etiquetas (Psi), unembedding por cercanía (regiones de Voronoi), métrica Neyman-Pearson con kappas, hiperplano bisector entre dos puntos, distancia con signo al hiperplano, distancias D_ij entre clases, one-hot embedding, pérdida hinge multiclase, SVM multiclase, pérdida logística multiclase y log-sum-exp, dataset Iris

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xX-hnw2lFBI) | **Repaso de clasificación multiclase y embeddings** | Se recuerda cómo las etiquetas se embeben en R^m, cómo se recupera la clase por cercanía y la métrica Neyman-Pearson con kappas. |
| [02:18](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=138s) | **Del caso booleano a la pérdida multiclase** | Se revisa la pérdida ideal del caso booleano y se plantea generalizarla a más de dos embeddings. |
| [03:55](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=235s) | **Hiperplano bisector entre dos puntos** | Se deduce que el conjunto de puntos equidistantes de dos embeddings es un hiperplano, cuya ecuación es c^T y = d. |
| [07:08](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=428s) | **Distancia con signo al hiperplano** | Se define una distancia con signo que indica de qué lado del hiperplano está un punto, usando un vector unitario u. |
| [11:42](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=702s) | **Regiones de Voronoi y distancias D_ij** | En R^2 con tres embeddings se muestra cómo las condiciones D_ij < 0 definen la región de cada clase. |
| [18:43](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1123s) | **Casos booleano y one-hot de las distancias** | Se particulariza D_ij para el caso booleano y para one-hot, donde el criterio se reduce a que la componente máxima de y^ sea la correcta. |
| [22:30](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1350s) | **Pérdida Neyman-Pearson y pérdidas proxy** | Se construye la pérdida ideal con valor 0 en la región correcta y kappa_i fuera, y se explica por qué se usan proxies convexos o diferenciables. |
| [24:52](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1492s) | **Pérdida hinge multiclase y superficies de pérdida** | Se presenta la hinge loss multiclase, convexa y no diferenciable, que con regularización cuadrática da la SVM multiclase, y se muestran sus superficies. |
| [27:41](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1661s) | **Pérdida logística multiclase y log-sum-exp** | Se introduce la pérdida logística multiclase basada en log-sum-exp, convexa y diferenciable, y se aclara la diferencia con otras funciones llamadas softmax. |
| [29:54](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1794s) | **Ejemplo con dataset Iris** | Se clasifican las tres especies de Iris con un predictor lineal y one-hot, comparando matrices de confusión con dos y cuatro features. |
| [33:02](https://www.youtube.com/watch?v=xX-hnw2lFBI&t=1982s) | **Resumen: SVM y clasificadores logísticos** | Se resume que la pérdida debe favorecer el unembedding correcto y que hinge y logística dan clasificadores convexos resolubles para predictores lineales. |
