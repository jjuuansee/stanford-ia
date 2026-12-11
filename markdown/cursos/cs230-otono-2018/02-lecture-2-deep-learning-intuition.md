# Lecture 2 - Deep Learning Intuition

**CS230 — Deep Learning (Otoño 2018)** · Clase 2 de 10 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=AwQHqWyHRpU)

## Resumen

Clase introductoria de Deep Learning en Stanford CS230 (otoño 2018) que propone una forma sistemática de encarar proyectos: recolección y etiquetado de datos, elección de arquitectura y diseño de la función de pérdida. El docente lo ilustra con casos concretos como clasificación día/noche, verificación facial, transferencia de estilo artístico y detección de wake words, y cierra con logística del curso.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Modelo = arquitectura + parámetros, Función de pérdida y gradiente, Forward propagation y backpropagation, One-hot vs. multi-hot encoding, Sigmoid vs. softmax según la clase, Encodings/embeddings por capa, Partición train/validation/test y balance de clases, Log-likelihood (pérdida logística), Triplet loss y margen alpha, Neural style transfer y Gram matrix, Generación sintética de datos con etiquetado automático, Pérdida de YOLO para detección de objetos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=AwQHqWyHRpU) | **Bienvenida, encuesta interactiva y objetivo de la clase** | Se presenta la herramienta de preguntas interactivas y el objetivo de dar una forma sistemática de pensar proyectos de deep learning. |
| [00:36](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=36s) | **Repaso: modelo, pérdida, gradiente y optimizadores** | Se repasa que un modelo es arquitectura más parámetros, cómo la función de pérdida y el gradiente ajustan esos parámetros, y qué hiperparámetros y optimizadores intervienen. |
| [05:21](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=321s) | **Clasificación multiclase: one-hot y multi-hot** | Se discute cómo modificar la regresión logística para varios animales, por qué el etiquetado define qué neurona aprende cada clase y cuándo usar softmax o sigmoid. |
| [09:43](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=583s) | **Notación de capas y concepto de encoding** | Se introduce la notación de activaciones por capa y se muestra cómo las capas profundas pasan de representaciones de píxeles a rasgos de alto nivel como bordes, ojos o nariz. |
| [12:21](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=741s) | **Caso día/noche: datos, resolución y arquitectura** | Se estima cuántas imágenes hacen falta según la complejidad de la tarea, la resolución mínima según desempeño humano (64x64) y la arquitectura adecuada. |
| [21:57](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=1317s) | **Pérdida logística y clasificación binaria** | Se justifica la pérdida de log-likelihood como función convexa y fácil de optimizar para clasificación, frente a la L1 que se usa en regresión. |
| [24:35](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=1475s) | **Verificación facial: datos, entrada y embeddings** | Se plantea validar IDs de estudiantes con cámara, se descarta comparar píxeles por iluminación y maquillaje, y se propone comparar vectores de encoding con un umbral de distancia. |
| [32:37](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=1957s) | **Triplet loss: anchor, positive y negative** | Se define la pérdida triplet que minimiza la distancia anchor-positive y maximiza la de anchor-negative, y se explica el rol del margen alpha para evitar la solución trivial de encoding cero. |
| [42:31](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=2551s) | **Reconocimiento facial 1-N, KNN y clustering** | Se pasa de verificación a reconocimiento comparando un vector contra toda la base con K-Nearest Neighbors, y se agrupan fotos del mismo rostro con K-Means, discutiendo cómo elegir K. |
| [48:31](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=2911s) | **Neural style transfer: optimizar la imagen, no la red** | Se plantea generar la imagen de contenido pintada con un estilo, usando una red preentrenada congelada, pérdida de contenido y estilo vía Gram matrix, y retropropagando hasta los píxeles. |
| [1:03:14](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=3794s) | **Trigger-word detection: planteo y etiquetado temporal** | Se analiza qué datos hacen falta para detectar la palabra activate en audios de 10 segundos y por qué etiquetar el instante posterior a la palabra funciona mejor que una etiqueta global. |
| [1:10:07](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=4207s) | **Generación sintética de datos y adquisición estratégica** | Se describe cómo insertar palabras positivas y negativas sobre ruido de fondo para generar millones de ejemplos con etiquetas automáticas, algo que puede marcar la diferencia entre empresas. |
| [1:13:15](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=4395s) | **Búsqueda de arquitectura, hiperparámetros y consulta a expertos** | Se relata cómo un experto corrigió los hiperparámetros de la transformada de Fourier y reemplazó la RNN grande por convoluciones y batch norm, y se menciona la variante con triplet loss. |
| [1:18:33](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=4713s) | **Pérdida de YOLO y detección de objetos** | Se desglosa la función de pérdida de YOLO en términos de centro y tamaño de la caja, objectness, penalidad por ausencia de objeto y clasificación, y por qué se usa raíz cuadrada en el ancho y alto. |
| [1:21:43](https://www.youtube.com/watch?v=AwQHqWyHRpU&t=4903s) | **Entregas de la semana, mentorías y créditos GPU** | Se repasan los módulos y assignments de la semana siguiente, las mentorías TA obligatorias según hitos del proyecto y las secciones de viernes con neural style transfer. |
