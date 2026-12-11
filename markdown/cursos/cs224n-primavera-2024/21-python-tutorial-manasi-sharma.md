# Python Tutorial, Manasi Sharma

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 21 de 23 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=8j4wpU98Q74)

## Resumen

Sesión de repaso de Python y NumPy para la segunda tarea del curso CS224N. Cubre la sintaxis básica del lenguaje, las estructuras de datos (listas, tuplas, diccionarios) y los loops, y después entra en NumPy: arrays, shapes, ejes, multiplicación de matrices y broadcasting. Cierra con la recomendación de vectorizar en vez de usar loops sobre datos grandes.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Python y su sintaxis básica, Listas mutables, Tuplas inmutables, Diccionarios (hash maps), Slicing e indexado negativo, Loops con enumerate, NumPy arrays, Shape y reshape, Ejes (axis) y keepdims, Multiplicación matricial vs. elemento a elemento, Boolean indexing, Broadcasting, Vectorización vs. loops

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8j4wpU98Q74) | **Objetivos de la sesión y por qué Python** | Se presentan los objetivos del repaso y los motivos por los que Python es popular en machine learning y NLP, frente a Java o Matlab. |
| [02:44](https://www.youtube.com/watch?v=8j4wpU98Q74&t=164s) | **Sintaxis básica: variables, operadores y booleanos** | Se explican las variables dinámicas, la conversión de tipos, los operadores aritméticos, los booleanos, None y la indentación. |
| [06:26](https://www.youtube.com/watch?v=8j4wpU98Q74&t=386s) | **Entorno Colab y Jupyter Notebooks** | Se presenta Colab como un Jupyter Notebook alojado en los servidores de Google, que permite ejecutar el código celda por celda. |
| [07:27](https://www.youtube.com/watch?v=8j4wpU98Q74&t=447s) | **Listas: append, concatenación y slicing** | Se muestran las listas como arrays mutables, con append, len, concatenación con +, slicing, copias y los índices negativos. |
| [12:09](https://www.youtube.com/watch?v=8j4wpU98Q74&t=729s) | **Tuplas y diccionarios** | Se explican las tuplas inmutables y los diccionarios como mapeos clave-valor rápidos, con ejemplos de chequeo de claves y del uso de del. |
| [14:47](https://www.youtube.com/watch?v=8j4wpU98Q74&t=887s) | **Loops: range, enumerate y diccionarios** | Se muestra cómo iterar con range, enumerate y los métodos keys, values e items de los diccionarios. |
| [17:27](https://www.youtube.com/watch?v=8j4wpU98Q74&t=1047s) | **Qué es NumPy y por qué es rápido** | Se explica que NumPy es una biblioteca optimizada para operaciones matemáticas, con subrutinas en C o C++ que evitan la traducción de Python. |
| [19:34](https://www.youtube.com/watch?v=8j4wpU98Q74&t=1174s) | **Vectores, matrices, tensores y shapes** | Se definen vectores, matrices y tensores según su número de dimensiones, y se muestra cómo leer shapes como (3,) frente a (1,3) o (3,1). |
| [25:50](https://www.youtube.com/watch?v=8j4wpU98Q74&t=1550s) | **Reshape y operaciones por eje** | Se usa reshape con las dimensiones compatibles y se explica el parámetro axis en max y otras funciones, junto con keepdims. |
| [30:00](https://www.youtube.com/watch?v=8j4wpU98Q74&t=1800s) | **Multiplicación elemento a elemento, matmul y dot** | Se diferencia la multiplicación con asterisco de la multiplicación matricial con matmul y del producto punto de vectores con np.dot. |
| [34:43](https://www.youtube.com/watch?v=8j4wpU98Q74&t=2083s) | **Indexado avanzado, boolean indexing y newaxis** | Se muestra cómo seleccionar filas y columnas por separado, cómo filtrar con condiciones booleanas y cómo agregar ejes con np.newaxis. |
| [37:58](https://www.youtube.com/watch?v=8j4wpU98Q74&t=2278s) | **Broadcasting: reglas y ejemplos** | Se explican las reglas de compatibilidad de dimensiones (iguales o 1) y se ilustra cómo NumPy duplica arrays sin copiarlos explícitamente, como en los batches de deep learning. |
| [45:57](https://www.youtube.com/watch?v=8j4wpU98Q74&t=2757s) | **Evitar loops: vectorización con NumPy** | Se recomienda evitar loops sobre matrices grandes y se compara un ejemplo de suma sobre una matriz de 1000x1000 hecha con loop y con NumPy. |
