# Kernels · Lecture 7

**CS229 — Machine Learning (Primavera 2022)** · Clase 7 de 19 · 1 h 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=dzDOqrac9Ks)

## Resumen

La clase presenta los métodos kernel como una forma de manejar la no linealidad en los datos sin perder la simplicidad de la regresión lineal. Muestra cómo un modelo lineal en parámetros sobre features transformadas puede volverse costoso cuando la dimensión crece, y cómo el kernel trick evita calcular esas features explícitamente. Cierra con las condiciones para que un kernel sea válido y con las limitaciones del enfoque frente a las redes neuronales.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** kernel trick, feature map (phi), función kernel, regresión lineal sobre features, representación de theta como combinación de features, complejidad O(np) vs O(n²), kernel polinomial, kernel gaussiano, matriz kernel, positive semidefinite (PSD), kernelización de algoritmos, features aprendidas vs handcrafted

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dzDOqrac9Ks) | **Introducción a kernels y no linealidad en datos** | Se presenta el problema de ajustar datos no lineales en x con un modelo cúbico que sigue siendo lineal en los parámetros. |
| [02:13](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=133s) | **Feature map polinomial y regresión lineal sobre features** | Se reescribe el modelo cúbico como theta transpuesta por phi(x), de modo que el algoritmo de regresión lineal se aplica sobre el nuevo input. |
| [07:39](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=459s) | **Cómo elegir la transformación y terminología de features** | Se responden preguntas sobre cómo decidir si conviene usar un feature map y se aclaran los distintos significados de feature, attribute y feature map. |
| [15:31](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=931s) | **Costo computacional de features de alta dimensión** | Se muestra que el número de monomios crece como d³ y que cada iteración del gradient descent cuesta O(np), lo que vuelve el método lento; se plantea como objetivo acelerar el algoritmo. |
| [25:16](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=1516s) | **Observación clave: theta como combinación de features** | Se demuestra por inducción que, si theta se inicializa en cero, en cada paso theta sigue siendo una combinación lineal de los phi(x_i). |
| [35:07](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=2107s) | **Reescritura del algoritmo en términos de beta** | Se eliminan los theta del update y se obtiene una regla que actualiza los beta usando solo productos internos entre features, que pueden precalcularse. |
| [42:07](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=2527s) | **Grados de libertad e inicialización en cero** | Se discute por qué la representación no pierde precisión aunque p sea grande y por qué la equivalencia con beta solo vale si beta se inicializa en cero. |
| [47:26](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=2846s) | **Producto interno del kernel polinomial en tiempo O(d)** | Se factoriza la suma sobre índices para mostrar que el producto interno de features de grado 3 se calcula como (x·z + ...) sin construir phi explícitamente. |
| [54:52](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=3292s) | **Definición de kernel y algoritmo kernelizado** | Se define la función kernel como producto interno de features, se escribe el algoritmo completo que usa solo k(x_i, x_j) y se calcula su costo por iteración. |
| [1:04:08](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=3848s) | **Partir del kernel y predicción sin usar phi** | Se explica que basta definir k sin conocer phi, y que en test time la predicción usa sum de beta_i k(x_i, x), por lo que también se evita phi. |
| [1:11:49](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=4309s) | **Condición de validez de un kernel: matriz PSD** | Se enuncia el teorema que dice que k es válido si y solo si toda matriz kernel construida con puntos de entrenamiento es positive semidefinite. |
| [1:16:37](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=4597s) | **Flujo de trabajo y qué algoritmos son kernelizables** | Se describe cómo diseñar y verificar un kernel y se aclara que el kernel trick funciona cuando el algoritmo solo usa productos internos, como en regresión y logística, pero no en todos los casos. |
| [1:21:29](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=4889s) | **Otros kernels: polinomial, gaussiano y similitud** | Se presentan ejemplos de kernels como (x·z + c)^k y el gaussiano, cuyo feature map puede ser de dimensión infinita, y se interpreta el kernel como una medida de similitud. |
| [1:25:08](https://www.youtube.com/watch?v=dzDOqrac9Ks&t=5108s) | **Limitaciones del kernel method y features aprendidas** | Se señalan el costo O(n²) para datasets grandes y la necesidad de diseñar kernels a mano, y se presenta a las redes neuronales como una forma de aprender phi a partir de los datos. |
