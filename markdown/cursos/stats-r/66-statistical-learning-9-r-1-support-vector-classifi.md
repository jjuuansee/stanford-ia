# Statistical Learning: 9.R.1 Support Vector Classifier

**STATS-R — Statistical Learning with R** · Clase 66 de 104 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=WCRwbrNWrpw)

## Resumen

El video muestra cómo ajustar un support vector classifier con kernel lineal en RStudio, usando la función svm() del paquete e1071 sobre datos simulados en dos dimensiones. Después explica cómo graficar la frontera de decisión, resaltar los support vectors y extraer los coeficientes beta para dibujar la frontera y los márgenes a mano.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Support vector classifier, Kernel lineal, Parámetro cost, Support vectors, Frontera de decisión, Márgenes, Grilla de predicción (make.grid), Función svm() de e1071, Coeficientes beta y beta0, Datos simulados en 2D, scale = FALSE

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WCRwbrNWrpw) | **Objetivo de la sesión y generación de datos simulados** | Se presenta la sesión sobre support vector machines en RStudio y se simulan 20 observaciones en dos clases con medias desplazadas, graficadas por color. |
| [01:37](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=97s) | **Carga de la librería e1071 y preparación de datos** | Se explica dónde está la función svm() (paquete e1071), se carga la librería y se arma un data frame con la respuesta y convertida en factor. |
| [02:07](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=127s) | **Ajuste del SVM lineal con cost = 10** | Se ajusta el modelo con la fórmula y ~ ., kernel lineal, cost = 10 y scale = FALSE, y se imprime el resumen con 6 support vectors. |
| [03:10](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=190s) | **Limitaciones del plot() nativo de e1071** | Se muestra el plot() predeterminado de la función, que dibuja la frontera pero tiene poco control de colores y invierte los ejes x1 y x2. |
| [03:40](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=220s) | **Construcción de una grilla de predicción** | Se escribe make.grid() para crear una grilla de 75 por 75 puntos que cubre el dominio de x1 y x2 usando apply, seq y expand.grid. |
| [05:47](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=347s) | **Predicción en la grilla y visualización de la frontera** | Se predice la clase de cada punto de la grilla con el ajuste y se colorean para mostrar la frontera de decisión, sobre la que se superponen los datos originales. |
| [06:55](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=415s) | **Resaltado de los support vectors en el gráfico** | Usando el componente index del objeto del ajuste, se dibujan con points() y cex = 2 los puntos que determinan la frontera, que están cerca o del lado equivocado del límite. |
| [07:59](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=479s) | **Limitaciones de svm() y necesidad de los coeficientes** | Se explica que svm() no entrega directamente los coeficientes lineales y que hay que derivarlos, citando el capítulo 12 de Elements of Statistical Learning. |
| [08:30](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=510s) | **Extracción de beta y beta0 con código propio** | Se corre el código escrito para extraer beta y beta0 con las fórmulas de ESL y se vuelve a graficar la grilla con los puntos y los support points. |
| [09:37](https://www.youtube.com/watch?v=WCRwbrNWrpw&t=577s) | **Dibujo de frontera y márgenes con abline** | Se convierte la ecuación beta0 + beta1·x1 + beta2·x2 = 0 en pendiente e intercepto, se dibujan la frontera y los márgenes superior e inferior con abline, y se cierra la sesión. |
