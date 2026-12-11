# Lecture 6: Non-Parametric Few-Shot Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 5 de 14 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=ARQI7USUo5w)

## Resumen

La clase presenta el meta-learning no paramétrico para few-shot learning, donde en la inner loop se usan métodos como nearest neighbors sobre un espacio de embeddings aprendido. Recorre Siamese networks, matching networks y prototypical networks, y muestra un caso de estudio de diagnóstico dermatológico con pocos ejemplos. Cierra comparando las tres familias de meta-learning (black-box, optimization-based y no paramétrico) y revisando aplicaciones como imitation learning, descubrimiento de drogas, predicción de movimiento y generación de lenguaje.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Few-shot learning, Non-parametric learning, Nearest neighbors, Métrica de distancia en espacio de embeddings, Siamese networks, Matching networks, Prototypical networks, Mixture of prototypes, Consistencia y expresividad de meta-learners, Long-tail en datos dermatológicos, Imitation learning con one-shot, Second-order optimization en MAML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ARQI7USUo5w) | **Introducción y plan de la clase** | Se presentan los objetivos: non-parametric few-shot learning, su aplicación en la tarea 2 y los temas a cubrir. |
| [01:39](https://www.youtube.com/watch?v=ARQI7USUo5w&t=99s) | **Repaso de black-box y optimization-based meta-learning** | Se recuerdan los dos enfoques previos, sus ventajas (expresividad, estructura de optimización) y sus costos (optimización difícil, second-order). |
| [03:19](https://www.youtube.com/watch?v=ARQI7USUo5w&t=199s) | **Motivación: métodos paramétricos versus no paramétricos** | Se explica por qué en baja cantidad de datos conviene usar métodos no paramétricos en la inner loop, mientras que en meta-entrenamiento se usan paramétricos. |
| [06:26](https://www.youtube.com/watch?v=ARQI7USUo5w&t=386s) | **Nearest neighbors y elección de la distancia** | Se aplica nearest neighbors a clasificación de imágenes y se muestra que la distancia L2 en pixeles no captura bien la similitud perceptual. |
| [08:35](https://www.youtube.com/watch?v=ARQI7USUo5w&t=515s) | **Comparar en espacio de embeddings aprendido** | Se discute usar embeddings de una CNN preentrenada o aprendidos con meta-entrenamiento como espacio donde medir distancias. |
| [11:13](https://www.youtube.com/watch?v=ARQI7USUo5w&t=673s) | **Siamese networks como comparador binario** | Se entrena una red que decide si dos imágenes pertenecen a la misma clase y se usa para clasificar comparando el test con cada ejemplo de soporte. |
| [15:58](https://www.youtube.com/watch?v=ARQI7USUo5w&t=958s) | **Matching networks y coincidencia con N-way** | Se presenta matching networks, que entrena directamente para N-way clasificación usando una suma ponderada de etiquetas según similitudes de embeddings. |
| [22:21](https://www.youtube.com/watch?v=ARQI7USUo5w&t=1341s) | **Arquitectura de matching networks y relación con attention** | Se describen el encoder convolucional, el biLSTM sobre el conjunto de soporte y la similitud con mecanismos de attention, además de la generalización y el entrenamiento end to end. |
| [26:03](https://www.youtube.com/watch?v=ARQI7USUo5w&t=1563s) | **Prototypical networks y promedio por clase** | Para más de un shot se promedian los embeddings de cada clase en un prototipo y se clasifica por distancia al centroide. |
| [31:53](https://www.youtube.com/watch?v=ARQI7USUo5w&t=1913s) | **Extensiones: distancias aprendidas, mixtures y graph convolutions** | Se mencionan variantes que aprenden la métrica, usan múltiples prototipos por clase con mixtures o hacen message passing con graph convolutions. |
| [36:06](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2166s) | **Problema de diagnóstico dermatológico con pocos datos** | Se presentan los desafíos del dataset DermNet: datos personales, distribución long-tail y alta variabilidad intra-clase. |
| [38:46](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2326s) | **Setup 200-way con clases base y novel** | Se usan 150 clases base para meta-entrenar y 50 novel para evaluar, buscando un clasificador de 200 clases. |
| [40:21](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2421s) | **Prototypical clustering networks y unlabeled support** | Se explica la extensión con múltiples prototipos por clase y el uso de ejemplos sin etiqueta mediante k-means sobre el espacio aprendido. |
| [41:57](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2517s) | **Baselines, evaluación y resultados del caso dermatológico** | Se comparan PCN con prototypical networks, fine-tuning y un baseline con acceso a las 200 clases, medido con mean class accuracy. |
| [48:25](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2905s) | **Clasificación de texto y compresión de la comparación** | Se aclara que matching networks también se probó en clasificación de texto y se inicia la comparación formal de familias de métodos. |
| [48:56](https://www.youtube.com/watch?v=ARQI7USUo5w&t=2936s) | **Comparación de familias por computation graph** | Se analizan las tres familias como funciones que ingieren el training set y el test input, y se combinan componentes entre ellas. |
| [52:03](https://www.youtube.com/watch?v=ARQI7USUo5w&t=3123s) | **Expresividad y consistencia de los meta-learners** | Se compara qué tan expresivos son y si mejoran con más datos: black-box no garantiza consistencia, optimization-based y no paramétricos sí bajo ciertas condiciones. |
| [55:44](https://www.youtube.com/watch?v=ARQI7USUo5w&t=3344s) | **Pros, contras y convergencia de cada enfoque** | Se discuten la eficiencia de datos, el manejo de K grande, el costo de second-order y que en benchmarks de clasificación los métodos bien ajustados rinden parecido. |
| [59:26](https://www.youtube.com/watch?v=ARQI7USUo5w&t=3566s) | **Regresión, escalabilidad en K y uncertainty awareness** | Se responde cómo aplicar MAML a regresión con el ejemplo de sinusoides, por qué los no paramétricos escalan mal con K y se introduce la incertidumbre para active learning y seguridad. |
| [1:05:52](https://www.youtube.com/watch?v=ARQI7USUo5w&t=3952s) | **Aplicaciones: imitation learning con one-shot** | Un robot aprende a manipular objetos a partir de un video humano usando MAML con una inner loss aprendida. |
| [1:08:35](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4115s) | **Predicción de propiedades moleculares con pocos datos** | Se evalúan variantes de MAML con gated graph neural networks para predecir propiedades de moléculas, superando a kNN y fine-tuning. |
| [1:10:10](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4210s) | **Predicción de movimiento humano few-shot** | Un híbrido de MAML con regla de actualización aprendida y RNN predice movimientos futuros a partir de pocos pasos pasados, con aplicación en interacción humano-robot y conducción. |
| [1:12:18](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4338s) | **GPT-3 como black-box meta-learner en lenguaje** | Se presenta cómo tareas como corrección ortográfica, matemática y traducción se formulan como generación de lenguaje y se ejemplifica con one-shot desde definiciones. |
| [1:15:32](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4532s) | **Omniglot: shuffle de alfabetos al armar tareas** | Se discute si conviene muestrear los caracteres de un mismo alfabeto o de alfabetos distintos al armar las tareas del homework. |
| [1:19:12](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4752s) | **Preguntas sobre el setup de 150 y 200 clases** | Se aclara cómo se entrena con 150 clases base, cómo se agregan prototipos de las clases novel en test y la discrepancia entre entrenamiento y test. |
| [1:21:51](https://www.youtube.com/watch?v=ARQI7USUo5w&t=4911s) | **Formato de entrenamiento de GPT-3 y cierre** | Se aclara que en GPT-3 no hay x_test explícito, que D_train se pasa completo al modelo, y se cierra la clase. |
