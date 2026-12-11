# Lecture 5 - Perceptron and Logistic Regression

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 5 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=WViuTuAOPlM)

## Resumen

La clase repasa la regresión lineal (costo, descenso por gradiente, ecuaciones normales y su interpretación como máxima verosimilitud) y luego pasa a clasificación. Cubre el perceptrón, la regresión logística con la función sigmoide y el método de Newton, y cierra con una introducción opcional al análisis funcional.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Regresión lineal, Función de costo de error cuadrático, Descenso por gradiente y SGD, Ecuaciones normales, Máxima verosimilitud, Perceptrón, Función escalón y hiperplano separador, Regresión logística, Función sigmoide, Log-verosimilitud Bernoulli, Método de Newton-Raphson, Hessiana

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WViuTuAOPlM) | **Repaso de regresión lineal y optimización** | Se recuerdan la hipótesis theta transpose x, la función de costo cuadrático, el descenso por gradiente y SGD, y las ecuaciones normales. |
| [05:23](https://www.youtube.com/watch?v=WViuTuAOPlM&t=323s) | **Regresión lineal como máxima verosimilitud** | Se interpreta la regresión lineal con ruido gaussiano y se muestra que maximizar la verosimilitud equivale a minimizar el error cuadrático. |
| [09:09](https://www.youtube.com/watch?v=WViuTuAOPlM&t=549s) | **Interpretación por proyección y preguntas sobre supuestos** | Se explica la solución como proyección de Y sobre el espacio columna de X, y se discuten la invertibilidad de X y la independencia de los datos (IID). |
| [13:23](https://www.youtube.com/watch?v=WViuTuAOPlM&t=803s) | **Plan de la clase y temas de las notas** | Se presenta el temario del día: perceptrón, regresión logística, método de Newton y un repaso opcional de análisis funcional. |
| [15:04](https://www.youtube.com/watch?v=WViuTuAOPlM&t=904s) | **Perceptrón: hipótesis con función escalón** | Se define el perceptrón como clasificador binario que aplica una función escalón a theta transpose x y se describe su uso en modo streaming. |
| [19:27](https://www.youtube.com/watch?v=WViuTuAOPlM&t=1167s) | **Regla de actualización e hiperplano separador** | Se compara la regla del perceptrón con la de regresión lineal y se muestra que theta transpose x igual a cero define una frontera de decisión perpendicular a theta. |
| [24:17](https://www.youtube.com/watch?v=WViuTuAOPlM&t=1457s) | **Intuición geométrica del producto punto** | Con vectores a y b se muestra que sumar o restar una fracción de un vector al otro modifica el producto punto en la dirección deseada. |
| [31:41](https://www.youtube.com/watch?v=WViuTuAOPlM&t=1901s) | **Preguntas sobre el perceptrón y su uso práctico** | Se responde por qué el hiperplano es ortogonal a theta, si hay infinitas soluciones, cómo influye el orden de los datos y por qué el algoritmo casi no se usa en la práctica. |
| [37:40](https://www.youtube.com/watch?v=WViuTuAOPlM&t=2260s) | **Regresión logística: motivación y sigmoide** | Se presenta la regresión logística como herramienta muy usada en la industria y se define la hipótesis con la función sigmoide, interpretada como probabilidad. |
| [46:32](https://www.youtube.com/watch?v=WViuTuAOPlM&t=2792s) | **Umbral de decisión y verosimilitud Bernoulli** | Se explica que la regresión logística produce probabilidades y que un umbral, típicamente 0.5, la convierte en clasificador, y se escribe la verosimilitud Bernoulli en forma compacta. |
| [55:42](https://www.youtube.com/watch?v=WViuTuAOPlM&t=3342s) | **Log-verosimilitud y derivada de la sigmoide** | Se obtiene la log-verosimilitud a maximizar y se demuestra que la derivada de la sigmoide es g(z) por (1 menos g(z)). |
| [1:05:55](https://www.youtube.com/watch?v=WViuTuAOPlM&t=3955s) | **Gradiente de la regresión logística y GD vs SGD** | Se llega a una regla de actualización con la forma y menos h de x, multiplicada por x, y se compara con el perceptrón como versión suave de él. |
| [1:10:31](https://www.youtube.com/watch?v=WViuTuAOPlM&t=4231s) | **Predicción en test y peso de cada ejemplo** | Se explica cómo clasificar un nuevo ejemplo con el umbral, por qué el resultado es determinista y cómo cada ejemplo aporta según su error. |
| [1:13:38](https://www.youtube.com/watch?v=WViuTuAOPlM&t=4418s) | **Método de Newton como alternativa al gradiente** | Se presenta el método de Newton como búsqueda de raíces de la derivada, aproximada por rectas tangentes en cada iteración. |
| [1:22:56](https://www.youtube.com/watch?v=WViuTuAOPlM&t=4976s) | **Newton-Raphson en vectores y costo con Hessiana** | Se extiende el método a parámetros vectoriales usando la inversa de la Hessiana y se discute su costo computacional de orden d al cubo frente al gradiente. |
| [1:28:14](https://www.youtube.com/watch?v=WViuTuAOPlM&t=5294s) | **Puntos estacionarios, convexidad y límites de Newton** | Se explica que Newton converge al punto estacionario más cercano, lo que funciona bien en funciones convexas, y por qué no combina bien con SGD. |
| [1:33:28](https://www.youtube.com/watch?v=WViuTuAOPlM&t=5608s) | **Introducción al análisis funcional** | Se presenta el análisis funcional como álgebra lineal en dimensión infinita, con la idea de que las funciones son puntos de un espacio vectorial. |
| [1:41:10](https://www.youtube.com/watch?v=WViuTuAOPlM&t=6070s) | **Operadores lineales, transformadas y autofunciones** | Se comparan producto interno, matrices y autovectores con sus equivalentes funcionales, incluyendo la derivada, las transformadas de Laplace y Fourier, y la exponencial como autofunción. |
