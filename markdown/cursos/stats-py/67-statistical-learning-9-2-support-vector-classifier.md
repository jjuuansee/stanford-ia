# Statistical Learning: 9.2.Support Vector Classifier

**STATS-PY — Statistical Learning with Python** · Clase 67 de 108 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=pjvnCEfAswc)

## Resumen

El video explica cómo extender el maximal margin classifier para datos que no son separables con un hiperplano, o que son sensibles al ruido y a los outliers. Introduce el support vector classifier, que usa un margen blando (soft margin) controlado por el parámetro de regularización C. Cierra con un caso donde el margen blando tampoco alcanza y anticipa que habrá que doblar el margen en la siguiente parte.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Maximal margin classifier, Support vector classifier, Soft margin, Hiperplano separador, Datos no separables, Variables de holgura (epsilon), Parámetro C, Regularización, Trade-off sesgo-varianza, Sensibilidad a outliers, Estandarización de variables, Optimización convexa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pjvnCEfAswc) | **Límites del maximal margin classifier** | Se plantea la necesidad de extender el clasificador de margen máximo para cuando los datos no pueden separarse perfectamente con un hiperplano. |
| [00:32](https://www.youtube.com/watch?v=pjvnCEfAswc&t=32s) | **Datos no separables y relación entre n y p** | Se muestra que con muchos puntos en relación a las dimensiones hay solapamiento, mientras que con más dimensiones que muestras siempre se puede separar. |
| [01:05](https://www.youtube.com/watch?v=pjvnCEfAswc&t=65s) | **Sensibilidad al ruido y a un punto outlier** | Agregar un solo punto nuevo obliga a inclinar mucho el hiperplano, lo que muestra un comportamiento no robusto del clasificador de margen máximo. |
| [02:07](https://www.youtube.com/watch?v=pjvnCEfAswc&t=127s) | **Introducción del margen blando** | Se presenta el support vector classifier como una forma de maximizar un soft margin que permite relajar la separación exacta. |
| [02:40](https://www.youtube.com/watch?v=pjvnCEfAswc&t=160s) | **Puntos del lado incorrecto del margen** | Se explica que ensanchar el margen implica tolerar algunos puntos mal ubicados, y que esto regulariza el modelo porque el margen depende de más puntos que los más cercanos. |
| [03:44](https://www.youtube.com/watch?v=pjvnCEfAswc&t=224s) | **Formulación con holguras y presupuesto C** | Se modifica el problema de optimización agregando una variable de holgura epsilon por punto y un presupuesto total de solapamiento C, que se resuelve como un problema convexo. |
| [05:19](https://www.youtube.com/watch?v=pjvnCEfAswc&t=319s) | **C como parámetro de regularización** | Se muestra cómo al cambiar C el margen se ensancha o angosta, y que más puntos involucrados en la orientación del margen lo vuelven más estable, con un trade-off sesgo-varianza. |
| [06:53](https://www.youtube.com/watch?v=pjvnCEfAswc&t=413s) | **Estandarizar variables antes del SVM** | A partir de una pregunta de Rob, se explica que hay que estandarizar las variables porque la distancia euclidiana trata todas como iguales, igual que en lasso y ridge. |
| [07:26](https://www.youtube.com/watch?v=pjvnCEfAswc&t=446s) | **Casos donde el margen blando no alcanza** | Se presenta un ejemplo artificial con un grupo de puntos rodeado por otro en ambos lados, donde ningún margen blando da un buen clasificador, y se anticipa que la solución será doblar el margen. |
