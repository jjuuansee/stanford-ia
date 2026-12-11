# Statistical Learning: 9.1 Optimal Separating Hyperplane

**STATS-PY — Statistical Learning with Python** · Clase 66 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=Op0OyOuDjcQ)

## Resumen

La clase presenta las support vector machines como un enfoque directo de clasificación que busca un hiperplano que separe las clases en el feature space. Explica qué es un hiperplano, cómo medir distancias con signo, cómo codificar las clases como ±1 y cómo se define el clasificador de margen máximo como un problema de optimización. Cierra anticipando que no siempre existe un hiperplano separador, tema de la próxima sección.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** support vector machines, hiperplano separador, feature space, vector normal, intercept (beta 0), distancia euclidiana con signo, codificación de clases en ±1, clasificador de margen máximo, maximal margin classifier, optimización con restricciones, overfitting, datos no separables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Op0OyOuDjcQ) | **Introducción a support vector machines y su origen** | Se presenta SVM como un método directo de clasificación y se cuenta su origen con Vapnik y Cortes en Bell Labs. |
| [01:32](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=92s) | **Idea central: separar clases con un plano** | Se explica que el método busca un plano que separe las clases en el feature space, suavizando la separación y agrandando el espacio cuando hace falta. |
| [02:06](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=126s) | **Definición y geometría de un hiperplano** | Se define el hiperplano como ecuación lineal igualada a cero, con intercept y vector normal, y se muestra su interpretación geométrica en dos dimensiones. |
| [03:40](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=220s) | **Distancia con signo al hiperplano** | Con un vector normal unitario, el valor de la función en un punto coincide con su distancia euclidiana al hiperplano, con signo según el lado en que esté. |
| [05:44](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=344s) | **Hiperplanos separadores y clasificación por signo** | Se muestra que varios hiperplanos pueden separar las clases y se codifican las clases como ±1 para clasificar según el signo del producto. |
| [07:50](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=470s) | **Elegir el hiperplano con mayor margen** | Se introduce el clasificador de margen máximo, que elige el hiperplano con el mayor gap entre clases, y se discute el riesgo de overfitting. |
| [09:24](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=564s) | **Formulación de optimización del margen máximo** | Se plantea el problema fijando la norma de los betas, maximizando M como distancia mínima de cada punto, y se menciona la función svm de R para resolverlo. |
| [11:01](https://www.youtube.com/watch?v=Op0OyOuDjcQ&t=661s) | **Limitaciones del margen máximo y próxima sección** | Se advierte que el margen máximo no alcanza cuando no hay separación posible y se anuncia que la siguiente sección trata datos ruidosos y casos no separables. |
