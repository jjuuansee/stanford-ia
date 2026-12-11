# Lecture 6 - Deep Learning Project Strategy

**CS230 — Deep Learning (Otoño 2018)** · Clase 6 de 10 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=G5FNYxbW_Qw)

## Resumen

Clase de estrategia de proyectos de deep learning en la que el docente plantea el caso de un detector de frase de activación ("Robert turn on") y recorre, en formato de decisiones, cómo buscar literatura, armar datasets, etiquetar audio y diagnosticar problemas como el desbalance y el overfitting. Remarca que la velocidad de iteración y las decisiones tempranas pesan tanto como la técnica.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Estrategia de proyecto en ML, Detección de trigger word, Revisión de literatura en paralelo, Conjuntos train/dev/test, Etiquetado de audio por ventanas, Clasificación binaria sobre audio, Desbalance de clases, Reponderación y resampling, Overfitting y data augmentation, Mezcla de audio con ruido de fondo, Debugging iterativo del modelo, Velocidad de iteración como ventaja

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=G5FNYxbW_Qw) | **Dinámica interactiva y planteo del caso** | Se presenta la clase en formato elige tu propia aventura y se introduce el caso de un lámpara que se activa con la frase "Robert turn on". |
| [05:46](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=346s) | **Revisión de literatura y lectura en paralelo** | Se explica cómo explorar papers, blogs y código de forma paralela, con consejos sobre papers dudosos y cuándo contactar a los autores. |
| [11:05](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=665s) | **Implementación inicial y ausencia de consenso** | Se aclara que en detección de trigger words no hay consenso sobre el mejor algoritmo, así que conviene arrancar con una implementación rápida. |
| [12:05](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=725s) | **Qué datos reunir para el primer modelo** | Se discute qué conjuntos train/dev/test conviene juntar al principio y cuándo tiene sentido postergar la data augmentation. |
| [15:49](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=949s) | **Grabación de 100 clips de 10 segundos** | Se propone recolectar clips de audio de 10 segundos con personas reales y estimar el tiempo que lleva conseguirlos. |
| [20:05](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=1205s) | **Convertir audio en clasificación binaria** | Se explica cómo cortar ventanas de 3 segundos de cada clip y etiquetarlas como 0 o 1 para entrenar un clasificador binario. |
| [24:28](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=1468s) | **Alta accuracy con cero detecciones por desbalance** | Un modelo con 99,5% de accuracy que nunca detecta la frase muestra que la métrica no refleja lo que importa, y se analizan reponderación, resampling y etiquetado extendido. |
| [32:26](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=1946s) | **Flujo de trabajo como debugging iterativo** | Se sostiene que construir modelos se parece más a depurar software: se corrige un problema, aparece otro y se itera hasta que funcione. |
| [34:32](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=2072s) | **Overfitting y data augmentation con ruido** | Tras detectar un gap grande entre train y dev, se propone sintetizar datos superponiendo palabras y frases sobre fondos de ruido reales. |
| [38:11](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=2291s) | **Estimar costo de tres fuentes de ruido** | Se comparan tres formas de conseguir 10 horas de ruido de fondo (grabación propia, videos online y Mechanical Turk) estimando tiempos y calidad. |
| [45:27](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=2727s) | **Cierre técnico y dudas sobre el micrófono** | Se cierra la discusión sobre la calidad de los datos y se responde si el micrófono usado para grabar afecta el resultado final. |
| [47:02](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=2822s) | **Velocidad de iteración como ventaja competitiva** | Se argumenta que un equipo que llega al mismo resultado en la mitad del tiempo gana una ventaja sustancial frente a la competencia. |
| [49:39](https://www.youtube.com/watch?v=G5FNYxbW_Qw&t=2979s) | **Encuesta de cierre de la clase** | Se pide a los estudiantes completar una encuesta anónima de feedback para mejorar el curso y se cierra la sesión. |
