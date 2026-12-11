# Neural Networks 2 (backprop) · Lecture 9

**CS229 — Machine Learning (Primavera 2022)** · Clase 9 de 19 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=UbtTv7j1tzU)

## Resumen

La clase explica backpropagation como el algoritmo para calcular el gradiente de la función de pérdida en redes neuronales. Primero muestra que, con un circuito diferenciable, el gradiente cuesta lo mismo que evaluar la pérdida, y después deriva las fórmulas vectorizadas para redes de dos capas y profundas usando la regla de la cadena. Cierra con el forward pass, el backward pass y cómo se generaliza a grafos de cómputo.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** backpropagation, regla de la cadena, gradiente de la pérdida, SGD (stochastic gradient descent), circuito diferenciable, diferenciación automática, producto Hessiano-vector, multiplicación matricial y producto externo, función de activación ReLU, forward pass y backward pass, función backward en módulos (PyTorch), método de Newton

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UbtTv7j1tzU) | **Introducción y motivación de backpropagation** | Se presenta backpropagation como la pieza central del deep learning y se anuncia un enfoque vectorizado para derivar las fórmulas. |
| [03:41](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=221s) | **Gradiente de la pérdida y SGD** | Se define backpropagation como la técnica para calcular el gradiente de la pérdida de una red y se ubica en el algoritmo de SGD. |
| [05:15](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=315s) | **Teorema: costo del gradiente en circuitos** | Se enuncia informalmente que, si una función real con un solo output se calcula con un circuito de tamaño N, su gradiente se calcula en tiempo O(N). |
| [13:43](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=823s) | **Aplicación del teorema a redes y preguntas** | Se traduce el teorema a redes neuronales, donde el input es el vector de parámetros, y se responden preguntas de la audiencia. |
| [17:25](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=1045s) | **Producto Hessiano-vector en tiempo O(N)** | Se aplica el teorema dos veces para calcular productos Hessiano-vector sin construir la matriz, con conexiones a métodos de segundo orden y meta-learning. |
| [26:19](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=1579s) | **Repaso de la regla de la cadena** | Se revisa la regla de la cadena para funciones compuestas de varias variables, con la notación que se usa en el curso. |
| [30:41](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=1841s) | **Convenciones de notación para derivadas** | Se fija que las derivadas son de funciones de salida real y que el gradiente tiene la misma forma que la variable respecto de la que se deriva. |
| [34:30](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=2070s) | **Red de dos capas: forward y pérdida** | Se repasa el cálculo de una red de dos capas con ReLU, desde el input hasta la salida y la pérdida cuadrática. |
| [36:04](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=2164s) | **Batches y plan del cálculo vectorizado** | Se responde que el procedimiento se repite por ejemplo o se paraleliza por batch, y se plantea calcular el gradiente con la regla de la cadena en forma vectorial. |
| [39:51](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=2391s) | **Lema 1: regla de la cadena en multiplicación matricial** | Se demuestra que la derivada respecto de W en z = Wu + b es el producto externo de dJ/dz y u transpuesto, y que la derivada respecto de b es dJ/dz. |
| [50:18](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=3018s) | **Lemas 2 y 3: activaciones y entrada de la multiplicación** | Se deriva dJ/dz a través de una activación elemento a elemento y dJ/du a través de una multiplicación matricial, que es W transpuesta por dJ/dτ. |
| [1:00:25](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=3625s) | **Gradientes de la red de dos capas** | Se aplican los lemas a la red de dos capas, con el orden de cómputo de adelante hacia atrás y el caso del gradiente respecto de W2 y b2. |
| [1:05:28](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=3928s) | **Red profunda: forward pass y pérdida** | Se define una red de varias capas como sucesión de multiplicaciones matriciales y activaciones ReLU, con pérdida 1/2 (y - z_r)^2. |
| [1:08:11](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=4091s) | **Gradiente de la k-ésima capa** | Se aplica el Lema 1 por pattern matching para obtener dJ/dW_k en función de dJ/dz_k y a_{k-1} transpuesto. |
| [1:10:49](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=4249s) | **Recursión hacia atrás entre capas** | Se combinan los lemas 2 y 3 para obtener dJ/dz_k a partir de dJ/da_k y propagar dJ/da_{k-1} desde la capa siguiente. |
| [1:17:39](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=4659s) | **Algoritmo: forward pass y backward pass** | Se describe el algoritmo completo: se calculan y guardan todas las variables en el forward pass, y luego se recorren las capas en reversa para obtener los gradientes. |
| [1:23:42](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=5022s) | **Por qué se llama backpropagation** | Se interpreta el recorrido del grafo de cómputo de atrás hacia adelante, donde cada derivada respecto de z permite obtener los gradientes de W. |
| [1:28:00](https://www.youtube.com/watch?v=UbtTv7j1tzU&t=5280s) | **Grafos generales y módulos forward/backward** | Se generaliza el procedimiento a grafos no secuenciales y se explica que cada módulo debe implementar una función forward y otra backward, como en PyTorch. |
