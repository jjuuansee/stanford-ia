# Stanford Seminar - Deep Learning in Speech Recognition

**Videos sueltos de IA** · Clase 87 de 98 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=RBgfLvAOrss)

## Resumen

La charla hace un recorrido histórico por la IA y el machine learning, desde Turing hasta AlphaGo, y explica desde la intuición matemática cómo funcionan el perceptrón, la clasificación, el gradiente descendente y la backpropagation. Luego muestra cómo el deep learning transformó el reconocimiento de voz (DNN, GPUs, datos masivos) y cierra con aplicaciones reales como Siri, la detección de "hey Siri" y la síntesis de voz.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** perceptrón, función sigmoide, KL divergence / cross-entropy, gradient descent y SGD, mini-batch, backpropagation, softmax, modelo acústico vs. modelo de lenguaje, HMM y GMM, n-gramas y smoothing, DNN para reconocimiento de voz, pre-training no supervisado, MFCC y filterbanks, mixture density networks, detección de wake word en el dispositivo, síntesis concatenativa y unit selection

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RBgfLvAOrss) | **Historia de la IA y expectativas cambiantes** | Se repasan hitos desde Turing y Dartmouth hasta Eugene Goostman, AlphaGo y los ciclos de entusiasmo y de invierno de la IA. |
| [09:30](https://www.youtube.com/watch?v=RBgfLvAOrss&t=570s) | **Definición de machine learning y ejemplos** | Se definen ML según Samuel y Mitchell (tarea, métrica, experiencia) y se dan ejemplos como detección de spam y reconocimiento de escritura. |
| [12:39](https://www.youtube.com/watch?v=RBgfLvAOrss&t=759s) | **Clasificación binaria, separabilidad lineal y features** | Con el ejemplo del tumor benigno o maligno se muestra por qué un clasificador lineal no alcanza y cómo agregar features ayuda. |
| [14:44](https://www.youtube.com/watch?v=RBgfLvAOrss&t=884s) | **Perceptrón y derivación desde probabilidad** | Se presenta el perceptrón de Rosenblatt y se deriva la regla de actualización desde un modelo log-lineal con sigmoide. |
| [19:23](https://www.youtube.com/watch?v=RBgfLvAOrss&t=1163s) | **KL divergence, gradiente descendente y softmax** | Se deriva el gradiente de la cross-entropy, que resulta ser la diferencia entre predicción y target, y se extiende al caso multiclase con softmax. |
| [24:08](https://www.youtube.com/watch?v=RBgfLvAOrss&t=1448s) | **Perceptrón multicapa, backpropagation y mini-batches** | Se explica cómo apilar capas permite fronteras no lineales, cómo la regla de la cadena propaga los errores y por qué el SGD usa mini-batches. |
| [29:50](https://www.youtube.com/watch?v=RBgfLvAOrss&t=1790s) | **Modelo estadístico del reconocimiento de voz** | Se plantea el reconocimiento como maximizar P(W\|A) con Bayes, separando modelo acústico y modelo de lenguaje, con n-gramas, smoothing, HMM y GMM. |
| [37:14](https://www.youtube.com/watch?v=RBgfLvAOrss&t=2234s) | **Benchmarks de DARPA y el invierno de las redes** | Se muestra cómo los datasets y las competencias de DARPA impulsaron el progreso y por qué las redes neuronales quedaron rezagadas en los 90 y 2000. |
| [40:57](https://www.youtube.com/watch?v=RBgfLvAOrss&t=2457s) | **Preentrenamiento de Hinton y primeros DNN para habla** | Se describe el autoencoder con preentrenamiento no supervisado de 2006 y los primeros experimentos de deep neural networks para reconocimiento de voz, con una reducción de error de alrededor del 30%. |
| [44:38](https://www.youtube.com/watch?v=RBgfLvAOrss&t=2678s) | **Arquitectura DNN, GPUs y volumen de datos** | Se detalla la entrada de ventanas de espectrograma, la salida de 8000 estados y el rol de las GPUs y de las 1000 horas de datos en el resurgimiento. |
| [49:55](https://www.youtube.com/watch?v=RBgfLvAOrss&t=2995s) | **Features de audio: filterbanks y MFCC** | Se explica cómo se calculan los filterbanks, la DCT y los MFCC, y por qué las DNN ya no necesitan la decorrelación que exigían los GMM. |
| [51:30](https://www.youtube.com/watch?v=RBgfLvAOrss&t=3090s) | **Visualización de CNNs en imágenes y mejoras recientes** | Se muestran las features que aprenden las capas de una red de imágenes (bordes, partes, rostros) y luego se pasa a las mejoras del reconocimiento de voz de los últimos años. |
| [52:32](https://www.youtube.com/watch?v=RBgfLvAOrss&t=3152s) | **Mejoras recientes: MMI, regularización y otras arquitecturas** | Se comentan el entrenamiento a nivel de secuencia (MMI), batch normalization, entrenamiento distribuido, CNN, CTC y LSTM, y el valor de tener más datos. |
| [56:52](https://www.youtube.com/watch?v=RBgfLvAOrss&t=3412s) | **Aplicaciones en productos y arquitectura de Siri** | Se listan usos cotidianos como reconocimiento de escenas, modo retrato y dictado, y se describe la arquitectura de Siri con ASR, NLU y diálogo. |
| [1:01:40](https://www.youtube.com/watch?v=RBgfLvAOrss&t=3700s) | **Detección de "hey Siri" en el dispositivo** | Se explica el detector de wake word en dos etapas, con un procesador always-on y una DNN chica, para cuidar la batería en el reloj y el teléfono. |
| [1:05:31](https://www.youtube.com/watch?v=RBgfLvAOrss&t=3931s) | **Síntesis de voz: unit selection y redes neuronales** | Se recorre la síntesis paramétrica y concatenativa, y cómo las mixture density networks y las varianzas y deltas mejoran la costura entre unidades. |
| [1:11:55](https://www.youtube.com/watch?v=RBgfLvAOrss&t=4315s) | **Evaluación de la nueva voz y cierre** | Se comparan audios de la voz nueva con la anterior en iOS 9 y 10, se muestra una variante más expresiva y termina la charla. |
