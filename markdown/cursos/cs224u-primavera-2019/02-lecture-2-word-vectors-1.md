# Lecture 2  – Word Vectors 1

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 2 de 15 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=IYMYI9AJpQs)

## Resumen

Primera clase de la unidad de representaciones distribucionales de palabras en CS224U. Explica cómo una matriz de coocurrencias captura información semántica latente, y compara decisiones de diseño, medidas de comparación de vectores y esquemas de reponderación como PMI. Cierra presentando la primera tarea y el bake-off de similitud de palabras.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Matriz de coocurrencia, Hipótesis distribucional, Diseño de matriz (word by word, word by document), Ventana de contexto y escalado de coocurrencias, Distancia euclídea y normalización L2, Similitud coseno, Jaccard, Dice y matching, Divergencia KL y Jensen-Shannon, Reponderación observed over expected, Pointwise mutual information (PMI), Similitud de palabras (word similarity), Bake-off y Homework 1

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IYMYI9AJpQs) | **Entregas en Canvas y formación de grupos** | Se explica cómo subir notebooks a Canvas y cómo unirse a grupos prearmados para cada assignment y bake-off. |
| [03:48](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=228s) | **Orientación: calendario, Python y panel de industria** | Se presentan la página del curso, la sesión de Python y Jupyter, las fechas de los paneles de industria y los horarios de consulta. |
| [07:32](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=452s) | **Anuncios: Piazza, GPUs y créditos de nube** | Se mencionan las guías de configuración en Piazza, la ayuda para usar GPUs locales y la gestión de créditos de nube para proyectos. |
| [09:10](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=550s) | **Assignments, bake-off y uso de screencasts** | Se explica que el assignment y el bake-off forman un mini proyecto, y cómo usar los screencasts y notebooks junto con las diapositivas. |
| [11:47](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=707s) | **Mapa de la unidad de representaciones distribucionales** | Se describe el recorrido de la unidad: diseño de matrices, comparación de vectores, reponderación, reducción de dimensionalidad y retrofitting. |
| [12:49](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=769s) | **La idea central: significado latente en coocurrencias** | Se muestra que filas de una matriz de coocurrencias contienen información semántica, con el ejemplo del experimento de aprendizaje sobre sentimiento. |
| [16:28](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=988s) | **Objetivos, lecturas y hipótesis distribucional** | Se presentan las lecturas recomendadas y las citas de Firth, Wittgenstein y Harris que sostienen la hipótesis distribucional. |
| [19:33](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=1173s) | **Decisiones de diseño de la matriz** | Se comparan las matrices word by word, word by document, de contexto de diálogo y de rasgos fonológicos, y cómo cambian los resultados. |
| [29:36](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=1776s) | **Definir coocurrencia: ventana y escalado** | Se explica cómo elegir el tamaño de la ventana y el esquema de escalado, y su efecto en información sintáctica frente a temática. |
| [33:52](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=2032s) | **Datasets IMDB y Gigaword con pandas** | Se cargan las matrices de IMDB y Gigaword de 5000 por 5000, con dos configuraciones extremas de ventana y escalado, y se muestra cómo operarlas en pandas. |
| [36:40](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=2200s) | **Comparación de vectores: euclídea, L2 y coseno** | Con el ejemplo A, B, C se muestra que la distancia euclídea favorece la magnitud, y que la normalización L2 y el coseno capturan similitud proporcional. |
| [45:41](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=2741s) | **Medidas de matching, Jaccard y Dice** | Se define el matching coefficient como suma de mínimos y su relación con Jaccard y Dice, interpretados como intersección sobre unión en espacios continuos. |
| [52:04](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=3124s) | **Métricas probabilísticas: KL y Jensen-Shannon** | Se presentan la divergencia KL con sus problemas de asimetría y ceros, sus variantes simétricas y la distancia Jensen-Shannon, junto con relaciones entre métricas. |
| [56:54](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=3414s) | **Limitaciones de los conteos crudos** | Se muestra que con conteos crudos 'good' y 'excellent' quedan más lejos que 'good' y 'bad', y que los vecinos de 'bad' son ruidosos. |
| [1:01:11](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=3671s) | **Reponderación: observed over expected y PMI** | Se introduce la reponderación comparando cada celda con su valor esperado según fila y columna, y PMI como observed over expected en log-espacio, con su tendencia a amplificar valores pequeños poco confiables. |
| [1:10:37](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=4237s) | **Homework 1 y bake-off de similitud de palabras** | Se describe la tarea de similitud de palabras con datasets humanos, las etapas de desarrollo, la evaluación por correlación y las pautas para el bake-off con datasets nuevos. |
| [1:16:17](https://www.youtube.com/watch?v=IYMYI9AJpQs&t=4577s) | **Cierre y envío del bake-off** | Se explica cómo enviar el notebook del bake-off, que luego los TAs analizarán para extraer lecciones, y se anuncia que la próxima clase seguirá con más reponderación. |
