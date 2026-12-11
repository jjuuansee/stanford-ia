# Stanford Seminar - fastai: A Layered API for Deep Learning

**Videos sueltos de IA** · Clase 63 de 98 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=1TfI88uQNj8)

## Resumen

Jeremy Howard presenta fast.ai, un laboratorio sin fines de lucro que busca acercar el deep learning a expertos de otros dominios mediante software, cursos y una comunidad activa. Explica el diseño en capas de su librería, construida sobre PyTorch, con tensores tipados, un bucle de entrenamiento basado en callbacks y bloques de datos reutilizables.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** transfer learning, fine-tuning, callbacks, bloque de datos (data block), tensores tipados, dispatch por tipos, pipelines reversibles, activaciones muertas, super-convergence, redimensionado progresivo de imágenes, mixup, optimizadores desacoplados (AdamW, LAMB), hiperparámetros por defecto, PyTorch

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1TfI88uQNj8) | **Misión de fast.ai: democratizar el deep learning** | Howard cuenta por qué fundó el laboratorio, qué hace (software, investigación, enseñanza y comunidad) y que todo es gratuito y open source. |
| [04:24](https://www.youtube.com/watch?v=1TfI88uQNj8&t=264s) | **Curso práctico y comunidad de alumnos** | Describe el curso online de 14 lecciones, sus prerrequisitos y ejemplos de alumnos sin formación matemática que construyeron proyectos reales. |
| [06:32](https://www.youtube.com/watch?v=1TfI88uQNj8&t=392s) | **Casos de expertos de otros dominios** | Muestra aplicaciones de alumnos en clasificación de edificios, sonido ambiental, genómica y colorización de imágenes, con resultados competitivos. |
| [11:46](https://www.youtube.com/watch?v=1TfI88uQNj8&t=706s) | **Transfer learning de visión a NLP** | Relata cómo una técnica de visión mejoró el estado del arte en IMDB y derivó en ULMFiT, GPT y BERT. |
| [13:20](https://www.youtube.com/watch?v=1TfI88uQNj8&t=800s) | **Hiperparámetros por defecto frente a AutoML** | Explica cómo encontraron con experimentos un conjunto de hiperparámetros que funciona bien sin búsqueda costosa y lo incorporaron como defaults de la librería. |
| [15:28](https://www.youtube.com/watch?v=1TfI88uQNj8&t=928s) | **Acceso a recursos: competir sin cómputo masivo** | Argumenta que mucha gente descarta el deep learning por no tener los recursos de Google u OpenAI, y que un laboratorio pequeño puede obtener buenos resultados. |
| [16:30](https://www.youtube.com/watch?v=1TfI88uQNj8&t=990s) | **DAWNBench y super-convergence** | Cuenta cómo ganaron DAWNBench entrenando con imágenes pequeñas y redimensionado progresivo, y cómo el trabajo de Leslie Smith sobre learning rates altos aceleró el entrenamiento. |
| [20:39](https://www.youtube.com/watch?v=1TfI88uQNj8&t=1239s) | **Refactoring y diseño de una API en capas** | Expone cómo llevar prácticas de ingeniería de software al deep learning y presenta la arquitectura de aplicaciones, capa intermedia y fundamentos, incluido el tensor tipado. |
| [25:21](https://www.youtube.com/watch?v=1TfI88uQNj8&t=1521s) | **Transfer learning integrado y diagnóstico de activaciones** | Muestra el método fine-tune y los gráficos de activaciones que revelaron que ReLU producía activaciones casi todas en cero, y cómo corregirlo centrando la función. |
| [30:39](https://www.youtube.com/watch?v=1TfI88uQNj8&t=1839s) | **API de alto nivel para visión, texto y tablas** | Muestra pocas líneas de código para clasificación, segmentación, NLP, datos tabulares y filtrado colaborativo, con show_batch adaptado a cada tipo. |
| [32:13](https://www.youtube.com/watch?v=1TfI88uQNj8&t=1933s) | **Compatibilidad con PyTorch y bucle de entrenamiento** | Explica que la librería se apoya en PyTorch, cómo migrar código existente y cómo el bucle de entrenamiento clásico se vuelve complejo sin callbacks. |
| [36:25](https://www.youtube.com/watch?v=1TfI88uQNj8&t=2185s) | **Callbacks, notebooks y código legible** | Describe cómo los callbacks permiten early stopping, gradient clipping y nuevos papers sin tocar el bucle, y cómo se escribe la librería en notebooks con literate programming. |
| [38:30](https://www.youtube.com/watch?v=1TfI88uQNj8&t=2310s) | **Mixup implementado como callback** | Compara la versión de fast.ai de mixup, más corta y acelerada por GPU, con el código del paper y muestra por qué los callbacks lo hacen modular. |
| [40:05](https://www.youtube.com/watch?v=1TfI88uQNj8&t=2405s) | **Optimizadores modulares: AdamW y LAMB** | Muestra cómo factorizaron los optimizadores en dos ideas (llevar estado y actualizar parámetros) y cómo implementaron AdamW y LAMB rápidamente. |
| [43:14](https://www.youtube.com/watch?v=1TfI88uQNj8&t=2594s) | **Data block: tipos de entrada y salida** | Presenta el data block, donde se declaran tipos de entrada y salida, función de obtención de archivos, splitter y labeler, en lugar de decenas de clases. |
| [46:51](https://www.youtube.com/watch?v=1TfI88uQNj8&t=2811s) | **Dispatch por tipos y pipelines reversibles** | Explica el sistema de dispatch que aplica transformaciones según el tipo de cada componente de una tupla y los pipelines que pueden invertirse para mostrar predicciones. |
| [52:34](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3154s) | **Data loader para language modeling** | Cuenta por qué el data loader de language modeling era difícil de escribir en v1 y cómo los pipelines y callbacks lo simplificaron en v2. |
| [54:09](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3249s) | **Rendimiento y paralelización de tokenización** | Describe cómo la librería paraleliza la tokenización con generadores perezosos y por qué las partes críticas en C esquivan el GIL de Python. |
| [55:43](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3343s) | **Biblioteca de visión por computadora en GPU** | Explica una biblioteca de transformaciones geométricas que corre en GPU usando flow fields, operaciones perezosas y grid sample, escrita enteramente en Python. |
| [56:46](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3406s) | **Limitaciones: Python y GPUs NVIDIA** | Aclara que el código está casi todo en Python y que, por ahora, el buen rendimiento requiere GPUs NVIDIA, dependiendo de que otros fabricantes sumen librerías. |
| [57:59](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3479s) | **Versión 3 y decisiones de rediseño** | Explica por qué reescribieron todo para v2 tras 18 meses sin deadlines y qué esperan de v3, quizás con poco código o una interfaz gráfica. |
| [1:00:36](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3636s) | **Activaciones centradas, batch norm y publicación** | Responde preguntas sobre cómo batch norm no resuelve la media distinta de cero y menciona la publicación revisada por pares y el trabajo abierto en el foro. |
| [1:04:01](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3841s) | **Comunidad avanzada y grupos de estudio** | Describe la comunidad hardcore de alumnos, los grupos de estudio de audio y series temporales, y el cambio de TensorFlow a PyTorch en la investigación. |
| [1:05:40](https://www.youtube.com/watch?v=1TfI88uQNj8&t=3940s) | **Usos en biotecnología e industria** | Menciona un paper de biotecnología con fast.ai para análisis de proteínas y la integración de la librería en clusters HPC de una empresa farmacéutica. |
