# Lecture 7 - Kernels

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 7 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=8NYoQiRANpg)

## Resumen

Andrew Ng presenta las Support Vector Machines (SVM) como un algoritmo de clasificación casi "llave en mano". Deriva el problema de optimización del margen óptimo, justifica con el representer theorem que los pesos son combinaciones lineales de los ejemplos y muestra cómo el kernel trick permite trabajar en espacios de dimensión muy alta sin calcular explícitamente los features. Cierra con el margen blando (L1 soft margin), ejemplos de kernels y aplicaciones como MNIST y secuencias de proteínas.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Support Vector Machine (SVM), margen geométrico, margen óptimo, problema de optimización primal, representer theorem, forma dual, kernel trick, función kernel, kernel polinomial, kernel gaussiano, teorema de Mercer, L1 soft margin SVM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8NYoQiRANpg) | **Introducción: SVM, representer theorem y kernels** | Se presenta el plan de la clase y por qué las SVM son un algoritmo práctico para clasificación. |
| [01:05](https://www.youtube.com/watch?v=8NYoQiRANpg&t=65s) | **Repaso del margen geométrico y el clasificador de margen óptimo** | Se recuerda qué es el margen geométrico y el objetivo de maximizar el peor margen del conjunto de entrenamiento. |
| [02:41](https://www.youtube.com/watch?v=8NYoQiRANpg&t=161s) | **Derivación del problema de optimización del margen** | Se justifica la formulación como maximizar gamma con restricciones y, al fijar la escala de w, como minimizar la norma de w al cuadrado. |
| [10:51](https://www.youtube.com/watch?v=8NYoQiRANpg&t=651s) | **Supuesto de w como combinación lineal de los ejemplos** | Se introduce el representer theorem como justificación para expresar w como suma de los ejemplos de entrenamiento sin perder rendimiento. |
| [13:08](https://www.youtube.com/watch?v=8NYoQiRANpg&t=788s) | **Intuiciones para el representer theorem** | Se dan dos intuiciones: las actualizaciones de gradiente descendente mantienen a theta como combinación lineal de los ejemplos, y w queda contenido en el span de los datos. |
| [20:31](https://www.youtube.com/watch?v=8NYoQiRANpg&t=1231s) | **Reescritura del algoritmo en términos de productos internos** | Se expresan el objetivo y la predicción solo con productos internos entre features, lo que hace posible el kernel trick. |
| [28:49](https://www.youtube.com/watch?v=8NYoQiRANpg&t=1729s) | **Receta del kernel trick y preguntas sobre no free lunch** | Se describen los pasos para aplicar un kernel y se responde una pregunta sobre el teorema de no free lunch y los sesgos inductivos. |
| [34:36](https://www.youtube.com/watch?v=8NYoQiRANpg&t=2076s) | **Ejemplo de kernel cuadrático: de n² a n operaciones** | Se demuestra que el producto interno de features de pares de monomios equivale a (x^T z)², lo que reduce el costo de cálculo de n² a n. |
| [41:11](https://www.youtube.com/watch?v=8NYoQiRANpg&t=2471s) | **Kernels polinomiales con constante y de grado d** | Se muestra cómo agregar una constante c o elevar a la potencia d incorpora monomios de todos los órdenes sin crecer exponencialmente en costo. |
| [45:29](https://www.youtube.com/watch?v=8NYoQiRANpg&t=2729s) | **Intuición visual: SVM con kernel en espacios de alta dimensión** | Se muestra un video que ilustra cómo un clasificador lineal en un espacio alto se traduce en una frontera no lineal en el espacio original. |
| [49:25](https://www.youtube.com/watch?v=8NYoQiRANpg&t=2965s) | **Cómo construir kernels válidos: similitud y Mercer** | Se discuten la idea de kernel como medida de similitud y las condiciones (matriz kernel semidefinida positiva) para que una función sea un kernel válido. |
| [59:27](https://www.youtube.com/watch?v=8NYoQiRANpg&t=3567s) | **Kernel lineal, gaussiano y el kernel trick en otros algoritmos** | Se comparan el kernel lineal y el gaussiano, que corresponde a un espacio de dimensión infinita, y se aclara que el kernel trick aplica también a regresión lineal, logística y PCA. |
| [1:04:07](https://www.youtube.com/watch?v=8NYoQiRANpg&t=3847s) | **SVM de margen blando (L1) y robustez ante outliers** | Se relaja la restricción de margen con variables de holgura y la constante C para tolerar errores de entrenamiento y reducir la sensibilidad a outliers. |
| [1:13:44](https://www.youtube.com/watch?v=8NYoQiRANpg&t=4424s) | **Kernels aplicados al reconocimiento de dígitos MNIST** | Se explica por qué las SVM con kernels polinomial o gaussiano funcionaron bien en clasificación de dígitos escritos a mano, antes de que las CNN las superaran. |
| [1:16:29](https://www.youtube.com/watch?v=8NYoQiRANpg&t=4589s) | **Diseño de kernels para secuencias de proteínas e histogramas** | Se muestra cómo definir un kernel sobre secuencias de aminoácidos con programación dinámica y se menciona un kernel para histogramas, cerrando con el anticipo de bias y variance. |
