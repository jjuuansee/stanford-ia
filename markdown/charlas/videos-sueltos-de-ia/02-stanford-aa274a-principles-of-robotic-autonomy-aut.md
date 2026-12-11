# Stanford AA274A Principles of Robotic Autonomy | Autumn 2019 | Modern Computer Vision

**Videos sueltos de IA** · Clase 2 de 98 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=9kKEACFMQEM)

## Resumen

La clase de Stanford AA274A (otoño 2019) es una charla de Boris sobre visión por computadora moderna aplicada a robótica. Repasa la visión clásica basada en feature engineering (HOG+SVM, K-means, modelos gráficos, SLAM geométrico) y muestra el cambio que trajo AlexNet y las CNNs en 2012. También incluye la logística del curso, con la extensión de la tarea 3 y las dudas sobre secciones y notas.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Feature engineering, HOG + SVM, Sliding window, K-means clustering, Segmentación semántica, Modelos gráficos probabilísticos, SLAM (ORB-SLAM, DSO), Loop closure, Gradient descent, ImageNet / ILSVRC 2012, Convolutional neural networks (CNN), Detección y regresión de bounding boxes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9kKEACFMQEM) | **Logística del curso: feedback, tareas y examen parcial** | Se responde al feedback de los alumnos sobre las secciones prácticas, la corrección automática de la tarea 3, la extensión de su entrega al 5 de noviembre y la publicación de notas del parcial. |
| [06:47](https://www.youtube.com/watch?v=9kKEACFMQEM&t=407s) | **Presentación de la clase sobre percepción moderna** | Boris introduce el tema: el cambio de la percepción clásica a los métodos de machine learning y el objetivo de entender qué cambió alrededor de 2012. |
| [09:25](https://www.youtube.com/watch?v=9kKEACFMQEM&t=565s) | **Visión clásica basada en ingeniería de features** | Se describe la etapa de principios de los 2000, dominada por detectores y descriptores como SIFT, SURF y ORB, que aplicaban conocimiento humano para extraer información de los píxeles. |
| [11:30](https://www.youtube.com/watch?v=9kKEACFMQEM&t=690s) | **Detección de objetos con ventana deslizante y HOG-SVM** | Se explica el pipeline clásico de describir regiones con HOG, clasificarlas con un SVM lineal y deslizar la ventana para detectar objetos a distintas escalas. |
| [16:08](https://www.youtube.com/watch?v=9kKEACFMQEM&t=968s) | **Segmentación semántica con clustering K-means** | Se muestra cómo mapear cada píxel a un espacio de 5 dimensiones (x, y, RGB) para agruparlos con K-means, y cómo el parámetro K actúa también como una forma de compresión. |
| [25:00](https://www.youtube.com/watch?v=9kKEACFMQEM&t=1500s) | **Segmentación con modelos gráficos probabilísticos** | Se presentan los campos aleatorios sobre la estructura de grilla de la imagen, que suavizan la predicción inicial ruidosa de un clasificador usando relaciones entre píxeles vecinos. |
| [30:10](https://www.youtube.com/watch?v=9kKEACFMQEM&t=1810s) | **SLAM: ORB-SLAM, métodos densos y loop closure** | Se comparan ORB-SLAM, que localiza bien pero mapea poco denso, con DSO, más denso y estable, y se explica cómo el loop closure corrige la deriva acumulada al volver a un lugar conocido. |
| [40:34](https://www.youtube.com/watch?v=9kKEACFMQEM&t=2434s) | **Ingeniería necesaria para SLAM en tiempo real** | Se destaca que estos sistemas corren a más de 30 Hz en CPUs modestas gracias a un enorme esfuerzo de software engineering, sobre todo en el mantenimiento del mapa global. |
| [42:07](https://www.youtube.com/watch?v=9kKEACFMQEM&t=2527s) | **Machine learning, funciones de pérdida y gradient descent** | Se introduce el marco de machine learning como minimizar una función de pérdida respecto a parámetros ajustables, con gradient descent como método de optimización, y se señala que las imágenes no aprovechaban bien su estructura. |
| [46:47](https://www.youtube.com/watch?v=9kKEACFMQEM&t=2807s) | **ImageNet (ILSVRC) y el salto de error en 2012** | Se muestra el desafío ILSVRC, donde los métodos tradicionales llegaban a cerca de 26% de error y AlexNet, con CNNs, bajó a 16%, un salto inédito. |
| [50:26](https://www.youtube.com/watch?v=9kKEACFMQEM&t=3026s) | **Qué es una CNN y los filtros que aprende** | Se explica que una CNN aplica en cascada convoluciones con filtros entrenables en lugar de diseñados a mano, y se muestra cómo las primeras capas aprenden detectores de bordes y las capas superiores patrones más abstractos. |
| [56:08](https://www.youtube.com/watch?v=9kKEACFMQEM&t=3368s) | **Demo de visualización de una CNN reconociendo dígitos** | Boris dibuja números a mano en una visualización 3D de una red y muestra qué regiones de la imagen activan cada capa, y cómo la red puede equivocarse con entradas ambiguas. |
| [1:02:19](https://www.youtube.com/watch?v=9kKEACFMQEM&t=3739s) | **Evolución de arquitecturas CNN hasta rendimiento superhumano** | Se repasa la carrera de AlexNet, VGG y ResNet de 8 a 152 capas, el error humano de alrededor de 5% en ImageNet, y el costo de entrenamiento y de inferencia de las redes profundas. |
| [1:05:24](https://www.youtube.com/watch?v=9kKEACFMQEM&t=3924s) | **Detección y segmentación de objetos con CNNs** | Se explica cómo una sola red predice regiones y clases con un término de clasificación y otro de regresión para las bounding boxes, y cómo se usa para tracking y predicción de movimiento, como en Uber. |
| [1:08:29](https://www.youtube.com/watch?v=9kKEACFMQEM&t=4109s) | **CNNs para estimar profundidad y mejorar SLAM** | Se muestra que las CNNs mejoran la predicción de estructura 3D frente a métodos basados en features, con una precisión de profundidad de 66% frente a 12%, manteniendo rendimiento en tiempo real. |
| [1:10:34](https://www.youtube.com/watch?v=9kKEACFMQEM&t=4234s) | **Heterogeneidad de sensores en vehículos autónomos** | Se describe la variedad de sensores de un Waymo (lidars, cámaras, GPS, IMU, encoders) y cómo el deep learning permite integrar estas modalidades como canales adicionales de la red. |
| [1:12:06](https://www.youtube.com/watch?v=9kKEACFMQEM&t=4326s) | **Cierre: de la ingeniería manual al aprendizaje de features** | Se resume el cambio de métodos con mucha ingeniería manual a redes que aprenden features y descriptores, se menciona el impacto en NLP y robótica, y se plantea que la interpretabilidad sigue siendo un problema abierto. |
