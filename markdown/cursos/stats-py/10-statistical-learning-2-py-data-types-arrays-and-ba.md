# Statistical Learning: 2.Py Data Types, Arrays, and Basics

**STATS-PY — Statistical Learning with Python** · Clase 10 de 108 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=Cv1sx_HNRHM)

## Resumen

Es el primer lab de Python del curso Statistical Learning y presenta los objetos básicos del lenguaje y su uso con Jupyter. Después se enfoca en listas frente a arrays de NumPy, sus atributos y métodos, el reshape, la indexación con base cero y la diferencia entre referencia y copia. Cierra con la generación de números aleatorios y cómo fijar una semilla para que los resultados sean reproducibles.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Python y Jupyter Notebook, Strings y funciones como print, Listas y concatenación, NumPy y arrays, Import de librerías, Atributos ndim, dtype y shape, Métodos frente a funciones, Reshape de arrays, Indexación con base cero, Referencias y views en memoria, Números aleatorios con seed y default_rng

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Cv1sx_HNRHM) | **Introducción al lab y recursos de Python** | Se presenta el lab, se aclara que no es una introducción completa a Python y se mencionan tutoriales y los paquetes pandas y NumPy. |
| [01:04](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=64s) | **Objetos básicos, strings y funciones en Jupyter** | Se muestran strings, la función print, cómo ejecutar celdas en Jupyter y cómo consultar docstrings con el signo de pregunta. |
| [03:13](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=193s) | **Listas en Python y la suma por concatenación** | Se crean listas con corchetes y se muestra que sumarlas las concatena en lugar de sumar elemento a elemento. |
| [04:15](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=255s) | **Por qué usar NumPy para operar con vectores** | Se explica que NumPy es la librería numérica estándar y que las listas pueden contener tipos arbitrarios, lo que responde una pregunta de la audiencia. |
| [05:51](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=351s) | **Importar librerías con import** | Se explica que import carga código externo en el programa y que cada lab arranca con estas sentencias. |
| [06:21](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=381s) | **Crear arrays con np.array** | Se crean arrays a partir de listas con la convención np y se verifica que ahora la suma de vectores da el resultado esperado. |
| [07:23](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=443s) | **Arrays de una y dos dimensiones** | Se distingue un array 1D de una matriz 2D construida con una lista de listas, y se menciona que existen arrays de más dimensiones. |
| [08:25](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=505s) | **Indexación con corchetes y atributos ndim y dtype** | Se accede a elementos con corchetes y se consultan atributos como ndim, que indica la dimensión, y dtype, que indica el tipo de dato. |
| [09:30](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=570s) | **Arrays float y el atributo shape** | Se crea un array con float para representar decimales, se revisa su dtype y se menciona shape entre los demás atributos. |
| [10:02](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=602s) | **Métodos y funciones: sum sobre un array** | Se distingue método de función mostrando que x.sum() y np.sum(x) calculan la misma suma. |
| [11:04](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=664s) | **Reshape de un array unidimensional a 2x3** | Se transforma un array de longitud 6 en una matriz de 2 por 3 con reshape y se verifica su nueva forma. |
| [13:10](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=790s) | **Indexación con base cero** | Se explica que Python cuenta desde 0, por lo que la primera fila y la primera columna se acceden con el índice 0, 0. |
| [13:42](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=822s) | **Referencias en memoria: cambiar una vista cambia el original** | Se modifica un elemento de x_reshape y se ve que x también cambia porque ambos comparten la misma posición de memoria. |
| [14:46](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=886s) | **Views de NumPy en lugar de copias** | Se explica que NumPy crea una view siempre que puede en vez de copiar el array, lo que resulta más eficiente. |
| [15:19](https://www.youtube.com/watch?v=Cv1sx_HNRHM&t=919s) | **Números aleatorios y reproducibilidad con seed** | Se generan variables normales aleatorias y se muestra cómo fijar una semilla con default_rng para obtener resultados reproducibles. |
