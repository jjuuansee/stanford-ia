# Stanford CS229: Machine Learning Lecture 1 - Andrew Ng (Autumn 2018)

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 1 de 21 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=jGwO_UgTS7I)

## Resumen

Andrew Ng abre CS229 presentando la logística del curso: equipo docente, prerrequisitos, honor code, proyectos y cambios respecto de otros años. Después introduce qué es machine learning, su definición clásica y las grandes familias de técnicas, con ejemplos de aprendizaje supervisado, no supervisado y por refuerzo.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** aprendizaje supervisado, aprendizaje no supervisado, regresión, clasificación, regresión logística, Support Vector Machine y kernels, clustering (K-means), Independent Components Analysis (ICA), aprendizaje por refuerzo, backpropagation, gradient descent, estrategia sistemática de ML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jGwO_UgTS7I) | **Bienvenida y ML como nueva electricidad** | Se presenta el curso y se explica por qué la IA y el machine learning transforman la industria y generan oportunidades laborales. |
| [04:14](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=254s) | **Equipo docente, grabaciones y objetivos** | Se explica la organización del aula y las grabaciones, se presenta al equipo de TAs y se fijan los objetivos del curso. |
| [09:32](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=572s) | **Prerrequisitos, cambios del curso y honor code** | Se detallan los conocimientos previos necesarios (probabilidad, álgebra lineal, estructuras de datos), el cambio a Python y las reglas de colaboración en las tareas. |
| [15:22](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=922s) | **Proyecto final: grupos y temas** | Se explica la modalidad de proyectos en grupos de hasta tres personas, los criterios de evaluación y se sugiere buscar ideas y compañeros. |
| [20:18](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=1218s) | **Secciones de discusión y Piazza** | Se describen las secciones de discusión opcionales de los viernes y el uso de Piazza y el correo del equipo para consultas. |
| [25:06](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=1506s) | **Cambios de formato y preguntas del curso** | Se anuncia un midterm take-home en lugar del examen presencial y se responde sobre grabación, horarios de consulta y ofertas de otros trimestres. |
| [28:20](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=1700s) | **Entregas y diferencias con CS229a y CS230** | Se revisa el calendario de homeworks y proyectos y se compara CS229 con CS229a (más aplicado) y CS230 (deep learning), con sugerencias para elegir. |
| [34:11](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=2051s) | **Motivación y definición de machine learning** | Se plantea la visión del docente sobre el impacto social del ML y se citan las definiciones de Arthur Samuel y de Tom Mitchell sobre aprendizaje con experiencia. |
| [39:27](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=2367s) | **Aprendizaje supervisado: regresión de precios** | Se introduce el aprendizaje supervisado con el ejemplo de precios de casas en Palo Alto, ajustando una recta o una cuadrática para predecir un valor continuo. |
| [43:16](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=2596s) | **Clasificación de tumores y regresión logística** | Se presenta la clasificación binaria con tumores benignos y malignos, la representación con positivos y negativos y la idea de la regresión logística. |
| [48:49](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=2929s) | **Alta dimensión y SVM con kernels** | Se explica cómo tratar muchas features, por qué no se pueden graficar y la idea de las SVM con kernels que permiten trabajar con infinitas features. |
| [52:02](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=3122s) | **Demo de conducción autónoma con redes neuronales** | Se muestra el video de ALVINN, donde una red neuronal aprende a conducir imitando al humano con datos etiquetados de la cámara y el volante. |
| [57:54](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=3474s) | **Estrategia sistemática y debugging de ML** | Se argumenta que la práctica de ML debe volverse un proceso de ingeniería sistemático en lugar de magia negra, con decisiones estratégicas bien fundadas. |
| [1:03:11](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=3791s) | **Plan del curso y aprendizaje no supervisado** | Se resume el plan de temas (deep learning, aprendizaje no supervisado) y se introduce el clustering con K-means y ejemplos como noticias, genética y segmentación de clientes. |
| [1:11:03](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=4263s) | **Aprendizaje por refuerzo: helicóptero y robots** | Se explica el aprendizaje por refuerzo mediante la analogía del entrenamiento de un perro, con ejemplos del helicóptero autónomo, robots y juegos como Atari y Go. |
| [1:14:40](https://www.youtube.com/watch?v=jGwO_UgTS7I&t=4480s) | **Cierre y primeras tareas del curso** | Se cierra la clase invitando a conocer compañeros, formar grupos de estudio y participar en Piazza, y se anuncia la próxima clase. |
