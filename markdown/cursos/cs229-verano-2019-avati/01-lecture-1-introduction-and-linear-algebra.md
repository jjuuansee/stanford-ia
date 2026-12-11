# Lecture 1 - Introduction and Linear Algebra

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 1 de 23 · 1 h 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=KzH1ovd4Ots)

## Resumen

Es la primera clase del CS229 de Stanford (verano 2019), dictada por Anand Avati. Presenta la logística del curso, define machine learning y sus tipos principales (supervisado, no supervisado, refuerzo) con ejemplos, y después hace un repaso de álgebra lineal con vectores, matrices, rango, proyecciones y autovalores.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** machine learning, aprendizaje supervisado, aprendizaje no supervisado, aprendizaje por refuerzo, representation learning, matriz de diseño, producto interno y producto externo, rango de una matriz, espacio fila y espacio nulo, proyección ortogonal, autovalores y autovectores

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KzH1ovd4Ots) | **Equipo docente, objetivos y prerrequisitos del curso** | Se presenta al equipo docente y se explican los tres objetivos del curso junto con los prerrequisitos de programación, probabilidad y álgebra lineal. |
| [03:50](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=230s) | **Código de honor y estructura de evaluación** | Se explica qué colaboración está permitida en los homeworks, qué está prohibido (usar soluciones de años anteriores) y cómo funcionan los tres homeworks y el examen final take-home. |
| [06:30](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=390s) | **Sitio del curso, Piazza y Gradescope** | Se recorren el sitio web con syllabus y calendarios, y se indica cómo usar Piazza para consultas y Gradescope para las entregas. |
| [11:51](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=711s) | **Definición de machine learning: Samuel y Mitchell** | Se cuenta el programa de damas de Arthur Samuel y se da la definición de Tom Mitchell, que caracteriza a machine learning por mejorar con la experiencia (datos). |
| [14:29](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=869s) | **Relación entre IA, machine learning y deep learning** | Se distingue la IA como campo amplio, machine learning como un enfoque basado en datos dentro de ella, y deep learning como una subárea con redes neuronales que avanzó mucho en los últimos años. |
| [17:43](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1063s) | **Aplicaciones recientes: visión, voz y traducción** | Se repasan avances en visión por computadora con ImageNet y CNNs, en autos autónomos, en reconocimiento de voz y en traducción automática, incluida la traducción no supervisada. |
| [19:49](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1189s) | **Aprendizaje por refuerzo: Atari y AlphaGo** | Se muestran agentes que aprenden a jugar juegos de Atari desde los píxeles y AlphaGo, que superó a los mejores jugadores de Go. |
| [21:25](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1285s) | **Mapa del curso: regresión, clasificación y tipos de aprendizaje** | Se presenta el plan del curso y se distinguen regresión (salida real) de clasificación (salida discreta), y aprendizaje supervisado (pares input-output) de no supervisado (buscar estructura). |
| [24:36](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1476s) | **Deep learning como aprendizaje de representaciones** | Se explica que deep learning aprende la representación de los datos junto con la tarea final, a diferencia de los enfoques que la diseñan a mano. |
| [25:08](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1508s) | **Bias-variance, generalización y teoría del aprendizaje** | Se adelantan los temas de teoría como bias-variance, generalización y uniform convergence, que explican por qué un modelo entrenado funciona fuera del training set. |
| [26:13](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1573s) | **Ejemplo supervisado: clasificación de dígitos MNIST** | Se usa MNIST como ejemplo de clasificación multiclase de imágenes en escala de grises, con 10 clases de dígitos, que será parte de un homework. |
| [27:49](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1669s) | **Ejemplo no supervisado: separación de voces (cocktail party)** | Se muestra cómo separar las voces de dos hablantes a partir de dos grabaciones mezcladas, sin supervisión, y se anticipa el algoritmo ICA del homework. |
| [31:02](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=1862s) | **Ejemplo de RL: balancear un cart-pole** | Se muestra un agente que aprende por episodios a balancear un palo sobre un carrito y se aclara que hace falta tener tantos clips como hablantes en el ejemplo anterior. |
| [33:22](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=2002s) | **Notación: vectores, matrices, transpuesta y traza** | Se definen vectores como elementos de R^d y matrices como grillas de m por n, junto con la transpuesta, las matrices identidad, diagonal y simétrica, y la traza. |
| [41:14](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=2474s) | **Producto interno y producto externo de vectores** | Se diferencia el producto interno, que da un escalar y exige igual dimensión, del producto externo, que genera una matriz de rango uno. |
| [50:29](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=3029s) | **Producto matriz-vector y matriz-matriz: dos interpretaciones** | Se explica Ax como productos internos fila por fila o como combinación de columnas, y el producto de matrices como suma de productos externos o como productos internos. |
| [59:23](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=3563s) | **Usos del álgebra lineal en ML: datos, covarianza y gradientes** | Se muestra cómo se representan los datos como matriz de diseño y vectores de precios, y cómo aparecen matrices y vectores en covarianzas, gradientes, Hessianos y Jacobianos. |
| [1:05:17](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=3917s) | **Matriz como función entre espacios de entrada y salida** | Se interpreta A como una función que transforma vectores de un espacio en otro, y se explica que si A es de rango completo existe una biyección con inversa. |
| [1:12:06](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=4326s) | **Matrices de rango deficiente y subespacios** | Se muestra que una matriz de rango menor que su dimensión colapsa parte del espacio y que existen subespacios de entrada y salida que se corresponden biyectivamente. |
| [1:21:09](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=4869s) | **Proyección ortogonal, espacios fila y nulo, y matriz de proyección** | Se descompone un vector en su proyección sobre el espacio fila más una componente del espacio nulo, y se deriva la matriz de proyección sobre un vector y sobre varios, X(XᵀX)⁻¹Xᵀ. |
| [1:42:30](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=6150s) | **Transformación de la esfera unitaria en un elipsoide** | Se visualiza cómo una matriz cuadrada transforma la esfera unitaria en un elipsoide, separando el cambio de dirección y de magnitud. |
| [1:47:24](https://www.youtube.com/watch?v=KzH1ovd4Ots&t=6444s) | **Autovectores, autovalores y rango** | Se definen autovectores como direcciones que solo cambian de escala y autovalores como esa escala, y se concluye que el rango es la cantidad de autovalores no nulos. |
