# Neuroscience-Inspired Artificial Intelligence

**CS25 — Transformers United** · Clase 18 de 50 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=L4DC7e6g2iI)

## Resumen

Dos charlas de Stanford CS25. Primero, Ramsauer... en realidad Trenton Bricken presenta cómo Sparse Distributed Memory (SDM), un modelo de memoria de 1988, aproxima la operación de attention de los transformers, con una mirada desde la biología y el cerebelo. Después, Will (UCL, Gatsby) explica el modelo TEM, que relaciona el sistema hipocampo-entorrinal con los transformers y la memoria asociativa tipo Hopfield.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Sparse Distributed Memory (SDM), Attention y softmax, Distancia de Hamming, Intersección de hiperesferas, Coeficiente beta, Circuito del cerebelo (granule cells y Purkinje), Fibras trepadoras, Redes de Hopfield modernas, Place cells y grid cells, Modelo TEM (Tolman-Eichenbaum Machine), Separación de estructura y memoria, Memoria asociativa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=L4DC7e6g2iI) | **Presentación: attention aproxima Sparse Distributed Memory** | Se introduce la tesis de que la operación de attention se puede ver como una aproximación de SDM, una memoria asociativa biológicamente plausible. |
| [01:43](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=103s) | **SDM: motivación, escritura y lectura** | Se explican las operaciones de escritura y lectura en un espacio vectorial binario de alta dimensión usando neuronas hipotéticas y radios de activación. |
| [06:34](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=394s) | **Regla de lectura de SDM y ecuación de attention** | Se desglosa la regla de actualización de SDM como suma ponderada por intersecciones y se repasa la ecuación de attention con keys, queries y values. |
| [12:29](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=749s) | **Preguntas sobre el origen y el softmax** | Se discute quién inventó la ecuación de attention y por qué el softmax es tan importante frente a alternativas como Linformer. |
| [15:05](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=905s) | **Decaimiento exponencial y ajuste del coeficiente beta** | Se muestra que la intersección de círculos decae aproximadamente de forma exponencial en espacios de alta dimensión y que puede ajustarse con un beta equivalente al del softmax. |
| [19:49](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=1189s) | **Equivalencia formal entre attention y SDM** | Se muestra que, con keys y queries normalizadas, attention se aproxima cerrando la expresión con la intersección de hiperesferas, y se presenta la versión continua de SDM. |
| [22:27](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=1347s) | **Beta aprendido, LayerNorm y preguntas abiertas** | Se comparan los betas aprendidos en tareas de traducción con los óptimos de SDM, se relaciona LayerNorm con la normalización L2 y se plantean preguntas abiertas sobre el cerebelo. |
| [26:39](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=1599s) | **Circuito del cerebelo: granule cells y Purkinje** | Se mapea cada operación de SDM a las células del cerebelo: fibras musgosas, granule cells, fibras paralelas, fibras trepadoras y células de Purkinje. |
| [33:58](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=2038s) | **Preguntas sobre memoria a corto plazo y validación** | Se debate si SDM sirve para memoria de corto plazo, la diferencia entre la perspectiva de neuronas y la de patrones, y cómo probar experimentalmente la hipótesis. |
| [42:23](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=2543s) | **Introducción de Will y el problema del mapa cognitivo** | Se presenta al segundo expositor y se plantea cómo el cerebro separa la estructura del mundo de las experiencias para generalizar entre tareas. |
| [47:07](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=2827s) | **Evidencia neurocientífica: place cells, grid cells y memoria** | Se repasan experimentos con ratas, place cells, grid cells, taxistas de Londres y el caso de HM que muestran el rol del hipocampo y la corteza entorrinal. |
| [55:22](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=3322s) | **Grid cells en espacios cognitivos abstractos** | Se muestra con el experimento de stretchy birds que la corteza entorrinal representa estructuras abstractas y no solo el espacio físico. |
| [59:30](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=3570s) | **Modelo TEM: separar estructura y memoria** | Se describe la arquitectura del modelo, donde la corteza entorrinal medial codifica la estructura con path integration, la lateral codifica los estímulos y el hipocampo los une. |
| [1:02:36](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=3756s) | **Hopfield networks como memoria asociativa** | Se explica cómo una red recurrente de tipo Hopfield guarda patrones como suma de productos externos y recupera memorias por dinámica de atractores. |
| [1:05:16](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=3916s) | **Resultados de TEM y preguntas del público** | Se muestran curvas de aprendizaje que escalan con los nodos visitados y patrones de respuesta parecidos a place cells y grid cells, junto con preguntas sobre el alcance del modelo. |
| [1:11:08](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=4268s) | **TEM como transformer y Hopfield moderno como atención** | Se mapea TEM a un transformer con keys y queries iguales, atención causal y codificación posicional, y se muestra que el Hopfield moderno con softmax implementa attention. |
| [1:16:16](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=4576s) | **Contexto, extensiones y conclusiones del modelo** | Se discute cómo seleccionar la memoria de un entorno usando contexto, la escalabilidad del modelo con inputs adicionales y las conclusiones sobre la relación entre IA y neurociencia. |
| [1:19:59](https://www.youtube.com/watch?v=L4DC7e6g2iI&t=4799s) | **Q&A final: módulos y origen de los grid cells** | Se responden preguntas sobre cómo se identifican neuronas individuales con tetrodos, la organización modular de los grid cells y si su estructura es innata o aprendida. |
