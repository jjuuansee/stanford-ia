# Lecture 6 - Support Vector Machines

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 6 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=lDwow4aOrtg)

## Resumen

La clase continúa con Naive Bayes: se explica por qué el modelo falla con palabras nunca vistas y cómo lo resuelve el Laplace smoothing, además de presentar el Multinomial Event Model para texto. Luego se dan consejos prácticos para proyectos de machine learning y se introduce el Support Vector Machine, con la noción de margen funcional y geométrico y el problema de optimización del clasificador de margen óptimo.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Naive Bayes, Laplace smoothing, Estimador de máxima verosimilitud, Multinomial Event Model, Discretización de variables continuas, Enfoque quick and dirty, Error analysis, Support Vector Machine (SVM), Margen funcional, Margen geométrico, Clasificador de margen óptimo, Optimización convexa, Kernels, Word embeddings

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lDwow4aOrtg) | **Agenda y repaso del modelo de Naive Bayes** | Se presenta el plan de la clase y se repasa Naive Bayes como modelo generativo sobre vectores de palabras binarias, con sus parámetros phi. |
| [04:42](https://www.youtube.com/watch?v=lDwow4aOrtg&t=282s) | **Problema de probabilidad cero en palabras nuevas** | Se muestra cómo una palabra nunca vista en spam, como NIPS, hace que la probabilidad estimada sea cero y rompa la clasificación. |
| [09:26](https://www.youtube.com/watch?v=lDwow4aOrtg&t=566s) | **Laplace smoothing con el ejemplo del fútbol** | Se motiva el suavizado de Laplace con el récord de derrotas del equipo de Stanford y se explica la idea de sumar 1 al numerador y k al denominador. |
| [15:24](https://www.youtube.com/watch?v=lDwow4aOrtg&t=924s) | **Laplace smoothing aplicado a Naive Bayes** | Se aplica el suavizado a los parámetros del modelo y se comenta que el algoritmo es simple, eficiente y útil aunque no sea el mejor clasificador de spam. |
| [17:35](https://www.youtube.com/watch?v=lDwow4aOrtg&t=1055s) | **Features multinomiales y discretización de variables** | Se explica cómo convertir una variable continua, como el tamaño de una casa, en buckets discretos para aplicar Naive Bayes con distribuciones multinomiales. |
| [20:13](https://www.youtube.com/watch?v=lDwow4aOrtg&t=1213s) | **Representación de texto y Multinomial Event Model** | Se propone representar cada email como una lista de posiciones de palabras de longitud variable, lo que lleva al Multinomial Event Model. |
| [25:12](https://www.youtube.com/watch?v=lDwow4aOrtg&t=1512s) | **Parámetros y estimación del Multinomial Event Model** | Se definen los parámetros por posición y palabra, se asume independencia respecto de la posición y se derivan los estimadores con conteos y Laplace. |
| [35:37](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2137s) | **Cuándo conviene usar Naive Bayes** | Se compara Naive Bayes con logistic regression: el modelo es menos preciso en general, pero es rápido, no iterativo y fácil de implementar. |
| [36:08](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2168s) | **Consejo: arrancar con un modelo simple y iterar** | Se recomienda implementar una solución rápida y simple para una aplicación práctica y luego iterar, en vez de diseñar un algoritmo complejo desde el inicio. |
| [39:24](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2364s) | **Priorizar mejoras con análisis de errores en anti-spam** | Con el ejemplo de palabras mal escritas a propósito y spoofing de headers, se explica que hay que mirar qué errores comete el modelo antes de invertir meses en una mejora. |
| [44:06](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2646s) | **Limitaciones de Naive Bayes y word embeddings** | Se responde una pregunta señalando que Naive Bayes trata cada palabra como independiente, y se mencionan los word embeddings como forma de capturar similitud entre palabras. |
| [46:22](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2782s) | **Motivación del SVM: fronteras de decisión no lineales** | Se plantea un problema con datos no lineales y se muestra que logistic regression con features polinómicas puede modelar la frontera, aunque elegir esas features es engorroso. |
| [49:03](https://www.youtube.com/watch?v=lDwow4aOrtg&t=2943s) | **SVM como herramienta turn-key frente a redes neuronales** | Se destaca que el SVM tiene pocos parámetros que ajustar y software maduro, aunque en muchos problemas las redes neuronales rinden mejor. |
| [50:08](https://www.youtube.com/watch?v=lDwow4aOrtg&t=3008s) | **Hoja de ruta: margen óptimo, kernels y caso no separable** | Se presenta el plan de la parte de SVM: primero el caso linealmente separable, después kernels para espacios de dimensión muy alta y finalmente el caso no separable. |
| [52:53](https://www.youtube.com/watch?v=lDwow4aOrtg&t=3173s) | **Machine learning más allá de las redes neuronales** | Se critica la atención mediática centrada en deep learning y se mencionan otras técnicas usadas en la industria, como factor analysis en manufactura. |
| [54:32](https://www.youtube.com/watch?v=lDwow4aOrtg&t=3272s) | **Margen funcional y notación con etiquetas -1 y +1** | Se justifica la conveniencia de usar etiquetas -1 y +1 y de separar w y b, y se define el margen funcional de un ejemplo como y(w·x+b). |
| [58:18](https://www.youtube.com/watch?v=lDwow4aOrtg&t=3498s) | **Intuición del margen geométrico** | Se compara una frontera que pasa cerca de los ejemplos con otra que los separa con más distancia, y se introduce el margen geométrico como la separación física. |
| [1:00:20](https://www.youtube.com/watch?v=lDwow4aOrtg&t=3620s) | **Definición formal de margen funcional y escalado de parámetros** | Se define el margen funcional por ejemplo y del conjunto como el peor caso, y se muestra que escalar w y b no cambia la clasificación pero sí el margen, por lo que hay que normalizar. |
| [1:11:24](https://www.youtube.com/watch?v=lDwow4aOrtg&t=4284s) | **Margen geométrico como distancia euclidiana** | Se define el margen geométrico de un ejemplo como la distancia euclidiana al hiperplano, igual a su margen funcional dividido por la norma de w. |
| [1:16:25](https://www.youtube.com/watch?v=lDwow4aOrtg&t=4585s) | **Margen geométrico del conjunto y objetivo del margen óptimo** | Se define el margen geométrico del conjunto como el peor caso y se plantea que el clasificador de margen óptimo busca maximizarlo. |
| [1:18:10](https://www.youtube.com/watch?v=lDwow4aOrtg&t=4690s) | **Formulación convexa: minimizar la norma de w** | Se plantea el problema de maximizar el margen con restricciones y se reformula como minimizar la norma de w, que es un problema convexo resoluble con paquetes numéricos. |
| [1:20:16](https://www.youtube.com/watch?v=lDwow4aOrtg&t=4816s) | **Cierre y próximos pasos: kernels y caso no separable** | Se resume que el margen óptimo es un SVM básico para datos separables y que al sumarle kernels se obtiene el SVM completo, anunciando la continuación para la clase siguiente. |
