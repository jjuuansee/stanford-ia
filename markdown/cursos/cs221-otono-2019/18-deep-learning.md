# Deep Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 18 de 19 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=7v933EUdxzU)

## Resumen

Clase introductoria de deep learning del curso CS221 de Stanford (otoño 2019) que recorre la historia de las redes neuronales, su entrenamiento con gradient descent y backpropagation, y las arquitecturas principales: feedforward, CNN, RNN/LSTM y atención. Cierra con el aprendizaje no supervisado (autoencoders, VAE y BERT) y con la idea de que las redes son bloques componibles.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** backpropagation, gradient descent, funciones de activación (sigmoid, ReLU), convoluciones y filtros, conexiones residuales (ResNet), RNN y LSTM, vanishing y exploding gradients, attention en seq2seq, autoencoders y VAE, preentrenamiento no supervisado (BERT), dropout y batch norm, representaciones jerárquicas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7v933EUdxzU) | **Logística post-examen: proyecto y p-set de lógica** | Se anuncian las fechas de notas, la sesión de posters del proyecto y la última tarea, que es de lógica. |
| [02:08](https://www.youtube.com/watch?v=7v933EUdxzU&t=128s) | **Historia de las redes neuronales hasta el deep learning** | Se recorre desde McCulloch-Pitts y el perceptrón hasta el backpropagation, las CNN de LeCun, las LSTM y el preentrenamiento por capas de Hinton. |
| [09:30](https://www.youtube.com/watch?v=7v933EUdxzU&t=570s) | **Casos de éxito del deep learning en la industria** | Se muestran el reconocimiento de voz, AlexNet en ImageNet, AlphaGo y la migración de Google Translate a redes neuronales. |
| [12:04](https://www.youtube.com/watch?v=7v933EUdxzU&t=724s) | **Qué es deep learning: representaciones vectoriales** | Se explica que cualquier dato puede convertirse en un vector denso y que los módulos son componibles como piezas de Lego. |
| [13:42](https://www.youtube.com/watch?v=7v933EUdxzU&t=822s) | **Redes feedforward y la importancia de la profundidad** | Se presenta la red como apilado de predictores lineales y se interpreta la profundidad como representaciones jerárquicas. |
| [18:28](https://www.youtube.com/watch?v=7v933EUdxzU&t=1108s) | **Entrenamiento: loss no convexa y mejoras de optimización** | Se repasa el entrenamiento con gradient descent sobre una superficie no convexa y se listan mejoras como Adam, dropout, inicialización y batch norm. |
| [22:50](https://www.youtube.com/watch?v=7v933EUdxzU&t=1370s) | **Convoluciones y filtros para datos con estructura espacial** | Se explican los filtros deslizantes, la conectividad local, el compartir parámetros y el max pooling. |
| [30:52](https://www.youtube.com/watch?v=7v933EUdxzU&t=1852s) | **Arquitecturas CNN: AlexNet, VGGNet y ResNet** | Se comparan las tres arquitecturas, el uso de ReLU, la profundidad creciente y cómo las conexiones residuales facilitan el flujo del gradiente, con una discusión sobre cómo diseñarlas. |
| [36:48](https://www.youtube.com/watch?v=7v933EUdxzU&t=2208s) | **Redes recurrentes para modelar secuencias** | Se define la RNN como una función con estado oculto que se despliega en el tiempo y se distingue del SGD secuencial. |
| [41:36](https://www.youtube.com/watch?v=7v933EUdxzU&t=2496s) | **Modelo de lenguaje neuronal con encoder y decoder** | Se describe cómo una RNN predice la siguiente palabra y construye un estado oculto que resume la secuencia previa. |
| [44:21](https://www.youtube.com/watch?v=7v933EUdxzU&t=2661s) | **Vanishing y exploding gradients en dependencias largas** | Se explica por qué multiplicar muchas derivadas hace que los gradientes se achiquen o exploten, y cómo el gradient clipping mitiga el segundo caso. |
| [47:01](https://www.youtube.com/watch?v=7v933EUdxzU&t=2821s) | **LSTM y el constant error carousel** | Se presenta la LSTM con su estado de celda interno, que permite que el gradiente viaje hacia atrás en el tiempo. |
| [50:11](https://www.youtube.com/watch?v=7v933EUdxzU&t=3011s) | **Seq2seq con encoder-decoder y mecanismo de atención** | Se muestra cómo traducir secuencias comprimiéndolas en un vector y cómo la atención permite volver dinámicamente sobre la entrada. |
| [53:58](https://www.youtube.com/watch?v=7v933EUdxzU&t=3238s) | **Transformers: atención pura y mapas de atención** | Se explica la atención de auto-referencia que reemplaza a la RNN y cómo los mapas de atención permiten interpretar traducciones e imágenes. |
| [56:37](https://www.youtube.com/watch?v=7v933EUdxzU&t=3397s) | **Aprendizaje no supervisado: autoencoders y VAE** | Se introducen el autoencoder con PCA, las técnicas para evitar la copia trivial y el VAE como modelo de distribuciones sobre el espacio latente. |
| [1:04:23](https://www.youtube.com/watch?v=7v933EUdxzU&t=3863s) | **BERT: preentrenamiento no supervisado y fine-tuning en SQuAD** | Se describe la tarea de llenado de tokens enmascarados, el preentrenamiento sobre texto sin etiquetar y el ajuste fino en SQuAD con resultados por encima del nivel humano. |
| [1:11:17](https://www.youtube.com/watch?v=7v933EUdxzU&t=4277s) | **Cierre: composicionalidad y aprendizaje de funciones** | Se resume la clase con la idea de que las redes son bloques componibles que permiten al software aprender la función dentro de una familia amplia. |
